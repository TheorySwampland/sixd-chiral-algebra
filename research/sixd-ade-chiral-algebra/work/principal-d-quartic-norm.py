# /// script
# dependencies = ["sympy"]
# ///
"""Exact regularity and norm checks for the actual Miura primary W4."""

import sympy as s

n, a2, psi = s.symbols("n a2 psi")
c = n * (1 - 2 * (n - 1) * (2 * n - 1) * a2)
r = 1 - 2 * (n - 2) * (2 * n - 3) * a2
aa = -(5 * n + 1) * r / (5 * c + 22)
bb = r * (c + 3 * n + 5) / (2 * (5 * c + 22))


def eq(x, y):
    assert s.cancel(x - y) == 0


eq(-r + 3 * aa + 10 * bb, 0)
eq((n - 1) * r + (c + 8) * aa + 12 * bb, 0)
eq(-c * r + 3 * c * aa + 10 * c * bb, 0)

norm = -n * (2 * n - 1) / (
    2 * (20 * a2 * n**3 - 30 * a2 * n**2 + 10 * a2 * n - 5 * n - 22)
)
for factor in (
    a2 * n**2 + a2 * n - 1,
    12 * a2 + 4 * a2 * n**2 - 14 * a2 * n - 1,
    2 * a2 + 4 * a2 * n**2 - 6 * a2 * n - 1,
    -2 * a2 + 4 * a2 * n**2 - 2 * a2 * n - 9,
):
    norm *= factor

cn = n * (4 * n - 3) ** 2
expected = (
    n * (2 * n - 1) * (2 * n + 1) ** 2 * (4 * n - 7) ** 2
    * (4 * n - 3) ** 2 * (4 * n - 1) ** 2 / (2 * (5 * cn + 22))
)
eq(((1 - psi) ** 2 / psi).subs(psi, -1), -4)
eq(c.subs(a2, -4), cn)
eq(r.subs(a2, -4), (4 * n - 7) ** 2)
eq(norm.subs(a2, -4), expected)
print("Miura parameter, primary projection and all-rank quartic norm verified.")
print("D4 raw norm =", expected.subs(n, 4))
