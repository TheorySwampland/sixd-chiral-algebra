# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Explicit E6 BD projection data from mixed correlators."""

import importlib.util
from pathlib import Path

import sympy as sp


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


ac = module("e6_bd_ac", "e6-ac-row.py")
ad = module("e6_bd_ad", "e6-ad-row.py")
z, t = ac.z, ac.t
R = sp.Rational
Q = R(2718990036611072, 459090621707098875)
TD = R(1865890223338449947, 6114408774202696500)
K_RATIO = R(-10511936419336, 11642524821165)


def dcba():
    lam, p10, p12 = sp.symbols("lam p10 p12")
    p6 = ac.e2 * ac.jb / (ac.g2 * Q)
    p8 = K_RATIO * ac.ga / ac.g2
    function = ac.primary_parts({5: 1, 9: lam}, 11, (8, 9), (6, 5), z)
    function += ac.primary_parts({6: p6, 8: p8, 10: p10, 12: p12},
                                 14, (5, 9), (6, 8), 1 - z)
    expansion = sp.expand(sp.series(function.subs(z, 1 / t), t, 0, 8).removeO())
    expected5 = ac.e2 * ac.j2 / (ac.g2 * Q)
    equations = [expansion.coeff(t, 1)]
    for h in range(5, 11):
        expected = expected5 * ac.block(5, h - 5, (8, 5), (6, 9))
        if h >= 9:
            expected += TD * ac.block(9, h - 9, (8, 5), (6, 9))
        equations.append(expansion.coeff(t, h - 3) - expected)
    solutions = sp.solve(equations, (lam, p10, p12), dict=True)
    print("DCBA normalized solution:", solutions, flush=True)
    assert len(solutions) == 1
    z10 = R(3705631407797937024, 122687435784958191875)
    s10ratio = R(913621655232, 288016555855)
    known_p10 = sp.factor(ad.E2 * z10 * s10ratio / (ad.S2 * Q))
    bc_coeff = sp.Matrix([
        R(186804739024372727488000974400211, 94217858121069807749914562970816600),
        R(1027833828308718523696533296, 470770570157230168635403504407),
    ])
    ad_coeff = sp.Matrix([
        R(1579055823049242467434361490991435, 17462278138638096495187785064636416),
        R(91171886999051462009083813823886748875, 35485059969546058419377149554339409024),
    ])
    known_p12 = sp.factor(ad.E2 / Q * (bc_coeff.T * ad.G12 * ad_coeff)[0]
                         + 9 * ad.J2 * ad.BC_E2 / (8 * ad.G2 * Q))
    assert solutions[0][p10] == known_p10
    assert solutions[0][p12] == known_p12
    print("DCBA crossed BC/AD projections agree with the completed rows.", flush=True)
    function = sp.factor(function.subs(solutions[0]))
    return function, solutions[0]


def project(function, prefactor, left, right, primary_weights=(5, 9, 11, 12, 13, 14)):
    expansion = sp.expand(sp.series(z**prefactor * function, z, 0, 15).removeO())
    result = {}
    for h in primary_weights:
        value = expansion.coeff(z, h)
        for previous, coupling in result.items():
            value -= coupling * ac.block(previous, h - previous, left, right)
        result[h] = sp.factor(value)
    return result


def composite_data(dcba_function):
    kvalue = R(-35361601792, 31479019635375)
    r11 = R(11730827607642537856, 444820484303213191875)
    r12 = R(-1635642443898848, 105338201362265625)
    n11 = R(1763222554522958144, 1643269762984305625)
    n12 = R(500394254428992, 89802388203125)
    ab_function = ac.primary_parts({5: ac.g2, 9: ac.e2}, 11, (6, 5), (6, 5), z)
    ab_function += ac.primary_parts({0: 1, 6: ac.ga, 8: ac.jb, 10: ac.sv},
                                    12, (5, 5), (6, 6), 1 - z)
    cross_function = ac.primary_parts({6: ac.jb, 8: kvalue}, 10, (8, 6), (5, 5), z)
    cross_function += ac.primary_parts({5: ac.j2, 9: Q, 11: r11, 12: r12},
                                       13, (5, 6), (5, 8), 1 - z)
    q2 = sp.factor(ac.g2 * Q**2 / (ac.e2 * ac.j2))
    aacc_function = ac.primary_parts(
        {5: ac.j2, 9: q2, 11: ac.g2 * r11**2 / (ac.j2 * n11),
         12: ac.g2 * r12**2 / (ac.j2 * n12)}, 13, (8, 5), (8, 5), z)
    aacc_function += ac.primary_parts(
        {0: 1, 6: kvalue * ac.g2 / ac.j2,
         8: R(7065090771663344, 2918558788423419375),
         10: R(348982133863783926528, 13666273392136508365625),
         12: R(75872440457288482205991312929974423936, 803666834398626375685997454466688078125),
         14: R(205708294969402122383230182482459918201952, 1930266310178353169974254800326536097811875)},
        16, (5, 5), (8, 8), 1 - z)
    dabb_function, _, _ = ad.dabb(R(15376, 24633), R(913621655232, 288016555855))
    gram11 = project(ab_function, 11, (6, 5), (6, 5))
    gram12 = project(cross_function.subs(z, 1 - z), 13, (5, 6), (5, 8))
    gram22 = project(ac.j2 / ac.g2 * aacc_function, 13, (8, 5), (8, 5))
    projection1 = project(dabb_function.subs(z, 1 - z), 11, (6, 9), (6, 5))
    projection2 = project(z**(-12) * dcba_function.subs(z, 1 / z),
                          15, (8, 5), (6, 9))
    for h, ratio in ((11, R(4238, 172431)), (12, R(-961, 344862))):
        assert sp.factor(projection2[h] - ac.e2 / Q * ratio * projection1[h]) == 0
        sign = sp.Integer(-1)**(11 - h)
        print(f"BD P_AB{h} coefficient /(g e):", sp.factor(sign * projection1[h] / gram11[h]), flush=True)
    for h in (13, 14):
        sign = sp.Integer(-1)**(11 - h)
        # The ordered block matrix differs from the invariant Gram matrix by sign.
        matrix = sp.Matrix([[gram11[h], gram12[h]], [gram12[h], gram22[h]]])
        vector = sp.Matrix([projection1[h], Q / ac.e2 * projection2[h]])
        determinant = sp.factor(matrix.det())
        assert determinant != 0
        coefficients = [sp.factor(value) for value in sign * matrix.inv() * vector]
        print(f"primary{h} ordered Gram:", [sp.factor(value) for value in matrix], flush=True)
        print(f"primary{h} Gram determinant:", determinant, flush=True)
        print(f"BD primary{h} coefficients /(g e) in [P_AB,(j/g)P_AC]:", coefficients, flush=True)
        print(f"BD primary{h} projected overlaps:", projection1[h], projection2[h], flush=True)


if __name__ == "__main__":
    function, solution = dcba()
    composite_data(function)
