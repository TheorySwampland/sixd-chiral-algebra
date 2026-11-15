# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Compute the prescribed highest-R first truncation of the A-series."""

import argparse

import sympy as sp


def metric_check():
    n, a, lam = sp.symbols("N a lambda", nonzero=True)
    p2, p3, p4, p6 = sp.symbols("p2 p3 p4 p6")
    f2 = p2 / 2
    f3 = a * p3
    f4 = 9 * a**2 * (p4 - p2**2 / n)
    f6 = a**4 * (
        1620 * p6
        - 3564 * p2 * p4 / n
        - 1296 * p3**2 / n
        + 1944 * p2**3 / n**2
    )
    g44 = 1296 * a**4 * (
        p6 - 2 * p2 * p4 / n - p3**2 / n + p2**3 / n**2
    )
    residual = sp.factor(
        g44
        - sp.Rational(4, 5) * f6
        - sp.Rational(64, 5) * lam * f2 * f4
        + sp.Rational(288, 5) * lam * f3**2
    )
    return residual, sp.factor(residual.subs(lam, 9 * a**2 / (2 * n)))


def newton_symbol(n):
    p = {j: sp.Symbol(f"p{j}") for j in range(2, n + 2)}
    a, lam = sp.symbols("a lambda", nonzero=True)

    def metric(i, j):
        left = p.get(i + j - 2, 0)
        x = p.get(i - 1, 0)
        y = p.get(j - 1, 0)
        return i * j * (left - x * y / n)

    def dot(f, g):
        return sp.expand(
            sum(
                sp.diff(f, p[i]) * sp.diff(g, p[j]) * metric(i, j)
                for i in p
                for j in p
                if i + j - 2 <= n + 1
            )
        )

    f = {2: p[2] / 2, 3: a * p[3]}
    for j in range(4, n + 2):
        f[j] = dot(f[3], f[j - 1])

    e = {0: sp.Integer(1), 1: sp.Integer(0)}
    for k in range(2, n + 1):
        e[k] = sp.expand(
            sum(
                (-1) ** (j - 1) * e[k - j] * p.get(j, 0)
                for j in range(1, k + 1)
            )
            / k
        )
    newton = sp.expand(
        sum((-1) ** (j + 1) * e[j] * p[n + 1 - j] for j in range(2, n))
    )
    top = sp.expand(f[n + 1].subs(p[n + 1], newton))

    w = {j: sp.Symbol(f"w{j}") for j in range(2, n + 1)}
    inverse = {}
    for j in range(2, n + 1):
        equation = sp.expand(f[j].subs(inverse) - w[j])
        inverse[p[j]] = sp.solve(equation, p[j])[0]

    result = sp.expand(top.subs(inverse))
    return sp.factor(result.subs(a**2, sp.Rational(2 * n, 9) * lam))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("N", nargs="?", default=8, type=int)
    args = parser.parse_args()
    if args.N < 3:
        parser.error("N must be at least 3")
    residual, check = metric_check()
    print("Seed residual:", residual)
    print("After lambda = 9 a^2/(2N):", check)
    print(f"Highest-R symbol of W^{args.N + 1}:", newton_symbol(args.N))


if __name__ == "__main__":
    main()
