# /// script
# dependencies = ["sympy"]
# ///
"""Exact scalar checks for the E7 highest-generator elimination."""

import sympy as s

lam, mu, v = s.symbols("lam mu v")
primitive_residual = (
    lam * mu + lam**2 / 2
    - v * (lam * mu + s.Rational(5, 12) * mu**2)
    - v * (s.Rational(7, 12) * lam - s.Rational(5, 12) * mu) * (lam + mu)
)
ratio = s.Rational(6, 7)
assert s.expand(primitive_residual.subs(v, ratio)) == 0

alpha = s.Rational(7, 18)
beta = s.Rational(7, 12)
af_boundary = {
    0: -1 - (beta - 1) * (alpha - 1),
    1: 1 - (2 * beta - 1),
}
assert af_boundary == {0: -s.Rational(271, 216), 1: s.Rational(5, 6)}

bf_boundary = {}
for n, coefficient in ((0, -s.Rational(11, 9)), (1, s.Rational(7, 9))):
    epsilon = (-1) ** (n + 1)
    bf_boundary[n] = 1 - epsilon * ratio * (s.Rational(5 * n - 7, 12)) * coefficient
assert bf_boundary == {0: s.Rational(29, 18), 1: s.Rational(10, 9)}

n = s.symbols("n", integer=True)
product = ratio * (5 * n - 7) / 12 * (7 * n - 11) / 18
assert s.factor(product - (5 * n - 7) * (7 * n - 11) / 252) == 0
odd_equation = s.expand((5 * n - 7) * (7 * n - 11) - 252)
assert odd_equation == 35 * n**2 - 104 * n - 175
assert s.discriminant(odd_equation, n) == 324 * 109
assert s.integer_nthroot(324 * 109, 2)[1] is False

print("Primitive B-D-F ratio:", ratio)
print("AF boundary factors after division by v:", af_boundary)
print("BF boundary determinants:", bf_boundary)
print("BF odd-mode resonance discriminant: 324 * 109 (not square)")
print("All symbolic elimination checks passed.")
