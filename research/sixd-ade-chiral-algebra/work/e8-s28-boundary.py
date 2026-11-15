# /// script
# dependencies = ["sympy"]
# ///
"""Exact primary count and early-mode coefficients for the E8 boundary proof."""

import sympy as s

cutoff = 26
weights = (8, 12, 14, 18, 20, 24, 30)
coeff = [1] + [0] * cutoff
for degree in weights:
    for weight in range(degree, cutoff + 1):
        for total in range(weight, cutoff + 1):
            coeff[total] += coeff[total - weight]
assert coeff[26] - coeff[25] == 7
pair_sectors = [(a, b, cutoff - a - b)
                for i, a in enumerate(weights) for b in weights[i:]
                if a + b <= cutoff and (a != b or (cutoff - a - b) % 2 == 0)]
assert pair_sectors == [(8, 8, 10), (8, 12, 6), (8, 14, 4),
                       (8, 18, 0), (12, 12, 2), (12, 14, 0)]
assert 3 * 8 + 2 == 26 and 4 * 8 > 26
q = s.symbols("q")
collar = 1 - (7*q-13)*(7*q-11)/360
assert s.expand(collar + s.Rational(7, 360)*(q+1)*(7*q-31)) == 0
bd_even = -s.Rational(7, 18)*(q+1)
bd_odd = 2-s.Rational(7, 18)*(q+1)
assert s.solve(bd_even, q) == [-1]
assert s.solve(bd_odd, q) == [s.Rational(29, 7)]
assert 2*8-1-2 == 13
assert 12+18-20-1 == 9
assert 14+18-20-1 == 11
bf_odd = 1-(7*q-11)*(7*q-17)/432
assert s.factor(bf_odd + s.Rational(49, 432)*(q-5)*(q+1)) == 0
assert 2*12-1-2 == 21
print("Weight-26 primary multiplicity: 7 (six pair sectors, one triple sector)")
print("Early BE/CD determinant:", s.factor(collar))
print("Invariant adjoint mode: 13; required BD/CD modes: 9, 11")
print("All finite count and scalar identities passed exactly.")
