# /// script
# dependencies = ["sympy"]
# ///
"""Exact checks for the Pfaffian raising lemma and physical D parameter.

Run with uv run research/sixd-ade-chiral-algebra/work/pfaffian-generation.py.
These checks supplement, rather than replace, the mode argument in the note.
"""

import sympy as s

c, h, n, m = s.symbols("c h n m")
D = (2 * h + 1) * c + 2 * h * (8 * h - 5)
E = (h + 1) * c + 3 * h**2 - 7 * h + 2
A = 4 * (8 * h - 11) / D
B = (16 * h + 5 * c) / (h * D)
a = 6 * (2 * c * h**2 + 3 * c * h - 9 * c + 16 * h**3 - 74 * h**2 + 84 * h - 22) / (D * E)
b = 12 * (6 * c * h**2 - 6 * c * h - 2 * c + 8 * h**3 - 15 * h**2 + 9 * h) / (h * D * E)
d = (c - h) * (5 * c + 22) / (h * D * E)


def eq(left, right):
    assert s.cancel(left - right) == 0


# The three-point Ward vectors for a quartic insertion on a weight-h state.
G2 = s.Matrix([[4 * h + c / 2, 6 * h], [6 * h, 4 * h * (2 * h + 1)]])
G3 = s.Matrix([
    [6 * h + 2 * c, 10 * h, 24 * h],
    [10 * h, h * (8 * h + 8 + c), 12 * h * (3 * h + 1)],
    [24 * h, 12 * h * (3 * h + 1), 24 * h * (h + 1) * (2 * h + 1)],
])
for left, right in zip(G2 * s.Matrix([A, B]), [8, 20]):
    eq(left, right)
for left, right in zip(G3 * s.Matrix([a, b, d]), [12, 36, 120]):
    eq(left, right)


def C(ell):
    return (h - ell - 2) / ((ell + 1) * (ell + 2))


# Quasi-associativity correction, verified exactly at several derivative orders.
for ell in range(25):
    assoc = -1 + (h + ell) / 2
    assoc += sum(
        (-1) ** j * s.factorial(ell) / s.factorial(ell - j)
        * ((j + 1) * h + ell - j) / s.factorial(j + 2)
        for j in range(1, ell + 1)
    )
    eq(assoc, C(ell))

K = (5 * c + 22) * (2 * h + m + 2) * (
    c * m**2 + 3 * c * m + 2 * c + 4 * h**3 - 6 * h**2 - h * m**2 - 3 * h * m
) / (h * (m + 1) * (m + 2) * D * E)
eq(K, 2 * B + 2 * A * C(m) + m * a * C(m) + m * (b - a) * C(m - 1) + m * d)
# At m=0, the last Wick term must be retained before simplifying.
eq(K.subs(m, 0), 2 * B + A * (h - 2) + (b - a) * (h - 1))

cn = n * (4 * n - 3) ** 2
ell = -2 * n + 1  # -h^vee-1; the shifted DS level is -1.
ds_c = -n * (5 - 10 * n + 4 * n**2 - 2 * ell + 2 * n * ell) * (4 - 8 * n + 4 * n**2 - ell + 2 * n * ell) / (ell + 2 * n - 2)
eq(ds_c, cn)
H = 5 * cn + 22
physical_K = (2 * m + 3) ** 2 * (m + 2 * n + 2) * H / (
    n * (m + 1) * (m + 2) * (2 * n - 1) * (2 * n + 1) ** 2 * (4 * n - 1) ** 2
)
eq(K.subs({c: cn, h: n}), physical_K)

# Stress-family coefficient in [U_m,U_-m], with <UU>=c/4.
stress = sum(
    s.prod(m + 3 - k for k in range(5 - ell)) / s.factorial(5 - ell)
    * 2 * s.rf(2, ell) ** 2 * (-1) ** ell / (s.factorial(ell) * s.rf(4, ell))
    for ell in range(6)
)
eq(stress, m * (7 * m**4 - 49 * m**2 + 54) / 420)
eq(stress.subs(m, 3) - 4 * stress.subs(m, 2) + 5 * stress.subs(m, 1), 2)

# Minimal-Pfaffian parameter and the Kanade-Linshaw D curve.
P = c**2 * (2 * h**2 - 2 * h - 9) + 3 * c * (12 * h**3 - 49 * h**2 + 40 * h - 2) + 2 * h * (12 * h**2 + 5 * h - 14)
D2 = c * (h - 2) * (2 * h - 3) + h * (4 * h - 5)
gamma = 144 * P**2 / (c * (5 * c + 22) * E * D2 * D)
Q = 64 * n**4 - 144 * n**3 - 116 * n**2 + 69 * n + 82
physical_gamma = 72 * Q**2 / (n * (2 * n - 1) * (2 * n + 1) ** 2 * (4 * n - 7) ** 2 * (4 * n - 3) ** 2 * H)
eq(gamma.subs({c: cn, h: n}), physical_gamma)
charge_ratio = -n * (2 * n - 1) * (2 * n + 1) ** 2 * (4 * n - 1) / (6 * Q)
eq((-h * E * D / (12 * P)).subs({c: cn, h: n}), charge_ratio)
eq(charge_ratio.subs(n, 4), -1)
curve_A = -3 * c + 10 * n - 2 * c * n - 19 * n**2 + 2 * c * n**2 + 12 * n**3
curve_B = -6 * c - 9 * c**2 - 28 * n + 120 * c * n - 2 * c**2 * n + 10 * n**2 - 147 * c * n**2 + 2 * c**2 * n**2 + 24 * n**3 + 36 * c * n**3
physical_lambda = Q / (7 * (n - 1) * (4 * n - 1) * (16 * n**2 - 16 * n - 17) * H)
# KL corrected the sign of the D curve in v4; it remains corrected in v6.
eq((curve_B / (7 * (c - 1) * (5 * c + 22) * curve_A)).subs(c, cn), physical_lambda)
x = (2 * c - 1) * (7 * c + 68) * (h - 4) * (c * h + 3 * c + 48 * h**2 - 52 * h) / (6 * (c + 24) * P)
lambda_from_x = -(7 * c + 68) / ((c - 1) * (84 * (c + 24) * x - 49 * (7 * c + 68)))
eq(lambda_from_x.subs({c: cn, h: n}), physical_lambda)
eq(lambda_from_x.subs(h, 4), 1 / (49 * (c - 1)))
eq((curve_B / (7 * (c - 1) * (5 * c + 22) * curve_A)).subs(n, 4), 1 / (49 * (c - 1)))

# The universal quartic normalization does not vanish at the physical point.
normalization_factor = 1 - 49 * physical_lambda**2 * (cn - 25) * (cn - 1)
regular_factor = 24 * (2 * n - 1) ** 2 * (2 * n + 1) ** 2 * (4 * n - 7) ** 2 * (16 * n**2 - 16 * n + 1) * (cn + 24) / ((n - 1) * (16 * n**2 - 16 * n - 17) ** 2 * H**2)
eq(normalization_factor, regular_factor)

print("Ward, associator, raising, commutator and D-parameter checks passed.")
print("D4 K_0,K_2,K_4,K_6:", [s.factor(physical_K.subs({n: 4, m: j})) for j in (0, 2, 4, 6)])
print("D4 lambda and invariant gamma:", physical_lambda.subs(n, 4), physical_gamma.subs(n, 4))
print("KL v6 and Prochazka parameters agree; universal quartic normalization is regular.")
