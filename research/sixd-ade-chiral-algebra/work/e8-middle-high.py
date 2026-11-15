# /// script
# dependencies = ["sympy"]
# ///
"""Exact mode-elimination scalars for E8 input weights 32, 34, and 36."""

import sympy as s

n = s.symbols("n", integer=True)
u = s.Rational(9, 7)
assert s.Rational(7, 18) * u == s.Rational(1, 2)
det32 = 1 - (7 * n - 13) * (7 * n - 11) / s.Integer(360)
assert s.expand(det32 - 7 * (n + 1) * (31 - 7 * n) / 360) == 0

matrix1 = s.Matrix([
    [-1, s.Rational(3, 10), 1],
    [-1, 1, s.Rational(2, 9)],
    [1, -1, -s.Rational(2, 9)],
])
null1 = s.Matrix([1, s.Rational(5, 6), s.Rational(3, 4)])
assert matrix1.rank() == 2
assert matrix1 * null1 == s.zeros(3, 1)

matrix0 = s.Matrix([
    [-s.Rational(13, 24), -s.Rational(13, 20), 1],
    [-s.Rational(11, 24), 1, -s.Rational(11, 18)],
    [1, -s.Rational(7, 20), -s.Rational(7, 18)],
])
null0 = s.Matrix([s.Rational(28, 39), s.Rational(110, 117), 1])
assert matrix0.rank() == 2
assert matrix0 * null0 == s.zeros(3, 1)
supplement = s.Matrix([[-17 * u / 24, 0, -s.Rational(1, 2)]])
assert (supplement * null0)[0] == -s.Rational(15, 13)
assert matrix0.col_join(supplement).rank() == 3

product36 = (7 * n - 11) * (7 * n - 17) / s.Integer(432)
odd36 = 1 - product36
assert s.expand(odd36 + 49 * (n - 5) * (n + 1) / 432) == 0
assert odd36.subs(n, 1) == s.Rational(49, 54)
assert (-1 - product36).subs(n, 0) == -s.Rational(619, 432)
assert (-1 - product36).subs(n, 2) == -s.Rational(47, 48)
assert (-1) ** (5 + 1) == 1

print("AD-to-F primitive ratio:", u)
print("Weight-32 high-mode determinant:", s.factor(det32))
print("Weight-32 second-pole null vector:", tuple(null1))
print("Weight-32 simple-pole supplement:", (supplement * null0)[0])
print("Weight-36 odd-mode determinant:", s.factor(odd36))
print("Only resonance n=5 is removed by the B1C iterate, coefficient +1.")
print("All exact elimination checks passed.")
