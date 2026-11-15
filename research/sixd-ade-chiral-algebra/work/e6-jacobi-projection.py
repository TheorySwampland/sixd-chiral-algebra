# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Primary projections of the E6 AAB mode Jacobi identity.

Only the already fixed AA, AB, BB primary channels and Virasoro Ward
coefficients enter. Primary normalization is rational: AA -> B,C and
AB -> D have coefficient one. S is the primary projection of :AA:.
"""

from pathlib import Path
import importlib.util

import sympy as s


spec = importlib.util.spec_from_file_location(
    "mixed", Path(__file__).with_name("rank-four-mixed.py")
)
mixed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mixed)

C = 3750
x = s.Rational(17009541216, 2315510736565)
y = s.Rational(254073024, 34025503031)
e2 = s.Rational(3713500960512, 391381604183375)
ga = s.Rational(921079542544, 752540989383625)
jb = s.Rational(18586845953396, 2819863563694125)
sv = s.Rational(3886864161353091072, 132818002276518495625)
s2 = s.Rational(5982017784242835456, 2860695433648090675)


def block(h, level, left, right):
    if level < 0 or (h == 0 and level == 1):
        return s.Integer(0)
    return mixed.block(h, level, left, right, C)


def aab_projection(target, m, n, left_products, right_products):
    """Return <target| [A_m,A_n]B - sum binom(m,j)(A_j A)_(m+n-j) B>.

    left_products[h] = C_AB^h C_Ah^target.
    right_products[h] = C_AA^h C_Bh^target.
    The return value has been divided by the norm of the target primary.
    """
    assert m + n == 14 - target

    def left(mode):
        return sum(
            coefficient * block(h, 10 - mode - h, (5, target), (5, 6))
            for h, coefficient in left_products.items()
        )

    right = s.Integer(0)
    for j in range(m + 1):
        right += s.binomial(m, j) * (-1) ** (m + n - j + 1) * sum(
            coefficient * block(h, 9 - j - h, (6, target), (5, 5))
            for h, coefficient in right_products.items()
        )
    return s.factor(left(n) - left(m) - right)


def main():
    r, t = s.symbols("r t")
    # Output C_8: r=C_AD^C, t=C_BC^C.
    equations_c = [
        aab_projection(8, m, 6-m, {5: x, 9: r}, {6: x*jb/y, 8: t})
        for m in (4, 5, 6)
    ]
    solution_c = s.solve(equations_c, (r, t), dict=True)
    assert solution_c == [{
        r: s.Rational(600091957248, 102995158995625),
        t: -s.Rational(256712552556416, 232297521196576875),
    }]
    print("C8 projection equations:")
    for equation in equations_c:
        print(equation)
    print("C8 projection solution:", solution_c)

    u, v = s.symbols("u v")
    # Output S_10=primary(:AA:): C_AA^S=1.
    equations_s = [
        aab_projection(10, m, 4-m, {5: x, 9: u}, {6: x*sv/s2, 8: v})
        for m in (3, 4)
    ]
    solution_s = s.solve(equations_s, (u, v), dict=True)
    assert solution_s == [{
        u: s.Rational(3183162752, 30106277244875),
        v: s.Rational(2847443, 26836333875),
    }]
    print("S10 projection equations:")
    for equation in equations_s:
        print(equation)
    print("S10 projection solution:", solution_s)

    # Orthogonal primitive E_12: AA and BB three-point coefficients vanish.
    e, f = s.symbols("e f")
    equations_e = [aab_projection(12, 2, 0, {9: e}, {8: f})]
    print("E12 projection equation:", equations_e[0])
    assert s.factor(equations_e[0] - (s.Rational(8,9)*e-f)) == 0

    # A projection already fixed by the seed provides a convention check.
    equations_b = [
        aab_projection(6, m, 8-m, {5: x, 9: e2}, {0: 1, 6: ga, 8: jb})
        for m in (5, 6, 7, 8)
    ]
    print("B6 seed residuals:", equations_b)
    assert equations_b == [0, 0, 0, 0]

    m = s.symbols("m", integer=True, positive=True)
    be_even = s.factor(1-(s.Rational(4,9)*m-1)*(m/3-1))
    be_odd = s.factor(-1-(s.Rational(4,9)*m-1)*(m/3-1))
    ae_even = s.factor(1-(5*m-9)*(m-3)/24)
    ae_odd = s.factor(-1-(5*m-9)*(m-3)/24)
    print("BE determinant, even/odd m:", be_even, be_odd)
    print("AE determinant for m>=3, even/odd m:", ae_even, ae_odd)
    assert be_even == -m*(4*m-21)/27
    assert s.discriminant(s.together(be_odd*27),m) == -423
    assert s.discriminant(s.together(ae_even*24),m) == 516
    assert s.discriminant(s.together(ae_odd*24),m) == -444
    print("Projected Jacobi and nonresonance identities passed exactly.")


if __name__ == "__main__":
    main()
