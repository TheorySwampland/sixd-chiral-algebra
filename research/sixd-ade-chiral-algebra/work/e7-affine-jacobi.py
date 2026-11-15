# /// script
# dependencies = ["sympy", "numpy"]
# ///
"""Bounded E7 affine Virasoro elimination before nonstress Jacobi.

The program never constructs the unrestricted 315,012-coefficient ansatz.
Only eleven rows are retained, with per-factor covariance blocks <=564.
"""
import argparse
from collections import defaultdict
from importlib.util import module_from_spec, spec_from_file_location
import hashlib
import json
from pathlib import Path
from time import monotonic
import numpy as np
import sympy as s

parser = argparse.ArgumentParser()
parser.add_argument("--loss", type=int, choices=(2, 4, 6, 8, 10), required=True)
parser.add_argument("--resume-affine", action="store_true")
parser.add_argument("--affine-only", action="store_true")
args = parser.parse_args()
loss = args.loss
started = monotonic()
directory = Path(__file__).resolve().parent


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


pva_module = load_module("modular_pva_library", directory / "pva-modular.py")
witt_module = load_module("affine_witt_library", directory / "witt-affine.py")
table_path = directory / "e7-hydrodynamic-modp.json"
stress_path = directory / "e7-deformation-count.json"
witt_path = directory / "e7-two-base-witt-result.json"
ctx = pva_module.ModularPVA(table_path, maxjet=24, reduce_after_ops=True)
prime = ctx.prime
z, lam, mu = ctx.z, ctx.lam, ctx.mu
degrees = tuple(ctx.degrees)
base = ctx.base
pairs = tuple((6, d) for d in degrees if d >= 6) + tuple((8, d) for d in degrees if d >= 8)
sources = {
    path.name: hashlib.sha256(path.read_bytes()).hexdigest()
    for path in (table_path, stress_path, witt_path)
}
cache_path = directory / f"e7-affine-loss{loss}.json"


def centered(value):
    value = int(value) % prime
    return value - prime if value > prime // 2 else value


def coefficient_equations(expression):
    active = [variable for variable in ctx.all_jets if variable in expression.free_symbols]
    return s.Poly(expression, lam, mu, z, *active).coeffs() if expression != 0 else []


def modular_kernel(equations, variables):
    if not variables:
        assert all(expression == 0 for expression in equations)
        return {
            "matrix": np.zeros((0, 0), dtype=np.int64), "rank": 0, "kernel": [],
            "pivot_rows": [], "pivot_columns": [], "pivot_values": [], "minor": [],
        }
    matrix, rhs = s.linear_eq_to_matrix(equations, variables)
    assert not any(rhs)
    numeric = np.array([[int(value) % prime for value in row] for row in matrix.tolist()], dtype=np.int64)
    if matrix.rows == 0:
        numeric = np.zeros((0, len(variables)), dtype=np.int64)
    pivots, pivot_rows, pivot_values = {}, [], []
    for number, row in enumerate(numeric):
        work = row.copy()
        for column in sorted(pivots):
            if work[column]:
                work = (work - int(work[column]) * pivots[column]) % prime
        nonzero = np.flatnonzero(work)
        if not len(nonzero):
            continue
        column = int(nonzero[0])
        pivot_values.append(int(work[column]))
        pivot_rows.append(number)
        pivots[column] = work * pow(int(work[column]), -1, prime) % prime
    kernel = []
    for free in range(len(variables)):
        if free in pivots:
            continue
        vector = np.zeros(len(variables), dtype=np.int64)
        vector[free] = 1
        for column in sorted(pivots, reverse=True):
            vector[column] = -sum(
                int(a) * int(b) for a, b in zip(pivots[column][column + 1:], vector[column + 1:])
            ) % prime
        assert all(sum(int(a) * int(b) for a, b in zip(row, vector)) % prime == 0 for row in numeric)
        kernel.append(vector.tolist())
    columns = sorted(pivots)
    minor = numeric[pivot_rows, :][:, columns].tolist() if columns else []
    return {
        "matrix": numeric, "rank": len(pivots), "kernel": kernel,
        "pivot_rows": pivot_rows, "pivot_columns": columns, "pivot_values": pivot_values,
        "minor": minor,
    }


if args.resume_affine:
    cached = json.loads(cache_path.read_text())
    assert cached["sources"] == sources
    parameters = tuple(s.Symbol(name) for name in cached["parameter_order"])
    correction = {
        tuple(map(int, key.split(","))): s.sympify(value)
        for key, value in cached["correction"].items()
    }
    compatibility = [s.sympify(value) for value in cached["compatibility"]]
    affine_metadata = cached["blocks"]
    raw_columns = cached["raw_columns"]
    print("Resumed affine family:", len(parameters), "parameters", flush=True)
else:
    stress_data = json.loads(stress_path.read_text())
    witt_data = json.loads(witt_path.read_text())
    correction = {}
    stress_parameters = []
    central = s.Symbol("central")
    correction[2, 2] = central * z**3 if loss == 2 else s.Integer(0)
    if loss == 2:
        stress_parameters.append(central)
    for degree in degrees[1:]:
        expressions = next((
            block["fixed_stress_quotient_representatives"]
            for block in stress_data["mixed_virasoro_blocks"]
            if block["generator_weight"] == degree and block["additional_R_decrease"] == loss
        ), [])
        symbols = s.symbols(f"stress{degree}_0:{len(expressions)}")
        correction[2, degree] = ctx.reduce_rational(s.expand(sum(
            variable * s.sympify(expression) for variable, expression in zip(symbols, expressions)
        )))
        stress_parameters.extend(symbols)
    stress_parameters = tuple(stress_parameters)
    parameters = list(stress_parameters)
    compatibility = []
    affine_metadata = []
    raw_columns = len(stress_parameters)
    print("Loss", loss, "stress parameters", len(stress_parameters), flush=True)

    for left, target in pairs:
        # This is the inhomogeneous part of linearized Jacobi (T,left,target).
        source = ctx.gen(2, base[left, target].subs(z, mu), lam, correction)
        source -= ctx.gen(left, correction[2, target].subs(z, lam), mu, base)
        source -= ctx.right(correction[2, left].subs(z, lam), lam + mu, target, base)
        source = ctx.reduce_rational(s.expand(source))
        active = [variable for variable in ctx.all_jets if variable in source.free_symbols]
        grouped = defaultdict(lambda: [dict() for _ in stress_parameters])
        if source != 0:
            for exponents, coefficient in s.Poly(source, lam, mu, *active).terms():
                jet_monomial = []
                for variable, exponent in zip(active, exponents[2:]):
                    jet_monomial.extend([ctx.index[variable]] * exponent)
                jet_monomial = tuple(sorted(jet_monomial))
                factors = tuple(weight for weight, _ in jet_monomial)
                assert sum(factors) == left + target - 2 - loss
                row = (exponents[0], exponents[1], jet_monomial)
                coefficient = s.expand(coefficient)
                assert s.expand(coefficient - sum(coefficient.coeff(variable) * variable
                                                  for variable in stress_parameters)) == 0
                for parameter_index, variable in enumerate(stress_parameters):
                    value = int(coefficient.coeff(variable)) % prime
                    if value:
                        grouped[factors][parameter_index][row] = value
        blocks = [
            block for block in witt_data["blocks"]
            if block["loss"] == loss and tuple(block["input_weights"]) == (left, target)
        ]
        assert set(grouped).issubset({tuple(block["output_factors"]) for block in blocks})
        expression = s.Integer(0)
        total_kernel = 0
        for block_index, block in enumerate(blocks):
            factors = tuple(block["output_factors"])
            rhs_columns = grouped.get(factors, [dict() for _ in stress_parameters])
            solved = witt_module.solve_block(left, target, loss, factors, rhs_columns, prime)
            assert solved["verified"]
            basis = solved["basis"]
            raw_columns += len(basis)
            kernel_symbols = s.symbols(f"k{left}_{target}_{block_index}_0:{len(solved['kernel_vectors'])}")
            parameters.extend(kernel_symbols)
            total_kernel += len(kernel_symbols)
            for row in solved["compatibility_rows"]:
                compatibility.append(s.expand(sum(
                    centered(value) * stress_parameters[index] for index, value in row.items()
                )))
            for basis_index, (monomial, power) in enumerate(basis):
                coefficient = sum(
                    centered(vector.get(basis_index, 0)) * variable
                    for vector, variable in zip(solved["particular_vectors"], stress_parameters)
                )
                coefficient += sum(
                    centered(vector.get(basis_index, 0)) * variable
                    for vector, variable in zip(solved["kernel_vectors"], kernel_symbols)
                )
                if coefficient:
                    term = z**power * s.prod(ctx.jets[weight][order] for weight, order in monomial)
                    expression += coefficient * term
            affine_metadata.append({
                "input_weights": [left, target], "output_factors": factors,
                "columns": len(basis), "rank": solved["rank"],
                "kernel_dimension": len(kernel_symbols),
                "pivot_certificate": solved["pivot_certificate"],
                "compatibility_rows": solved["compatibility_rows"],
                "verified": True,
            })
        correction[left, target] = ctx.reduce_rational(s.expand(expression))
        print("Affine pair", left, target, "kernel", total_kernel,
              "parameters", len(parameters), "compatibility rows", len(compatibility),
              "seconds", round(monotonic() - started, 2), flush=True)

    expected_kernel = {2: 347, 4: 174, 6: 35, 8: 0, 10: 0}[loss]
    assert len(parameters) - len(stress_parameters) == expected_kernel
    parameters = tuple(parameters)
    cached = {
        "loss": loss, "modulus": prime, "sources": sources,
        "raw_columns": raw_columns,
        "parameter_order": [str(variable) for variable in parameters],
        "correction": {f"{left},{target}": str(value) for (left, target), value in correction.items()},
        "compatibility": [str(value) for value in compatibility],
        "blocks": affine_metadata,
        "seconds": monotonic() - started,
    }
    cache_path.write_text(json.dumps(cached, indent=2) + "\n")
    print("Saved affine family:", raw_columns, "raw columns to", len(parameters), "parameters",
          "seconds", round(monotonic() - started, 2), flush=True)

if args.affine_only:
    raise SystemExit(0)

equations = list(compatibility)
equation_blocks = [{"label": "affine compatibility", "start": 0, "count": len(equations)}]
compatibility_result = modular_kernel(equations, parameters)
triples = () if compatibility_result["rank"] == len(parameters) else (
    (6, 6, 6), (6, 6, 8), (6, 8, 8), (8, 8, 8)
)
if not triples:
    print("Affine compatibility already has full parameter rank; no seed Jacobi expansion needed.", flush=True)
for triple in triples:
    expression = ctx.linear_jacobi(*triple, base, correction)
    values = coefficient_equations(expression)
    equation_blocks.append({"label": "Jacobi " + ",".join(map(str, triple)),
                            "start": len(equations), "count": len(values)})
    equations.extend(values)
    print("Seed triple", triple, "rows", len(equations),
          "seconds", round(monotonic() - started, 2), flush=True)

rank_result = modular_kernel(equations, parameters)
kernel_dimension = len(rank_result["kernel"])
result = {
    "loss": loss, "modulus": prime, "sources": sources,
    "raw_columns": raw_columns, "affine_columns": len(parameters),
    "affine_eliminated_rank": raw_columns - len(parameters),
    "reduced_rows": len(equations), "reduced_rank": rank_result["rank"],
    "necessary_kernel_dimension_modp": kernel_dimension,
    "parameter_order": [str(variable) for variable in parameters],
    "equation_blocks": equation_blocks,
    "pivot_rows": rank_result["pivot_rows"], "pivot_columns": rank_result["pivot_columns"],
    "pivot_values": rank_result["pivot_values"], "nonzero_minor": rank_result["minor"],
    "nullspace_modp": rank_result["kernel"],
    "seconds": monotonic() - started,
}
output = directory / f"e7-reduced-jacobi-loss{loss}.json"
output.write_text(json.dumps(result, indent=2) + "\n")
print("CERTIFICATE", "loss", loss, "affine columns", len(parameters),
      "rank", rank_result["rank"], "kernel", kernel_dimension,
      "seconds", round(monotonic() - started, 2), flush=True)
print("Wrote", output.name, flush=True)
