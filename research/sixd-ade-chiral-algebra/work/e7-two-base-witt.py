# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Count and solve T-covariance only on the eleven E7 two-base OPE rows."""

import argparse
from functools import lru_cache, reduce
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd
from pathlib import Path

import sympy as sp


DIRECTORY = Path(__file__).resolve().parent
SPEC = spec_from_file_location("e6_witt_helpers", DIRECTORY / "e6-high-loss.py")
HELPERS = module_from_spec(SPEC)
SPEC.loader.exec_module(HELPERS)
DEGREES = (2, 6, 8, 10, 12, 14, 18)
PAIRS = tuple((6, degree) for degree in DEGREES if degree >= 6) + tuple((8, degree) for degree in DEGREES if degree >= 8)


@lru_cache(maxsize=None)
def factors_of(total, start=0):
    if total < 0:
        return ()
    result = [()] if total == 0 else []
    for index in range(start, len(DEGREES)):
        degree = DEGREES[index]
        if degree <= total:
            result.extend((degree,) + tail for tail in factors_of(total - degree, index))
    return tuple(result)


@lru_cache(maxsize=None)
def derivative_counts(signature, maximum):
    coefficients = [1] + [0] * maximum
    for multiplicity in signature:
        for step in range(1, multiplicity + 1):
            for degree in range(step, maximum + 1):
                coefficients[degree] += coefficients[degree - step]
    return tuple(coefficients)


def column_count(factors, maximum):
    signature = tuple(sorted(factors.count(weight) for weight in set(factors)))
    return sum(derivative_counts(signature, maximum))


def primitive_vector(vector):
    common = sp.ilcm(*[entry.q for entry in vector])
    values = [int(entry * common) for entry in vector]
    divisor = reduce(gcd, (abs(entry) for entry in values))
    values = [entry // divisor for entry in values]
    if next(entry for entry in values if entry) < 0:
        values = [-entry for entry in values]
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count-only", action="store_true")
    parser.add_argument("--exact", action="store_true")
    args = parser.parse_args()
    blocks = []
    counts = {}
    for loss in range(2, 25, 2):
        total = 0
        largest = 0
        witness = None
        number = 0
        for h, k in PAIRS:
            for factors in factors_of(h + k - 2 - loss):
                columns = column_count(factors, loss + 1)
                blocks.append({"loss": loss, "input_weights": [h, k], "output_factors": factors, "columns": columns})
                total += columns
                number += 1
                if columns > largest:
                    largest = columns
                    witness = {"input_weights": [h, k], "output_factors": factors}
        counts[loss] = {"columns": total, "factor_blocks": number, "largest_block": largest, "largest_witness": witness}
        print("count", loss, total, "blocks", number, "max", largest, flush=True)
    destination = DIRECTORY / "e7-two-base-witt-result.json"
    if args.count_only:
        destination.write_text(json.dumps({"degrees": DEGREES, "input_pairs": PAIRS, "counts": counts, "blocks": blocks}, indent=2) + "\n")
        return
    largest = max(block["columns"] for block in blocks)
    if largest > 1000:
        raise RuntimeError(f"Preflight block limit exceeded: {largest}>1000; no matrices constructed")
    totals = {loss: {"columns": counts[loss]["columns"], "rank_mod_prime": 0, "exact_kernel_dimension": 0 if args.exact else None} for loss in counts}
    last_loss = None
    for block in blocks:
        loss = block["loss"]
        if last_loss is not None and loss != last_loss:
            print("result", last_loss, totals[last_loss], flush=True)
        last_loss = loss
        h, k = block["input_weights"]
        basis = list(HELPERS.jet_monomials(tuple(block["output_factors"]), loss + 1))
        assert len(basis) == block["columns"]
        columns = []
        for monomial, power in basis:
            column = HELPERS.covariance_column(h, k, power, monomial)
            if h == k:
                column = HELPERS.add_self_skew(column, power, monomial)
            columns.append(column)
        rank, pivot_rows, pivot_values = HELPERS.rank_mod_prime(columns)
        block.update({"rank_mod_prime": rank, "pivot_rows": pivot_rows, "pivot_values": pivot_values})
        totals[loss]["rank_mod_prime"] += rank
        if args.exact and rank != len(columns):
            rows = sorted(set().union(*(column.keys() for column in columns)))
            matrix = sp.Matrix([[column.get(row, 0) for column in columns] for row in rows])
            kernel = [primitive_vector(vector) for vector in matrix.nullspace()]
            assert len(kernel) == len(columns) - rank
            for vector in kernel:
                for row in rows:
                    assert sum(coefficient * column.get(row, 0) for coefficient, column in zip(vector, columns)) == 0
            block["cochain_basis"] = [{"mu_power": power, "jets": monomial} for monomial, power in basis]
            block["kernel"] = [[[index, coefficient] for index, coefficient in enumerate(vector) if coefficient] for vector in kernel]
            totals[loss]["exact_kernel_dimension"] += len(kernel)
    print("result", last_loss, totals[last_loss], flush=True)
    destination.write_text(json.dumps({"degrees": DEGREES, "input_pairs": PAIRS, "prime": HELPERS.PRIME,
                                       "self_skew": True, "counts": counts, "totals": totals, "blocks": blocks}, indent=2) + "\n")
    print("saved", destination, flush=True)


if __name__ == "__main__":
    main()
