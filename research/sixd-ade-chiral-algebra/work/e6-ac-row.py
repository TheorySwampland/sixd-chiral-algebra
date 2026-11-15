# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""E6 AC row from exact mixed correlators, extending the fixed seed data."""

import importlib.util
from pathlib import Path

import sympy as sp


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("virasoro_block_e6_ac", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
z, t = sp.symbols("z t")
R = sp.Rational
central_charge = 3750
g2 = R(17009541216, 2315510736565)
j2 = R(254073024, 34025503031)
e2 = R(3713500960512, 391381604183375)
ga = R(921079542544, 752540989383625)
jb = R(18586845953396, 2819863563694125)
sv = R(3886864161353091072, 132818002276518495625)


def block(h, level, left, right):
    if h == 0 and level == 1:
        return sp.Integer(0)
    return blocks.block(h, level, left, right, central_charge)


def primary_parts(couplings, exponent, left, right, coordinate):
    return sum(coupling * block(h, level, left, right) * coordinate**(h + level - exponent)
               for h, coupling in couplings.items()
               for level in range(exponent - h))


def bcaa():
    kscaled, qscaled, r11, r12 = sp.symbols("K Q R11 R12")
    function = primary_parts({6: jb, 8: kscaled}, 10, (8, 6), (5, 5), z)
    function += primary_parts({5: j2, 9: qscaled, 11: r11, 12: r12},
                              13, (5, 6), (5, 8), 1 - z)
    expansion = sp.expand(sp.series(function.subs(z, 1 / t), t, 0, 4).removeO())
    solution = sp.solve([expansion.coeff(t, n) for n in range(1, 4)],
                        (qscaled, r11, r12), dict=True)
    print("BCAA decay solution:", solution, flush=True)
    assert len(solution) == 1
    function = sp.factor(function.subs(solution[0]))
    residual = sp.factor(function - (1 - z)**(-12) * function.subs(z, z / (z - 1)))
    print("BCAA identical-A crossing residual:", residual, flush=True)
    kvalue = sp.solve(sp.together(residual).as_numer_denom()[0], kscaled)[0]
    print("K fixed:", kvalue, flush=True)
    print("k/a:", sp.factor(kvalue * g2 / (j2 * ga)), flush=True)
    fixed = {key: sp.factor(value.subs(kscaled, kvalue)) for key, value in solution[0].items()}
    print("BCAA fixed products:", fixed, flush=True)
    function = sp.factor(function.subs(kscaled, kvalue))
    assert sp.cancel(function - (1 - z)**(-12) * function.subs(z, z / (z - 1))) == 0
    return function, fixed, kvalue


def ab_norm():
    function = primary_parts({5: g2, 9: e2}, 11, (6, 5), (6, 5), z)
    function += primary_parts({0: 1, 6: ga, 8: jb, 10: sv},
                              12, (5, 5), (6, 6), 1 - z)
    series = sp.expand(sp.series(z**11 * function, z, 0, 13).removeO())
    primary11 = series.coeff(z, 11) - g2 * block(5, 6, (6, 5), (6, 5))
    primary11 -= e2 * block(9, 2, (6, 5), (6, 5))
    primary11 = sp.factor(primary11)
    primary12 = series.coeff(z, 12) - g2 * block(5, 7, (6, 5), (6, 5))
    primary12 -= e2 * block(9, 3, (6, 5), (6, 5))
    primary12 -= primary11 * block(11, 1, (6, 5), (6, 5))
    primary12 = sp.factor(primary12)
    print("AB primary block coefficients:", primary11, primary12, flush=True)
    return primary11, primary12


def bc_aa_projection(function, kvalue):
    series = sp.expand(sp.series(z**10 * function, z, 0, 13).removeO())
    p10 = series.coeff(z, 10) - jb * block(6, 4, (8, 6), (5, 5))
    p10 -= kvalue * block(8, 2, (8, 6), (5, 5))
    p10 = sp.factor(p10)
    p12 = series.coeff(z, 12) - jb * block(6, 6, (8, 6), (5, 5))
    p12 -= kvalue * block(8, 4, (8, 6), (5, 5))
    p12 -= p10 * block(10, 2, (8, 6), (5, 5))
    p12 = sp.factor(p12)
    print("Scaled BC/AA primary projections:", p10, p12, flush=True)
    return p10, p12


def aacc(fixed, norms, kvalue):
    q2 = sp.factor(g2 * fixed[sp.Symbol("Q")]**2 / (e2 * j2))
    r11sq = sp.factor(g2 * fixed[sp.Symbol("R11")]**2 / (j2 * norms[0]))
    r12sq = sp.factor(g2 * fixed[sp.Symbol("R12")]**2 / (j2 * norms[1]))
    u8, u10, u12, u14 = sp.symbols("u8 u10 u12 u14")
    gk = sp.factor(kvalue * g2 / j2)
    function = primary_parts({5: j2, 9: q2, 11: r11sq, 12: r12sq},
                              13, (8, 5), (8, 5), z)
    function += primary_parts({0: 1, 6: gk, 8: u8, 10: u10, 12: u12, 14: u14},
                              16, (5, 5), (8, 8), 1 - z)
    expansion = sp.expand(sp.series(function.subs(z, 1 / t), t, 0, 8).removeO())
    solution = sp.solve([expansion.coeff(t, n) for n in range(1, 8)],
                        (u8, u10, u12, u14), dict=True)
    print("AACC solution:", solution, flush=True)
    assert len(solution) == 1
    function = sp.factor(function.subs(solution[0]))
    residual = sp.cancel(function - z**(-16) * function.subs(z, 1 / z))
    print("AACC inversion residual:", residual, flush=True)
    assert residual == 0
    return function, solution[0]


if __name__ == "__main__":
    function, fixed, kvalue = bcaa()
    n11, n12 = ab_norm()
    print("AC->D square:", sp.factor(g2 * fixed[sp.Symbol("Q")]**2 / (e2 * j2)), flush=True)
    print("AC composite coefficient ratios after stripping g/j:",
          sp.factor(fixed[sp.Symbol("R11")] / n11),
          sp.factor(fixed[sp.Symbol("R12")] / n12), flush=True)
    bc_aa_projection(function, kvalue)
    aacc(fixed, (n11, n12), kvalue)
