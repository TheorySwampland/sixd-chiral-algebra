# /// script
# dependencies = ["sympy"]
# ///
"""Global, conformally homogeneous negative-R PVA cohomology for A2.

The ansatz exhausts all polynomial generator brackets of the indicated
bidegrees. Run with uv run .../coxeter-a2-cohomology.py.
"""
import itertools
import sympy as s

T = s.symbols("T0:12")
W = s.symbols("W0:12")
fields = (T, W)
lam, mu, z, eps = s.symbols("lam mu z eps")
c, d, f = s.symbols("c d f")
a = s.symbols("a0:3")
b = s.symbols("b0:3")
q = s.symbols("q0:4")
unknowns = (c, d, f) + a + b + q


def D(value):
    return s.expand(sum(
        s.diff(value, row[j]) * row[j + 1]
        for row in fields for j in range(len(row) - 1)
    ))


def shifted(value, spectral, degree, sign=1):
    for _ in range(degree):
        value = s.expand(sign * (spectral * value + D(value)))
    return value


def skew(value, spectral):
    return s.expand(-sum(
        shifted(coeff, spectral, power[0], -1)
        for power, coeff in s.Poly(value, z).terms()
    ))


def generator_bracket(i, value, spectral, table):
    return s.expand(sum(
        s.diff(value, jet) * shifted(table[i, j].subs(z, spectral), spectral, order)
        for j, row in enumerate(fields)
        for order, jet in enumerate(row[:-1])
        if s.diff(value, jet) != 0
    ))


def bracket_with_generator(value, spectral, k, table):
    return skew(generator_bracket(k, value, z, table), spectral)


def jacobi(i, j, k, table):
    return s.expand(
        generator_bracket(i, table[j, k].subs(z, mu), lam, table)
        - generator_bracket(j, table[i, k].subs(z, lam), mu, table)
        - bracket_with_generator(table[i, j].subs(z, lam), lam + mu, k, table)
    )


base = {
    (0, 0): T[1] + 2 * z * T[0],
    (0, 1): W[1] + 3 * z * W[0],
    (1, 0): 2 * W[1] + 3 * z * W[0],
    (1, 1): 6 * T[0] * T[1] + 6 * z * T[0] ** 2,
}
table = dict(base)
table[0, 0] += eps * c * z**3
table[0, 1] += eps * (
    a[0] * z**2 * T[0] + a[1] * z * T[1] + a[2] * T[2] + d * z**4
)
table[1, 0] = skew(table[0, 1], z)
table[1, 1] += eps * (
    b[0] * z**2 * W[0] + b[1] * z * W[1] + b[2] * W[2]
    + sum(q[j] * z ** (3 - j) * T[j] for j in range(4))
    + f * z**5
)

equations = []
for triple in ((0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)):
    expression = jacobi(*triple, table)
    assert expression.coeff(eps, 0) == 0
    equations.extend(s.Poly(expression.coeff(eps, 1), lam, mu, *T, *W).coeffs())
equations.extend(s.Poly(
    s.expand(table[1, 1] - skew(table[1, 1], z)).coeff(eps, 1), z, *T, *W
).coeffs())
matrix, rhs = s.linear_eq_to_matrix(equations, unknowns)
assert matrix.rank() == len(unknowns) - 2
solution = next(iter(s.linsolve((matrix, rhs), unknowns)))

C, G = s.symbols("C G")
canonical = {
    key: s.expand(value.subs({q[3]: 3 * C / 4, b[2]: 2 * G}))
    for key, value in zip(unknowns, solution)
}
assert canonical[c] == C
assert canonical[d] == canonical[f] == 0
assert [canonical[x] for x in a] == [2 * G, 0, 0]
assert [canonical[x] for x in b] == [0, 4 * G, 2 * G]
assert [canonical[x] for x in q] == [15 * C / 4, 45 * C / 8, 27 * C / 8, 3 * C / 4]
solved = {key: s.expand(value.subs(canonical)) for key, value in table.items()}
for triple in itertools.product(range(2), repeat=3):
    assert jacobi(*triple, solved).coeff(eps, 1) == 0

# Compute the exact direction independently from W -> W + G*D(T).
change = (s.Integer(0), G * T[1])


def evolutionary(value):
    return s.expand(sum(
        s.diff(value, jet) * shifted(change[i], 0, order)
        for i, row in enumerate(fields) for order, jet in enumerate(row[:-1])
    ))


for i, j in itertools.product(range(2), repeat=2):
    boundary = (
        bracket_with_generator(change[i], z, j, base)
        + generator_bracket(i, change[j], z, base)
        - evolutionary(base[i, j])
    )
    expected = solved[i, j].coeff(eps, 1).subs(C, 0)
    assert s.expand(boundary - expected) == 0

# The central infinitesimal direction integrates as a PVA with a quadratic
# central correction in the WW bracket. This is not the chiral quantum bracket.
F = s.symbols("F")
integrated = {key: value.subs(G, 0) for key, value in solved.items()}
integrated[1, 1] += eps**2 * F * z**5
higher = []
for triple in itertools.product(range(2), repeat=3):
    expression = jacobi(*triple, integrated)
    higher.extend(s.Poly(expression, eps, lam, mu, *T, *W).coeffs())
nonzero_higher = [value for value in higher if value != 0]
F_solution = s.solve(nonzero_higher, F)
assert F in F_solution
integrated = {key: s.expand(value.subs(F_solution)) for key, value in integrated.items()}
for triple in itertools.product(range(2), repeat=3):
    assert jacobi(*triple, integrated) == 0

# Normal coordinate at a generic reflection stratum:
# T=u+v^2/2 and W=(6uv-v^3)/sqrt(6).
u, v = s.symbols("u v")
coordinates = s.Matrix([u + v**2 / 2, (6 * u * v - v**3) / s.sqrt(6)])
inverse_jacobian = coordinates.jacobian([u, v]).inv()
normal = inverse_jacobian[0, :].subs(u, 0)
third_pole_matrix = s.diag(C, s.Rational(15, 4) * C * v**2 / 2)
normal_central = s.simplify((normal * third_pole_matrix * normal.T)[0])
assert normal_central == C / 4

print("13-coefficient negative-R cocycle kernel: dimension 2.")
print("Exact direction: W -> W + G*D(T); cohomology dimension 1 at R shift -2.")
print("All ordered generator Jacobi identities verified.")
print("PVA quadratic central correction:", F_solution[F])
print("Generic reflection normal central coefficient:", normal_central)
