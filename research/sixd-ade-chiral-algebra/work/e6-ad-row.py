# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""E6 weight-five/weight-nine OPE from exact meromorphic correlators."""

import importlib.util
from pathlib import Path

import sympy as sp

source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("e6_ad_blocks", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
z, t = sp.symbols("z t")
R = sp.Rational
G2 = R(17009541216, 2315510736565)
J2 = R(254073024, 34025503031)
E2 = R(3713500960512, 391381604183375)
S2 = R(5982017784242835456, 2860695433648090675)
GA = R(921079542544, 752540989383625)
JB = R(18586845953396, 2819863563694125)
SV = R(3886864161353091072, 132818002276518495625)
Q = R(2718990036611072, 459090621707098875)
BC_E2 = R(10546226944984861542402141723264, 1058179279631187519856520468984375)
G12 = sp.Matrix([
    [R(126763851850866770676481874576277504, 4806506347770655483150565141803525),
     R(179471602590146155721017080002110848, 7810572815127315160119668355430728125)],
    [R(179471602590146155721017080002110848, 7810572815127315160119668355430728125),
     R(5104908499006464337075055067709311835473693948044, 2366491193248806858723965265041839584418306640625)]
])


def block(h, level, left, right):
    return blocks.block(h, level, left, right, 3750)


def three_a():
    r = sp.Symbol("r")
    function = 0
    for primary, coupling in ((6, 1), (8, r)):
        for level in range(10 - primary):
            function += coupling * block(primary, level, (5, 9), (5, 5)) * (
                z**(primary + level - 10) + (1 - z)**(primary + level - 10)
            )
    residual = sp.together(function - z**(-6) * function.subs(z, 1 / z))
    assert sp.cancel(residual) == 0
    ratio = sp.factor(Q / E2)
    function = sp.factor(function.subs(r, ratio))
    assert sp.cancel(function - z**(-6) * function.subs(z, 1 / z)) == 0
    return function, ratio


def coefficient(function, degree):
    return sp.expand(sp.series(function, z, 0, degree + 1).removeO()).coeff(z, degree)


def primary_projection(function, target, left, right, lower, prefactor):
    value = coefficient(z**prefactor * function, target)
    for primary, coupling in lower:
        if target >= primary:
            value -= coupling * block(primary, target - primary, left, right)
    return sp.factor(value)


def dabb(ratio, s10_ratio):
    ddb_ratio = sp.Symbol("ddb_ratio")
    lower_zero = ((6, GA / G2), (8, JB / J2 * ratio), (10, SV / S2 * s10_ratio))
    function = 0
    for primary, coupling in lower_zero:
        for level in range(12 - primary):
            function += coupling * block(primary, level, (5, 9), (6, 6)) * z**(primary + level - 12)
    for primary, coupling in ((5, 1), (9, ddb_ratio)):
        for level in range(11 - primary):
            function += coupling * block(primary, level, (6, 9), (6, 5)) * (1 - z)**(primary + level - 11)
    slow = sp.expand(sp.series(function.subs(z, 1 / t), t, 0, 2).removeO()).coeff(t, 1)
    solution = sp.solve(slow, ddb_ratio, dict=True)
    print("DABB C_BDD/g:", solution, flush=True)
    assert len(solution) == 1
    function = sp.factor(function.subs(solution[0]))
    residual = sp.cancel(function - (1 - z)**(-8) * function.subs(z, z / (z - 1)))
    print("DABB B-exchange residual:", residual, flush=True)
    assert residual == 0
    bb_ratio = primary_projection(function, 12, (5, 9), (6, 6), lower_zero, 12)
    return function, solution[0][ddb_ratio], bb_ratio


def main():
    function, ratio = three_a()
    print("DAAA ratio j*q/(g*e):", ratio, flush=True)
    s10_ratio = primary_projection(function, 10, (5, 9), (5, 5), ((6, 1), (8, ratio)), 10)
    aa12_ratio = primary_projection(function, 12, (5, 9), (5, 5),
                                    ((6, 1), (8, ratio), (10, s10_ratio)), 10)
    print("AD S10 projection s*p/(g*e):", s10_ratio, flush=True)
    print("AD AA12 projection/(g*e):", aa12_ratio, flush=True)
    _, ddb_ratio, bb12_ratio = dabb(ratio, s10_ratio)
    print("AD BB12 projection/(g*e):", bb12_ratio, flush=True)
    print("AD->S10 square:", sp.factor(s10_ratio**2 * G2 * E2 / S2), flush=True)
    print("BDD square:", sp.factor(ddb_ratio**2 * G2), flush=True)
    composite = G12.inv() * sp.Matrix([aa12_ratio, bb12_ratio])
    print("AD primary12 composite coefficients/(g*e):", [sp.factor(v) for v in composite], flush=True)
    print("AD->E12 square:", sp.factor(81 * J2 * BC_E2 / (64 * E2)), flush=True)


if __name__ == "__main__":
    main()
