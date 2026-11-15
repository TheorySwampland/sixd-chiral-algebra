# /// script
# dependencies = ["sympy"]
# ///
"""Exhaustive conformally homogeneous negative-R PVA H^2 for type A3.

Single-process exact rational linear algebra. No A2 calculation is rerun.
"""
from functools import lru_cache
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
from time import monotonic
import sympy as s

started = monotonic()
degrees = (2, 3, 4)
rows = tuple(s.symbols(f"{name}0:12") for name in ("T", "W", "V"))
T, W, V = rows
jet_index = {u: (i, m) for i, row in enumerate(rows) for m, u in enumerate(row)}
lam, mu, z = s.symbols("lam mu z")
all_jets = tuple(jet_index)


@lru_cache(maxsize=256)
def D(expr):
    return s.expand(sum(
        s.diff(expr, u) * rows[i][m + 1]
        for u in expr.free_symbols
        if u in jet_index
        for i, m in (jet_index[u],)
        if m + 1 < len(rows[i])
    ))


@lru_cache(maxsize=256)
def shifted(expr, spectral, order, sign=1):
    for _ in range(order):
        expr = s.expand(sign * (spectral * expr + D(expr)))
    return expr


def skew(expr, spectral):
    return s.expand(-sum(
        shifted(coefficient, spectral, powers[0], -1)
        for powers, coefficient in s.Poly(expr, z).terms()
    ))


def gen(i, expr, spectral, table):
    return s.expand(sum(
        s.diff(expr, u) * shifted(table[i, j].subs(z, spectral), spectral, order)
        for u in expr.free_symbols
        if u in jet_index
        for j, order in (jet_index[u],)
    ))


def right(expr, spectral, k, table):
    return skew(gen(k, expr, z, table), spectral)


def jacobi(i, j, k, table):
    return s.expand(
        gen(i, table[j, k].subs(z, mu), lam, table)
        - gen(j, table[i, k].subs(z, lam), mu, table)
        - right(table[i, j].subs(z, lam), lam + mu, k, table)
    )


def linear_jacobi(i, j, k, base, correction):
    return s.expand(
        gen(i, correction[j, k].subs(z, mu), lam, base)
        + gen(i, base[j, k].subs(z, mu), lam, correction)
        - gen(j, correction[i, k].subs(z, lam), mu, base)
        - gen(j, base[i, k].subs(z, lam), mu, correction)
        - right(correction[i, j].subs(z, lam), lam + mu, k, base)
        - right(base[i, j].subs(z, lam), lam + mu, k, correction)
    )


# Newton elimination for four traceless eigenvalues:
# p5=5*p2*p3/6; p6=3*p2*p4/4+p3^2/3-p2^3/8.
power = {0: s.Integer(4), 1: s.Integer(0), 2: 2 * T[0], 3: W[0], 4: V[0]}
power[5] = s.Rational(5, 6) * power[2] * power[3]
power[6] = s.Rational(3, 4) * power[2] * power[4] + power[3]**2 / 3 - power[2]**3 / 8
scales = (s.Rational(1, 2), s.Integer(1), s.Integer(1))
base = {}
for i, di in enumerate(degrees):
    for j, dj in enumerate(degrees):
        metric = di * dj * (power[di + dj - 2] - power[di - 1] * power[dj - 1] / 4)
        connection = di * dj * (
            s.Rational(di - 1, di + dj - 2) * D(power[di + dj - 2])
            - power[dj - 1] * D(power[di - 1]) / 4
        )
        base[i, j] = s.expand(scales[i] * scales[j] * (z * metric + connection))


def monomials(max_R, max_weight):
    """All jet monomials within the two positive bounds, including 1."""
    available = [
        (rows[i][m], degree, degree + m)
        for i, degree in enumerate(degrees)
        for m in range(max_weight - degree + 1)
        if degree <= max_R
    ]
    result = []

    def recurse(position, r_left, w_left, expr, r_used, w_used):
        if position == len(available):
            result.append((expr, r_used, w_used))
            return
        variable, r_degree, weight = available[position]
        for exponent in range(min(r_left // r_degree, w_left // weight) + 1):
            recurse(
                position + 1, r_left - exponent * r_degree, w_left - exponent * weight,
                expr * variable**exponent, r_used + exponent * r_degree, w_used + exponent * weight,
            )

    recurse(0, max_R, max_weight, s.Integer(1), 0, 0)
    return result


basis = {}
metadata = []
unknowns = []
correction = {}
for i in range(3):
    for j in range(i, 3):
        conformal_output = degrees[i] + degrees[j] - 1
        leading_R = degrees[i] + degrees[j] - 2
        entries = []
        for monomial, r_degree, weight in monomials(leading_R - 1, conformal_output):
            term = s.expand(z ** (conformal_output - weight) * monomial)
            entries.append((leading_R - r_degree, term))
        entries.sort(key=lambda item: (item[0], s.default_sort_key(item[1])))
        basis[i, j] = [term for _, term in entries]
        symbols = s.symbols(f"q{i}{j}_0:{len(entries)}")
        unknowns.extend(symbols)
        correction[i, j] = sum(coefficient * term for coefficient, (_, term) in zip(symbols, entries))
        for coefficient, (decrease, term) in zip(symbols, entries):
            metadata.append((coefficient, i, j, decrease, term))
        if i != j:
            correction[j, i] = skew(correction[i, j], z)
unknowns = tuple(unknowns)
assert len(unknowns) == 66
print("Ansatz by pair:", {str(pair): len(value) for pair, value in basis.items()}, flush=True)

equations = []


def append_equations(expr):
    if expr != 0:
        active = [u for u in all_jets if u in expr.free_symbols]
        equations.extend(s.Poly(expr, lam, mu, z, *active).coeffs())


for i in range(3):
    append_equations(s.expand(correction[i, i] - skew(correction[i, i], z)))
for triple in combinations_with_replacement(range(3), 3):
    assert jacobi(*triple, base) == 0, ("base Jacobi", triple)
    append_equations(linear_jacobi(*triple, base, correction))
    print("Jacobi", triple, "equations", len(equations), "seconds", round(monotonic() - started, 2), flush=True)

matrix, rhs = s.linear_eq_to_matrix(equations, unknowns)
assert not any(rhs)
reduced, pivots = matrix.rref()
kernel = matrix.nullspace()
rank = len(pivots)
print("Exact matrix:", matrix.rows, "x", matrix.cols, "rank", rank, "kernel", len(kernel), flush=True)

# Enumerate every allowable coordinate change independently.
gauge = []
for i, degree in enumerate(degrees):
    for monomial, _, weight in monomials(degree - 1, degree):
        if weight == degree:
            change = [s.Integer(0)] * 3
            change[i] = monomial
            gauge.append(tuple(change))
assert set(gauge) == {(0, T[1], 0), (0, 0, W[1]), (0, 0, T[2])}


def evolutionary(expr, change):
    return s.expand(sum(
        s.diff(expr, u) * shifted(change[i], 0, order)
        for u in expr.free_symbols if u in jet_index
        for i, order in (jet_index[u],)
    ))


def boundary(change):
    return {
        (i, j): s.expand(
            right(change[i], z, j, base) + gen(i, change[j], z, base)
            - evolutionary(base[i, j], change)
        )
        for i, j in product(range(3), repeat=2)
    }


def table_vector(table):
    result = []
    for _, i, j, _, monomial in metadata:
        powers = s.Poly(monomial, z, *all_jets).monoms()[0]
        result.append(s.Poly(table[i, j], z, *all_jets).coeff_monomial(powers))
    reconstructed = {
        pair: s.expand(sum(result[unknowns.index(symbol)] * term
                           for symbol, i, j, _, term in metadata if (i, j) == pair))
        for pair in basis
    }
    assert all(s.expand(reconstructed[pair] - table[pair]) == 0 for pair in basis)
    return s.Matrix(result)


boundaries = [table_vector(boundary(change)) for change in gauge]
boundary_matrix = s.Matrix.hstack(*boundaries)
boundary_rank = boundary_matrix.rank()
assert matrix * boundary_matrix == s.zeros(matrix.rows, len(boundaries))
assert boundary_rank == 3
quotient_dimension = len(kernel) - boundary_rank
assert quotient_dimension == 1
graded_counts = {}
for decrease in sorted({entry[3] for entry in metadata}):
    columns = [index for index, entry in enumerate(metadata) if entry[3] == decrease]
    restricted_rank = matrix[:, columns].rank()
    restricted_boundary_rank = boundary_matrix[columns, :].rank()
    graded_counts[decrease] = {
        "cochains": len(columns),
        "rank": restricted_rank,
        "cocycles": len(columns) - restricted_rank,
        "boundaries": restricted_boundary_rank,
        "cohomology": len(columns) - restricted_rank - restricted_boundary_rank,
    }

# Select a representative with coefficient one in Q(T,T)=lambda^3.
central_index = next(index for index, (_, i, j, _, term) in enumerate(metadata)
                     if (i, j) == (0, 0) and term == z**3)
representative = next(vector / vector[central_index]
                      for vector in kernel if vector[central_index] != 0)
# Remove any exact ambiguity by setting three linearly independent gauge
# coordinates to zero. This is a linear gauge, not a primary normalization.
_, boundary_pivots = boundary_matrix.T.rref()
gauge_rows = tuple(boundary_pivots)
gauge_coefficients = boundary_matrix[list(gauge_rows), :].inv() * representative[list(gauge_rows), :]
representative = representative - boundary_matrix * gauge_coefficients
assert representative[central_index] == 1
parameter_map = dict(zip(unknowns, representative))
final_table = {pair: s.expand(expr.subs(parameter_map)) for pair, expr in correction.items()}
for triple in product(range(3), repeat=3):
    assert linear_jacobi(*triple, base, final_table) == 0, triple
assert all(coefficient == 0 or metadata[index][3] == 2
           for index, coefficient in enumerate(representative))

# Generic reflection stratum: eigenvalues
# (-(a+b)/2+x/sqrt(2), -(a+b)/2-x/sqrt(2), a, b), with u=x^2/2.
x, u, tangent_a, tangent_b = s.symbols("x u tangent_a tangent_b")
eigenvalues = (
    -(tangent_a + tangent_b) / 2 + x / s.sqrt(2),
    -(tangent_a + tangent_b) / 2 - x / s.sqrt(2),
    tangent_a, tangent_b,
)
coordinates = []
for degree, scale in zip(degrees, scales):
    polynomial = s.Poly(s.expand(scale * sum(value**degree for value in eigenvalues)), x)
    assert all(power[0] % 2 == 0 for power, _ in polynomial.terms())
    coordinates.append(s.expand(sum(
        coefficient * (2 * u) ** (power[0] // 2)
        for power, coefficient in polynomial.terms()
    )))
normal_row = s.Matrix(coordinates).jacobian([u, tangent_a, tangent_b]).inv()[0, :].subs(u, 0)
constant_jet = {
    jet: (coordinates[i].subs(u, 0) if order == 0 else 0)
    for jet, (i, order) in jet_index.items()
}
third_order_symbol = s.Matrix(3, 3, lambda i, j:
    s.expand(final_table[i, j]).coeff(z, 3).subs(constant_jet))
normal_central = s.factor((normal_row * third_order_symbol * normal_row.T)[0])
assert normal_central == s.Rational(1, 10)
print("Boundary rank:", boundary_rank, "cohomology dimension:", quotient_dimension, flush=True)
print("Surviving additional R decrease: 2; all 27 ordered triples verified.", flush=True)
print("By additional R decrease:", graded_counts, flush=True)
print("Generic reflection normal coefficient:", normal_central, flush=True)
for pair in basis:
    print("Q", pair, "=", final_table[pair], flush=True)
result = {
    "cochain_dimension": len(unknowns),
    "equation_count": matrix.rows,
    "jacobi_rank": rank,
    "cocycle_dimension": len(kernel),
    "boundary_dimension": boundary_rank,
    "cohomology_dimension": quotient_dimension,
    "surviving_R_decrease": 2,
    "graded_counts": graded_counts,
    "normal_reflection_coefficient": str(normal_central),
    "gauge_changes": [[str(value) for value in change] for change in gauge],
    "representative": {str(pair): str(final_table[pair]) for pair in basis},
    "seconds": monotonic() - started,
}
output = Path(__file__).with_name("coxeter-a3-result.json")
output.write_text(json.dumps(result, indent=2) + "\n")
print("Wrote", output.name, "seconds", round(monotonic() - started, 2), flush=True)
