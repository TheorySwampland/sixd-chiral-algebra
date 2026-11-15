"""Bounded E8 mixed-Virasoro stress-row complex through generator weight 24.

Only factor-type blocks are constructed. Results are over a stated prime
field, so quotient dimensions are upper bounds in characteristic zero.
"""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import comb
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
SPEC = spec_from_file_location("e8_stress_helpers", DIRECTORY / "e6-high-loss.py")
HELPERS = module_from_spec(SPEC)
SPEC.loader.exec_module(HELPERS)
DEGREES = (2, 8, 12, 14, 18, 20, 24, 30)
TARGETS = (8, 12, 14, 18, 20, 24)
MAX_COLUMNS = 564


@lru_cache(maxsize=None)
def factor_types(total, start=0):
    if total < 0:
        return ()
    result = [()] if total == 0 else []
    for index in range(start, len(DEGREES)):
        degree = DEGREES[index]
        if degree <= total:
            result.extend((degree,) + tail for tail in factor_types(total - degree, index))
    return tuple(result)


@lru_cache(maxsize=None)
def series(signature, bound):
    coefficients = [1] + [0] * bound
    for multiplicity in signature:
        for step in range(1, multiplicity + 1):
            for order in range(step, bound + 1):
                coefficients[order] += coefficients[order - step]
    return tuple(coefficients)


def block_counts(factors, loss):
    coefficients = series(tuple(sorted(Counter(factors).values())), loss + 1)
    return sum(coefficients), sum(coefficients[:loss]), coefficients[loss]


def add(vector, source, coefficient, prime):
    for key, value in source.items():
        replacement = (vector.get(key, 0) + coefficient * value) % prime
        if replacement:
            vector[key] = replacement
        else:
            vector.pop(key, None)


def clean(vector, prime):
    return {key: value % prime for key, value in vector.items() if value % prime}


def scaled(vector, coefficient, prime):
    return {key: value * coefficient % prime for key, value in vector.items()}


def image(columns, vector, prime):
    result = {}
    for index, coefficient in vector.items():
        add(result, columns[index], coefficient, prime)
    return result


def reduce_columns(columns, prime):
    pivots = {}
    kernel = []
    certificate = []
    for index, source in enumerate(columns):
        value = clean(source, prime)
        preimage = {index: 1}
        while value:
            row = min(value)
            coefficient = value[row]
            if row in pivots:
                add(value, pivots[row][0], -coefficient, prime)
                add(preimage, pivots[row][1], -coefficient, prime)
            else:
                inverse = pow(coefficient, -1, prime)
                pivots[row] = (scaled(value, inverse, prime), scaled(preimage, inverse, prime))
                certificate.append({"column": index, "row": row, "pivot": coefficient})
                break
        if not value:
            assert preimage.get(index) == 1 and max(preimage) == index
            kernel.append(preimage)
    for vector in kernel:
        assert not image(columns, vector, prime)
    return pivots, kernel, certificate


def jacobi_column(degree, power, monomial):
    """The full linearized (T,T,w_degree) equation for Q(z)=z^power*m."""
    result = defaultdict(int)
    for position, (weight, order) in enumerate(monomial):
        for spectral_power in range(1, order + 2):
            coefficient = (comb(order, spectral_power) if spectral_power <= order else 0)
            coefficient += weight * comb(order, spectral_power - 1)
            altered = list(monomial)
            altered[position] = (weight, order + 1 - spectral_power)
            altered = tuple(sorted(altered))
            result[(spectral_power, power, altered)] += coefficient
            result[(power, spectral_power, altered)] -= coefficient
    result[(power + 1, 0, monomial)] += 1
    result[(power, 1, monomial)] += degree
    result[(0, power + 1, monomial)] -= 1
    result[(1, power, monomial)] -= degree
    for mu_power in range(power + 1):
        coefficient = comb(power, mu_power)
        result[(power - mu_power + 1, mu_power, monomial)] -= coefficient
        result[(power - mu_power, mu_power + 1, monomial)] += coefficient
    return {row: coefficient for row, coefficient in result.items() if coefficient}


def boundary_column(monomial, basis_index):
    result = defaultdict(int)
    for position, (weight, order) in enumerate(monomial):
        for power in range(2, order + 2):
            coefficient = (comb(order, power) if power <= order else 0)
            coefficient += weight * comb(order, power - 1)
            altered = list(monomial)
            altered[position] = (weight, order + 1 - power)
            result[basis_index[(tuple(sorted(altered)), power)]] += coefficient
    return {index: coefficient for index, coefficient in result.items() if coefficient}


def quotient_representatives(kernel, boundary_pivots, prime):
    ordered = sorted(boundary_pivots)
    projected = []
    for vector in kernel:
        value = dict(vector)
        for row in ordered:
            add(value, boundary_pivots[row][0], -value.get(row, 0), prime)
        projected.append(value)
    quotient_pivots, _, certificate = reduce_columns(projected, prime)
    return [quotient_pivots[row][0] for row in sorted(quotient_pivots)], certificate


def sparse_json(vector):
    return [[index, coefficient] for index, coefficient in sorted(vector.items())]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count-only", action="store_true")
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    blocks = []
    counts = {}
    for degree in TARGETS:
        record = {"raw_cochains": 0, "fixed_stress_cochains": 0, "generator_changes": 0,
                  "blocks": 0, "largest_raw_block": 0, "largest_fixed_block": 0}
        for loss in range(2, degree + 1, 2):
            for factors in factor_types(degree - loss):
                raw, fixed, changes = block_counts(factors, loss)
                blocks.append({"generator_weight": degree, "loss": loss, "output_factors": factors,
                               "raw_cochains": raw, "fixed_stress_cochains": fixed, "generator_changes": changes})
                record["raw_cochains"] += raw
                record["fixed_stress_cochains"] += fixed
                record["generator_changes"] += changes
                record["blocks"] += 1
                record["largest_raw_block"] = max(record["largest_raw_block"], raw)
                record["largest_fixed_block"] = max(record["largest_fixed_block"], fixed)
        counts[degree] = record
        print("count", degree, record, flush=True)
    destination = DIRECTORY / "e8-stress-row-result.json"
    if args.count_only:
        destination.write_text(json.dumps({"degrees": DEGREES, "targets": TARGETS, "counts": counts, "blocks": blocks}, indent=2) + "\n")
        return
    if max(block["raw_cochains"] for block in blocks) > MAX_COLUMNS:
        raise RuntimeError("Preflight block exceeds564 raw columns; no matrices constructed")
    prime = args.prime
    totals = {degree: {"fixed_stress_cocycles": 0, "boundary_rank": 0, "quotient_dimension_mod_prime": 0,
                       "primary_generator_changes": 0} for degree in TARGETS}
    last_degree = None
    for block in blocks:
        degree, loss = block["generator_weight"], block["loss"]
        if last_degree is not None and degree != last_degree:
            print("result", last_degree, totals[last_degree], flush=True)
        last_degree = degree
        factors = tuple(block["output_factors"])
        basis = [(monomial, power) for monomial, power in HELPERS.jet_monomials(factors, loss + 1) if power >= 2]
        changes = [monomial for monomial, power in HELPERS.jet_monomials(factors, loss) if power == 0]
        assert len(basis) == block["fixed_stress_cochains"] and len(changes) == block["generator_changes"]
        basis_index = {entry: index for index, entry in enumerate(basis)}
        columns = [jacobi_column(degree, power, monomial) for monomial, power in basis]
        boundary = [boundary_column(monomial, basis_index) for monomial in changes]
        # CB=0 is checked over the integers, not just modulo the working prime.
        for vector in boundary:
            composed = defaultdict(int)
            for index, coefficient in vector.items():
                for row, value in columns[index].items():
                    composed[row] += coefficient * value
            assert not any(composed.values())
        pivots, kernel, certificate = reduce_columns(columns, prime)
        boundary_pivots, primary_changes, boundary_certificate = reduce_columns(boundary, prime)
        quotient, quotient_certificate = quotient_representatives(kernel, boundary_pivots, prime)
        assert len(quotient) == len(kernel) - len(boundary_pivots)
        for vector in quotient:
            assert not image(columns, vector, prime)
        combined = [item[0] for item in boundary_pivots.values()] + quotient
        combined_pivots, _, _ = reduce_columns(combined, prime)
        assert len(combined_pivots) == len(kernel)
        block.update({"jacobi_rank_mod_prime": len(pivots), "boundary_rank_mod_prime": len(boundary_pivots),
                      "fixed_stress_cocycles_mod_prime": len(kernel), "quotient_dimension_mod_prime": len(quotient),
                      "primary_generator_change_dimension_mod_prime": len(primary_changes),
                      "cochain_basis": [{"power": power, "jets": monomial} for monomial, power in basis],
                      "generator_change_basis": changes,
                      "fixed_stress_kernel": [sparse_json(vector) for vector in kernel],
                      "quotient_representatives": [sparse_json(vector) for vector in quotient],
                      "primary_generator_changes": [sparse_json(vector) for vector in primary_changes],
                      "jacobi_pivots": certificate, "boundary_pivots": boundary_certificate,
                      "quotient_pivots": quotient_certificate})
        totals[degree]["fixed_stress_cocycles"] += len(kernel)
        totals[degree]["boundary_rank"] += len(boundary_pivots)
        totals[degree]["quotient_dimension_mod_prime"] += len(quotient)
        totals[degree]["primary_generator_changes"] += len(primary_changes)
    print("result", last_degree, totals[last_degree], flush=True)
    destination.write_text(json.dumps({"degrees": DEGREES, "targets": TARGETS, "prime": prime,
                                       "arithmetic": "modular; characteristic-zero cohomology upper bounds",
                                       "counts": counts, "totals": totals, "blocks": blocks}, indent=2) + "\n")
    print("saved", destination, flush=True)


if __name__ == "__main__":
    main()
