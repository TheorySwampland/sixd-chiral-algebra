# /// script
# dependencies = ["sympy"]
# ///
"""Exact low E6 metric and connection from 27 minuscule linear forms.

No six-variable polynomial expansion is used. Chevalley and Solomon basis
dimensions make the nonsingular evaluation systems polynomial certificates.
"""

from functools import lru_cache, reduce
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path

import sympy as s

spec = spec_from_file_location("exceptional_seed", Path(__file__).with_name("exceptional-seed.py"))
seed = module_from_spec(spec)
spec.loader.exec_module(seed)
FORM = tuple(
    root[:5] + (root[5] + root[6] - root[7],)
    for root in seed.e8_root()
    if (root[5] - root[6], root[6] + root[7]) == (-2, 0)
)
assert len(FORM) == 27
METRIC = s.diag(1, 1, 1, 1, 1, s.Rational(1, 3))
DEGREES = (2, 5, 6, 8, 9, 12)


@lru_cache(None)
def data(point):
    linear = [sum(a * x for a, x in zip(form, point)) for form in FORM]
    values, gradients, hessians = {}, {}, {}
    for degree in DEGREES:
        values[degree] = sum(z**degree for z in linear)
        gradients[degree] = s.Matrix([
            degree * sum(form[i] * z ** (degree - 1) for form, z in zip(FORM, linear))
            for i in range(6)
        ])
        hessians[degree] = s.Matrix(6, 6, lambda i, j:
            degree * (degree - 1)
            * sum(form[i] * form[j] * z ** (degree - 2) for form, z in zip(FORM, linear))
        )
    return values, gradients, hessians


def metric(point, left, right):
    _, gradient, _ = data(point)
    return (gradient[left].T * METRIC * gradient[right])[0]


def connection(point, left, right):
    _, gradient, hessian = data(point)
    # {f_left lambda f_right} = g lambda + B_left,right.
    return hessian[left] * METRIC * gradient[right]


def primitive_integer_row(row):
    denominator = s.ilcm(*(s.denom(x) for x in row))
    integral = [int(x * denominator) for x in row]
    divisor = reduce(gcd, integral)
    return [x // divisor for x in integral]


def certify(label, rows, expected):
    reduced = [primitive_integer_row(row) for row in rows]
    coefficient = s.Matrix([row[:-1] for row in reduced])
    target = s.Matrix([row[-1] for row in reduced])
    determinant = coefficient.det()
    assert determinant != 0
    solution = coefficient.inv() * target
    assert solution == s.Matrix(expected), (label, solution)
    print(label, "coefficients =", list(solution), "; reduced determinant =", determinant)
    return solution


quadratic = s.Matrix(6, 6, lambda i, j: sum(form[i] * form[j] for form in FORM))
assert quadratic == s.diag(24, 24, 24, 24, 24, 72)
print("f2=24*(x1^2+...+x5^2+3*x6^2); T=f2/48.")

POINTS = ((1, 2, 3, 4, 5, 6), (1, 0, 2, 0, 3, 1), (2, -1, 3, 1, -2, 4))
for label, pair, count, basis, expected in (
    ("g55", (5, 5), 3, lambda f: [f[8], f[2] * f[6], f[2] ** 4],
     [240, -s.Rational(160, 3), s.Rational(25, 108)]),
    ("g56", (5, 6), 2, lambda f: [f[9], f[2] ** 2 * f[5]],
     [s.Rational(1440, 7), -5]),
    ("g58", (5, 8), 3, lambda f: [f[2] * f[9], f[5] * f[6], f[2] ** 3 * f[5]],
     [s.Rational(4880, 63), s.Rational(320, 3), -s.Rational(115, 27)]),
):
    rows = [basis(data(point)[0]) + [metric(point, *pair)] for point in POINTS[:count]]
    certify(label, rows, expected)

point56 = (1, 2, 3, 0, 0, 1)
f, gradient, _ = data(point56)
basis56 = [gradient[9], f[2] ** 2 * gradient[5], f[2] * f[5] * gradient[2]]
target56 = connection(point56, 5, 6)
certify("B56", [[column[i] for column in basis56] + [target56[i]] for i in (0, 1, 2)],
        [s.Rational(640, 7), 0, -10])

connection_points = (
    (1, 0, 0, 0, 0, 1),
    (1, 1, 0, 0, 0, 1),
    (1, 2, 0, 0, 0, 1),
    (1, 2, 1, 0, 0, 1),
)
row_indices = ((0, 0), (1, 0), (1, 5), (2, 0), (2, 1), (3, 0))
rows58 = []
for point_index, component in row_indices:
    point = connection_points[point_index]
    f, gradient, _ = data(point)
    basis = [
        f[9] * gradient[2], f[2] ** 2 * f[5] * gradient[2],
        f[6] * gradient[5], f[2] ** 3 * gradient[5],
        f[5] * gradient[6], f[2] * gradient[9],
    ]
    rows58.append([column[component] for column in basis] + [connection(point, 5, 8)[component]])
certify("B58", rows58, [
    s.Rational(400, 63), -s.Rational(235, 54), s.Rational(208, 3),
    -s.Rational(5, 3), s.Rational(40, 3), s.Rational(2080, 63),
])

# Exact structural checks at the already used points, without new interpolation.
for point in POINTS + (point56,) + connection_points:
    f, gradient, _ = data(point)
    for left, right in ((5, 5), (5, 6), (5, 8)):
        B = connection(point, left, right)
        assert (s.Matrix(point).T * B)[0] == (left - 1) * metric(point, left, right)
    assert connection(point, 2, 5) / 48 == gradient[5]
    assert metric(point, 2, 5) / 48 == 5 * f[5]

print("All exact interpolation and orientation checks passed.")
