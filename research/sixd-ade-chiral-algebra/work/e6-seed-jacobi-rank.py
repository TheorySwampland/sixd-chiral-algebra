# /// script
# dependencies = ["sympy", "numpy"]
# ///
"""Bounded necessary E6 Jacobi rank certificates after stress-row gauge.

The first stage uses six non-stress pairs and triples 555,556,666; later
stages add explicitly counted derived pairs and their Jacobi constraints.
The certificate is an upper bound; no vanishing is inferred from sampled zeros.
"""
import argparse
from functools import lru_cache
from itertools import product
import hashlib
import json
from pathlib import Path
from time import monotonic
import numpy as np
import sympy as s

parser = argparse.ArgumentParser()
parser.add_argument("--loss", type=int, choices=(2, 4, 6), required=True)
parser.add_argument("--stage", type=int, choices=(1, 2, 3, 4, 5), default=1)
args = parser.parse_args()
loss = args.loss
stage = args.stage
assert stage == 1 or loss == 2, "Derived-pair expansion is currently restricted to loss two."
started = monotonic()
directory = Path(__file__).resolve().parent
table_path = directory / "e6-hydrodynamic-modp.json"
stress_path = directory / "e6-deformation-count.json"
table_data = json.loads(table_path.read_text())
stress_data = json.loads(stress_path.read_text())
prime = table_data["modulus"]
degrees = (2, 5, 6, 8, 9, 12)
initial = ((5, 5), (5, 6), (6, 6), (5, 8), (5, 9), (6, 8))
seed_triples = ((5, 5, 5), (5, 5, 6), (6, 6, 6))
if stage >= 2:
    initial += ((6, 9), (8, 8))
    seed_triples += ((5, 6, 6), (5, 5, 8))
if stage >= 3:
    initial += ((5, 12), (8, 9))
    seed_triples += ((5, 5, 9), (5, 6, 8))
if stage >= 4:
    initial += ((6, 12), (9, 9))
    seed_triples += ((5, 6, 9), (6, 6, 8))
if stage >= 5:
    initial += ((8, 12), (9, 12), (12, 12))
    seed_triples += ((5, 5, 12), (5, 6, 12), (6, 8, 12))
jets = {degree: s.symbols(f"u{degree}_0:12") for degree in degrees}
index = {variable: (degree, order) for degree, row in jets.items() for order, variable in enumerate(row)}
all_jets = tuple(index)
lam, mu, z = s.symbols("lam mu z")


def centered(value):
    value = int(value) % prime
    return value - prime if value > prime // 2 else value


@lru_cache(maxsize=256)
def D(expression):
    return s.expand(sum(
        s.diff(expression, variable) * jets[degree][order + 1]
        for variable in expression.free_symbols if variable in index
        for degree, order in (index[variable],)
        if order + 1 < len(jets[degree])
    ))


@lru_cache(maxsize=256)
def shifted(expression, spectral, order, sign=1):
    for _ in range(order):
        expression = s.expand(sign * (spectral * expression + D(expression)))
    return expression


def skew(expression, spectral):
    return s.expand(-sum(
        shifted(coefficient, spectral, powers[0], -1)
        for powers, coefficient in s.Poly(expression, z).terms()
    ))


def gen(left, expression, spectral, bracket):
    return s.expand(sum(
        s.diff(expression, variable) * shifted(bracket[left, right].subs(z, spectral), spectral, order)
        for variable in expression.free_symbols if variable in index
        for right, order in (index[variable],)
    ))


def right(expression, spectral, target, bracket):
    return skew(gen(target, expression, z, bracket), spectral)


def linear_jacobi(left, middle, target, base, correction):
    return s.expand(
        gen(left, correction[middle, target].subs(z, mu), lam, base)
        + gen(left, base[middle, target].subs(z, mu), lam, correction)
        - gen(middle, correction[left, target].subs(z, lam), mu, base)
        - gen(middle, base[left, target].subs(z, lam), mu, correction)
        - right(correction[left, middle].subs(z, lam), lam + mu, target, base)
        - right(base[left, middle].subs(z, lam), lam + mu, target, correction)
    )


def scalar_polynomial(entry):
    exponents = table_data["monomial_basis"].get(str(entry["weight"]), [])
    assert len(exponents) == len(entry["coefficients"])
    return s.expand(sum(
        centered(coefficient) * s.prod(jets[d][0] ** exponent for d, exponent in zip(degrees, powers))
        for coefficient, powers in zip(entry["coefficients"], exponents)
    ))


base = {}
for left, target in product(degrees, repeat=2):
    pair = f"{min(left, target)},{max(left, target)}"
    metric = scalar_polynomial(table_data["metric"][pair])
    entries = table_data["connection"][f"{left},{target}"]
    connection = sum(scalar_polynomial(entry) * jets[d][1] for d, entry in zip(degrees, entries))
    base[left, target] = s.expand(z * metric + connection)


def reduce_rational(expression):
    active = sorted(expression.free_symbols, key=s.default_sort_key)
    if not active:
        return s.Integer(centered(s.numer(expression) * pow(int(s.denom(expression)), -1, prime)))
    result = 0
    for powers, coefficient in s.Poly(expression, *active).terms():
        numerator, denominator = coefficient.as_numer_denom()
        residue = int(numerator) * pow(int(denominator), -1, prime) % prime
        result += centered(residue) * s.prod(variable**power for variable, power in zip(active, powers))
    return s.expand(result)


def monomials(R, maximum_weight):
    if R < 0:
        return []
    available = [
        (jets[d][order], d, d + order)
        for d in degrees if d <= R
        for order in range(min(maximum_weight - d, loss + 1) + 1)
    ]
    answer = []

    def recurse(position, remaining_R, remaining_weight, value, used_weight):
        if position == len(available):
            if remaining_R == 0:
                answer.append((value, used_weight))
            return
        variable, r_degree, weight = available[position]
        for exponent in range(min(remaining_R // r_degree, remaining_weight // weight) + 1):
            recurse(position + 1, remaining_R - exponent * r_degree,
                    remaining_weight - exponent * weight, value * variable**exponent,
                    used_weight + exponent * weight)
    recurse(0, R, maximum_weight, s.Integer(1), 0)
    return answer


correction = {}
unknowns = []
stress_parameters = []
central = s.Symbol("central")
correction[2, 2] = central * z**3 if loss == 2 else s.Integer(0)
if loss == 2:
    unknowns.append(central)
    stress_parameters.append(str(central))
for degree in degrees[1:]:
    expressions = next((
        block["fixed_stress_quotient_representatives"]
        for block in stress_data["mixed_virasoro_blocks"]
        if block["generator_weight"] == degree and block["additional_R_decrease"] == loss
    ), [])
    symbols = s.symbols(f"stress{degree}_0:{len(expressions)}")
    correction[2, degree] = s.expand(sum(
        coefficient * reduce_rational(s.sympify(expression))
        for coefficient, expression in zip(symbols, expressions)
    ))
    correction[degree, 2] = skew(correction[2, degree], z)
    unknowns.extend(symbols)
    stress_parameters.extend(str(coefficient) for coefficient in symbols)

pair_basis = {}
pair_symbols = {}
for left, target in initial:
    leading_R = left + target - 2
    total_weight = left + target - 1
    basis = [
        s.expand(z ** (total_weight - weight) * term)
        for term, weight in monomials(leading_R - loss, total_weight)
    ]
    basis.sort(key=s.default_sort_key)
    symbols = s.symbols(f"q{left}_{target}_0:{len(basis)}")
    pair_basis[left, target] = basis
    pair_symbols[left, target] = symbols
    correction[left, target] = s.expand(sum(coefficient * term for coefficient, term in zip(symbols, basis)))
    if left != target:
        correction[target, left] = skew(correction[left, target], z)
    unknowns.extend(symbols)
unknowns = tuple(unknowns)
expected_size = {2: 133, 4: 157, 6: 115}[loss]
if stage > 1:
    expected_size = {2: 224, 3: 338, 4: 526, 5: 1108}[stage]
assert len(unknowns) == expected_size, len(unknowns)
print("Loss", loss, "columns", len(unknowns), "stress parameters", stress_parameters, flush=True)

equations = []
equation_blocks = []


def append_equations(expression, label):
    if expression == 0:
        equation_blocks.append({"label": label, "start": len(equations), "count": 0})
        return
    active = [variable for variable in all_jets if variable in expression.free_symbols]
    values = s.Poly(expression, lam, mu, z, *active).coeffs()
    start = len(equations)
    # Coefficients remain linear in the unknowns; reduce them only at matrix stage.
    equations.extend(values)
    equation_blocks.append({"label": label, "start": start, "count": len(values)})


for left, target in initial:
    if left == target:
        append_equations(s.expand(correction[left, target] - skew(correction[left, target], z)),
                         f"skew {left},{target}")
for left, target in initial:
    append_equations(linear_jacobi(2, left, target, base, correction), f"Jacobi 2,{left},{target}")
    print("Stress pair", left, target, "rows", len(equations),
          "seconds", round(monotonic() - started, 2), flush=True)
for triple in seed_triples:
    append_equations(linear_jacobi(*triple, base, correction), "Jacobi " + ",".join(map(str, triple)))
    print("Seed triple", triple, "rows", len(equations),
          "seconds", round(monotonic() - started, 2), flush=True)

matrix, rhs = s.linear_eq_to_matrix(equations, unknowns)
assert not any(rhs)
numeric = np.array(matrix.tolist(), dtype=object)
numeric = np.array([[int(value) % prime for value in row] for row in numeric], dtype=np.int64)
pivots = {}
pivot_original_rows = []
pivot_values = []
for row_number, row in enumerate(numeric):
    work = row.copy()
    for column in sorted(pivots):
        if work[column]:
            work = (work - int(work[column]) * pivots[column]) % prime
    nonzero = np.flatnonzero(work)
    if not len(nonzero):
        continue
    column = int(nonzero[0])
    pivot_values.append(int(work[column]))
    pivot_original_rows.append(row_number)
    work = work * pow(int(work[column]), -1, prime) % prime
    pivots[column] = work
rank = len(pivots)
free_columns = [column for column in range(len(unknowns)) if column not in pivots]
nullspace = []
for free_column in free_columns:
    vector = np.zeros(len(unknowns), dtype=np.int64)
    vector[free_column] = 1
    for column in sorted(pivots, reverse=True):
        vector[column] = -sum(int(a) * int(b) for a, b in zip(pivots[column][column + 1:], vector[column + 1:])) % prime
    assert all(sum(int(a) * int(b) for a, b in zip(row, vector)) % prime == 0 for row in numeric)
    nullspace.append(vector.tolist())
print("CERTIFICATE", "loss", loss, "rows", matrix.rows, "columns", matrix.cols,
      "rank", rank, "kernel", len(free_columns), "seconds", round(monotonic() - started, 2), flush=True)

# The sole even generator change preserving the full T-row:
# it kills the weak seeds and changes only the weight-twelve generator.
boundary_vector = None
if loss == 2:
    block = next(block for block in stress_data["mixed_virasoro_blocks"]
                 if block["generator_weight"] == 12 and block["additional_R_decrease"] == 2)
    assert len(block["primary_generator_changes"]) == 1
    change = reduce_rational(s.sympify(block["primary_generator_changes"][0]))
    values = {variable: 0 for variable in unknowns}
    for pair in initial:
        expression = s.expand(-sum(
            s.diff(base[pair], variable) * shifted(change, 0, order)
            for variable in base[pair].free_symbols if variable in index
            for degree, order in (index[variable],) if degree == 12
        ))
        active = sorted(set().union(*(term.free_symbols for term in pair_basis[pair])) - {z},
                        key=s.default_sort_key)
        polynomial = s.Poly(expression, z, *active)
        for symbol, term in zip(pair_symbols[pair], pair_basis[pair]):
            powers = s.Poly(term, z, *active).monoms()[0]
            values[symbol] = int(polynomial.coeff_monomial(powers)) % prime
        reconstructed = sum(values[symbol] * term for symbol, term in zip(pair_symbols[pair], pair_basis[pair]))
        assert all(int(coefficient) % prime == 0
                   for coefficient in s.Poly(s.expand(expression - reconstructed), z, *active).coeffs())
    boundary_vector = [values[variable] for variable in unknowns]
    assert any(boundary_vector)
    assert all(sum(int(a) * int(b) for a, b in zip(row, boundary_vector)) % prime == 0 for row in numeric)
    print("Nonzero residual gauge vector verified.", flush=True)

pivot_columns = sorted(pivots)
result = {
    "loss": loss, "stage": stage, "modulus": prime, "rows": matrix.rows, "columns": matrix.cols,
    "rank": rank, "kernel_dimension_modp": len(free_columns),
    "unknown_order": [str(variable) for variable in unknowns],
    "stress_parameters": stress_parameters,
    "pair_basis": {f"{left},{target}": [str(term) for term in pair_basis[left, target]]
                   for left, target in initial},
    "equation_blocks": equation_blocks,
    "pivot_row_indices": pivot_original_rows,
    "pivot_column_indices": pivot_columns,
    "pivot_values": pivot_values,
    "nonzero_minor": numeric[pivot_original_rows, :][:, pivot_columns].tolist(),
    "nullspace_modp": nullspace,
    "residual_gauge_vector_modp": boundary_vector,
    "sources": {
        table_path.name: hashlib.sha256(table_path.read_bytes()).hexdigest(),
        stress_path.name: hashlib.sha256(stress_path.read_bytes()).hexdigest(),
    },
    "seconds": monotonic() - started,
}
suffix = "" if stage == 1 else f"-stage{stage}"
output = directory / f"e6-seed-jacobi-loss{loss}{suffix}.json"
output.write_text(json.dumps(result, indent=2) + "\n")
print("Wrote", output.name, flush=True)
