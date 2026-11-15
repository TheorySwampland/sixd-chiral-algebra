"""Sparse affine Virasoro-covariance solver over a finite prime field.

Public API: solve_block(h, k, loss, factors, rhs_columns, prime=1000003).
For C q + S theta = 0 it returns q = Q theta + K kappa together with the
necessary and sufficient compatibility equations R theta = 0.

Sparse coefficient vectors use {basis_index: residue}. Equation columns use
{(lambda_power, mu_power, sorted_jet_tuple): residue}. The synthetic first
entry -1 is reserved for self-skew equations, so genuine lambda^0 source
equations remain separate. A jet is (generator_weight, derivative_order).

Every call verifies C K = 0 and C Q + S = R modulo the requested prime.
No complete E7 Jacobi matrix or repeated rational nullspace is constructed.
"""

import argparse
from collections import Counter, defaultdict
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


DEFAULT_PRIME = 1_000_003
MAX_COLUMNS = 564
DIRECTORY = Path(__file__).resolve().parent
SPEC = spec_from_file_location("witt_affine_helpers", DIRECTORY / "e6-high-loss.py")
HELPERS = module_from_spec(SPEC)
SPEC.loader.exec_module(HELPERS)


def _clean(vector, prime):
    return {key: int(value) % prime for key, value in vector.items() if int(value) % prime}


def _axpy(target, source, coefficient, prime):
    """Mutate target by adding coefficient * source, dropping zero entries."""
    coefficient %= prime
    if not coefficient:
        return
    for key, value in source.items():
        replacement = (target.get(key, 0) + coefficient * value) % prime
        if replacement:
            target[key] = replacement
        else:
            target.pop(key, None)


def _scale(vector, coefficient, prime):
    return {key: value * coefficient % prime for key, value in vector.items()}


def _linear_combination(columns, vector, prime):
    result = {}
    for index, coefficient in vector.items():
        _axpy(result, columns[index], coefficient, prime)
    return result


def _canonical_source(source, prime):
    result = defaultdict(int)
    for (lambda_power, mu_power, jets), value in source.items():
        row = (int(lambda_power), int(mu_power), tuple(sorted((int(weight), int(order)) for weight, order in jets)))
        result[row] += int(value)
    return _clean(result, prime)


def _basis_count(factors, derivative_bound):
    coefficients = [1] + [0] * derivative_bound
    for multiplicity in Counter(factors).values():
        for step in range(1, multiplicity + 1):
            for order in range(step, derivative_bound + 1):
                coefficients[order] += coefficients[order - step]
    return sum(coefficients)


def _block_columns(h, k, loss, factors, prime):
    count = _basis_count(factors, loss + 1)
    if count > MAX_COLUMNS:
        raise ValueError(f"Witt block has {count} columns, exceeding the bounded limit {MAX_COLUMNS}")
    basis = list(HELPERS.jet_monomials(factors, loss + 1))
    assert len(basis) == count
    columns = []
    for monomial, power in basis:
        column = HELPERS.covariance_column(h, k, power, monomial)
        if h == k:
            column = HELPERS.add_self_skew(column, power, monomial)
            column = {((-1, row[1], row[2]) if row[0] == 0 else row): value for row, value in column.items()}
        columns.append(_clean(column, prime))
    return basis, columns


def _independent_compatibility_rows(raw_rows, prime):
    """Return a row-echelon basis with exactly the same parameter constraints."""
    pivots = {}
    labels = []
    for label in sorted(raw_rows):
        vector = dict(raw_rows[label])
        while vector:
            pivot = min(vector)
            coefficient = vector[pivot]
            if pivot in pivots:
                _axpy(vector, pivots[pivot], -coefficient, prime)
            else:
                vector = _scale(vector, pow(coefficient, -1, prime), prime)
                pivots[pivot] = vector
                labels.append((pivot, label))
                break
    # This also checks that no raw residual equation was lost.
    for original in raw_rows.values():
        vector = dict(original)
        for pivot in sorted(pivots):
            _axpy(vector, pivots[pivot], -vector.get(pivot, 0), prime)
        if vector:
            raise ArithmeticError("Compatibility row reduction lost a residual constraint")
    return [pivots[pivot] for pivot in sorted(pivots)], {
        "pivot_parameter_indices": sorted(pivots),
        "source_row_keys": dict(labels),
    }


def solve_block(h, k, loss, factors, rhs_columns, prime=DEFAULT_PRIME):
    """Solve one bounded affine covariance block Cq + S theta = 0.

    The caller supplies a prime modulus. ``rhs_columns[j]`` is S_j, with its
    original sign in Cq+S theta=0; the routine internally reduces -S_j.
    ``factors`` is the multiset of output generator weights.

    Return dictionary:
      basis: [(jet_monomial, mu_power), ...], in the existing helper order;
      particular_vectors: sparse q_j satisfying Cq_j+S_j=residual_columns[j];
      kernel_vectors: an independent sparse basis of ker C;
      compatibility_rows: independent sparse rows on theta;
      raw_compatibility_rows: all residual rows, keyed by the original row;
      residual_columns: the actual residual Cq_j+S_j for every source;
      rank, pivot_certificate, compatibility_certificate, verified.

    The particular vectors need not solve their source separately. Their
    combination is a solution precisely when compatibility_rows annihilate
    theta. Genuine lambda^0/lambda^1 source terms are retained as residuals.
    """
    h, k, loss, prime = int(h), int(k), int(loss), int(prime)
    factors = tuple(sorted(int(weight) for weight in factors))
    if h <= 1 or k <= 1 or loss < 0 or prime < 2:
        raise ValueError("Require h,k>1, loss>=0, and a prime modulus>=2")
    if any(weight <= 0 for weight in factors) or sum(factors) != h + k - 2 - loss:
        raise ValueError("Output factor weights must sum to h+k-2-loss")
    basis, columns = _block_columns(h, k, loss, factors, prime)
    sources = [_canonical_source(source, prime) for source in rhs_columns]

    # Each pivot stores its image and a preimage under C.
    pivots = {}
    kernel_vectors = []
    free_columns = []
    pivot_rows = []
    pivot_column_indices = []
    pivot_values = []
    determinant = 1
    for index, original in enumerate(columns):
        image = dict(original)
        preimage = {index: 1}
        while image:
            row = min(image)
            coefficient = image[row]
            if row in pivots:
                old_image, old_preimage = pivots[row]
                _axpy(image, old_image, -coefficient, prime)
                _axpy(preimage, old_preimage, -coefficient, prime)
            else:
                inverse = pow(coefficient, -1, prime)
                pivots[row] = (_scale(image, inverse, prime), _scale(preimage, inverse, prime))
                pivot_rows.append(row)
                pivot_column_indices.append(index)
                pivot_values.append(coefficient)
                determinant = determinant * coefficient % prime
                break
        if not image:
            # The free index is new and has coefficient one; these vectors
            # are therefore independent, in addition to the check C K=0.
            if preimage.get(index) != 1 or max(preimage) != index:
                raise ArithmeticError("Kernel preimage lost its free-column normalization")
            kernel_vectors.append(preimage)
            free_columns.append(index)

    particular_vectors = []
    residual_columns = []
    ordered_pivots = sorted(pivots)
    for source in sources:
        remainder = _scale(source, -1, prime)
        particular = {}
        for row in ordered_pivots:
            coefficient = remainder.get(row, 0)
            if coefficient:
                image, preimage = pivots[row]
                _axpy(remainder, image, -coefficient, prime)
                _axpy(particular, preimage, coefficient, prime)
        particular_vectors.append(particular)
        residual_columns.append(_scale(remainder, -1, prime))

    # Mandatory exact finite-field checks of the returned affine family.
    for kernel in kernel_vectors:
        if _linear_combination(columns, kernel, prime):
            raise ArithmeticError("A returned kernel vector does not satisfy C K=0")
    for particular, source, residual in zip(particular_vectors, sources, residual_columns):
        actual = _linear_combination(columns, particular, prime)
        _axpy(actual, source, 1, prime)
        if actual != residual:
            raise ArithmeticError("A returned particular vector has an incorrect residual")

    raw_compatibility_rows = {}
    for parameter, residual in enumerate(residual_columns):
        for row, coefficient in residual.items():
            raw_compatibility_rows.setdefault(row, {})[parameter] = coefficient
    compatibility_rows, compatibility_certificate = _independent_compatibility_rows(raw_compatibility_rows, prime)
    if len(kernel_vectors) + len(pivots) != len(basis):
        raise ArithmeticError("Rank-nullity check failed")
    return {
        "basis": basis,
        "particular_vectors": particular_vectors,
        "kernel_vectors": kernel_vectors,
        "residual_columns": residual_columns,
        "compatibility_rows": compatibility_rows,
        "raw_compatibility_rows": raw_compatibility_rows,
        "rank": len(pivots),
        "pivot_certificate": {
            "prime": prime,
            "pivot_rows": pivot_rows,
            "pivot_column_indices": pivot_column_indices,
            "pivot_values": pivot_values,
            "minor_determinant_mod_prime": determinant,
            "free_column_indices": free_columns,
        },
        "compatibility_certificate": compatibility_certificate,
        "verified": True,
    }


def _self_test():
    prime = DEFAULT_PRIME
    factors = (2, 2, 2, 2)
    basis, columns = _block_columns(6, 6, 2, factors, prime)
    outside = (0, 4, ((2, 0),) * 4)
    sources = [_scale(columns[0], -1, prime), {outside: 1}, dict(columns[1])]
    _axpy(sources[2], {outside: 1}, 2, prime)
    result = solve_block(6, 6, 2, factors, sources, prime)
    assert result["basis"] == basis
    assert len(result["kernel_vectors"]) == 1
    assert result["compatibility_rows"] == [{1: 1, 2: 2}]
    theta = (7, prime - 2, 1)
    q = {}
    for coefficient, particular in zip(theta, result["particular_vectors"]):
        _axpy(q, particular, coefficient, prime)
    total = _linear_combination(columns, q, prime)
    for coefficient, source in zip(theta, sources):
        _axpy(total, source, coefficient, prime)
    assert not total

    # A full-rank block: a source built from C has a unique exact preimage.
    factors = (2,)
    basis, columns = _block_columns(12, 12, 20, factors, prime)
    expected = {0: 3, len(basis) - 1: prime - 5}
    source = _scale(_linear_combination(columns, expected, prime), -1, prime)
    result = solve_block(12, 12, 20, factors, [source], prime)
    assert result["particular_vectors"] == [expected]
    assert not result["kernel_vectors"] and not result["compatibility_rows"]
    print("Affine self-test passed: compatible and obstructed sources, nonzero kernel, full-rank source, and every modular residual verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    arguments = parser.parse_args()
    if arguments.self_test:
        _self_test()
