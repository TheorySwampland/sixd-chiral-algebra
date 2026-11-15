# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact kernels of the deficient E6 fixed-T-row covariance blocks."""

from functools import reduce
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd
from pathlib import Path

import sympy as sp


DIRECTORY = Path(__file__).resolve().parent
SPEC = spec_from_file_location("e6_high_loss", DIRECTORY / "e6-high-loss.py")
COMPUTATION = module_from_spec(SPEC)
SPEC.loader.exec_module(COMPUTATION)


def integer_vector(vector):
    common = sp.ilcm(*[entry.q for entry in vector])
    values = [int(entry * common) for entry in vector]
    divisor = reduce(gcd, (abs(entry) for entry in values))
    values = [entry // divisor for entry in values]
    if next(entry for entry in values if entry) < 0:
        values = [-entry for entry in values]
    return values


def main():
    modular = json.loads((DIRECTORY / "e6-high-loss-skew-result.json").read_text())
    results = []
    dimensions = {loss: 0 for loss in (2, 4, 6, 7)}
    for block in modular["blocks"]:
        loss = block["loss"]
        if loss not in dimensions or block["rank_mod_prime"] == block["columns"]:
            continue
        h, k = block["input_weights"]
        factors = tuple(block["output_factors"])
        basis = list(COMPUTATION.jet_monomials(factors, loss + 1))
        columns = []
        for monomial, power in basis:
            column = COMPUTATION.covariance_column(h, k, power, monomial)
            if h == k:
                column = COMPUTATION.add_self_skew(column, power, monomial)
            columns.append(column)
        rows = sorted(set().union(*(column.keys() for column in columns)))
        matrix = sp.Matrix([[column.get(row, 0) for column in columns] for row in rows])
        kernel = [integer_vector(vector) for vector in matrix.nullspace()]
        assert len(kernel) == len(columns) - block["rank_mod_prime"]
        for vector in kernel:
            for row in rows:
                assert sum(coefficient * column.get(row, 0) for coefficient, column in zip(vector, columns)) == 0
        results.append({
            "loss": loss, "input_weights": [h, k], "output_factors": factors,
            "cochain_basis": [{"mu_power": power, "jets": monomial} for monomial, power in basis],
            "kernel": [[[index, coefficient] for index, coefficient in enumerate(vector) if coefficient] for vector in kernel],
        })
        dimensions[loss] += len(kernel)
        print(f"loss={loss}, inputs={h,k}, factors={factors}, kernel={len(kernel)}", flush=True)
    destination = DIRECTORY / "e6-witt-kernel-result.json"
    destination.write_text(json.dumps({"exact_dimensions": dimensions, "blocks": results}, indent=2) + "\n")
    print("exact dimensions", dimensions, flush=True)
    print("saved", destination, flush=True)


if __name__ == "__main__":
    main()
