# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""D4 triality correlators from the physical channel spectrum at c=676.

Run with uv run research/sixd-ade-chiral-algebra/work/d4-triality.py.
No principal W-algebra OPE is an input to the reconstructions.
"""

import importlib.util
from pathlib import Path

import sympy as sp


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("virasoro_block", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
C = 676
z, t = sp.symbols("z t")


def block(h, level, left=(4, 4), right=(4, 4)):
    return blocks.block(h, level, left, right, C)


def coefficient(function, degree):
    return sp.expand(sp.series(function, z, 0, degree + 1).removeO()).coeff(z, degree)


def infinity_solution(function, variables, decay):
    expansion = sp.expand(sp.series(function.subs(z, 1 / t), t, 0, decay).removeO())
    solutions = sp.solve(
        [expansion.coeff(t, n) for n in range(1, decay)], variables, dict=True
    )
    assert len(solutions) == 1
    return solutions[0]


def primary_multiplicity(cutoff=11):
    def multiply(a, b):
        return [sum(a[j] * b[n - j] for j in range(n + 1)) for n in range(cutoff + 1)]

    def inverse_factor(a, weight):
        for n in range(weight, cutoff + 1):
            a[n] += a[n - weight]

    def direct_factor(weight):
        return [1] + [0] * (weight - 1) + [-1] + [0] * (cutoff - weight)

    characters = []
    for conjugacy_class in ("identity", "transposition", "cycle"):
        values = [1] + [0] * cutoff
        for degree in (2, 6):
            for weight in range(degree, cutoff + 1):
                inverse_factor(values, weight)
        for weight in range(4, cutoff + 1):
            if conjugacy_class == "identity":
                inverse_factor(values, weight)
                inverse_factor(values, weight)
            elif conjugacy_class == "transposition":
                inverse_factor(values, 2 * weight)
            else:
                inverse_factor(values, 3 * weight)
                values = multiply(values, direct_factor(weight))
        for weight in range(1, cutoff + 1):
            values = multiply(values, direct_factor(weight))
        characters.append(values)
    identity, transposition, cycle = characters
    result = {}
    for weight in range(2, cutoff + 1):
        result[weight] = (
            (identity[weight] + 3 * transposition[weight] + 2 * cycle[weight]) // 6,
            (identity[weight] - 3 * transposition[weight] + 2 * cycle[weight]) // 6,
            (identity[weight] - cycle[weight]) // 3,
        )
    return result


def main():
    print("Virasoro primary multiplicities (singlet, sign, doublet):", primary_multiplicity())
    x, y = sp.symbols("x y")
    crossed = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 8):
        crossed[weight] = block(0, weight)
        if weight >= 4:
            crossed[weight] -= x * block(4, weight - 4)
        if weight >= 6:
            crossed[weight] += y * block(6, weight - 6)
    mixed = sum(x * block(4, weight - 4) * z ** (weight - 8) for weight in range(4, 8))
    mixed += sum(value * (1 - z) ** (weight - 8) for weight, value in crossed.items())
    first = infinity_solution(mixed, (x, y), 4)
    print("quartic solution (t²,g²):", first)
    mixed = sp.factor(mixed.subs(first))
    assert sp.cancel(mixed - z ** (-8) * mixed.subs(z, 1 / z)) == 0
    t2, g2 = first[x], first[y]

    self_poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 8):
        self_poles[weight] = block(0, weight)
        if weight >= 4:
            self_poles[weight] += t2 * block(4, weight - 4)
        if weight >= 6:
            self_poles[weight] += g2 * block(6, weight - 6)
    identical = 1 + sum(
        value * (z ** (weight - 8) + (1 - z) ** (weight - 8))
        for weight, value in self_poles.items()
    )
    assert sp.cancel(identical - z ** (-8) * identical.subs(z, 1 / z)) == 0
    singlet = z**8 * (identical + mixed.subs(z, 1 - z)) / 2
    s8 = sp.factor(coefficient(singlet, 8) - block(0, 8) - g2 * block(6, 2))
    s10 = sp.factor(coefficient(singlet, 10) - block(0, 10) - g2 * block(6, 4) - s8 * block(8, 2))
    d8 = sp.factor(coefficient(z**8 * mixed, 8) - t2 * block(4, 4))
    print("AA→S8, AB→D8, AA→Z10 squared:", s8, d8, s10)
    assert s8 != 0 and d8 != 0 and s10 != 0

    eta2, u6, u8, u10 = sp.symbols("eta2 u6 u8 u10")
    mix_block = lambda h, level: block(h, level, (6, 4), (6, 4))
    cross_block = lambda h, level: block(h, level, (4, 4), (6, 6))
    sextic = sum(g2 * mix_block(4, weight - 4) * z ** (weight - 10) for weight in range(4, 10))
    sextic += sum(eta2 * mix_block(8, weight - 8) * z ** (weight - 10) for weight in range(8, 10))
    cross_poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 12):
        cross_poles[weight] = cross_block(0, weight)
        for primary, coupling in ((6, u6), (8, u8), (10, u10)):
            if weight >= primary:
                cross_poles[weight] += coupling * cross_block(primary, weight - primary)
    sextic += sum(value * (1 - z) ** (weight - 12) for weight, value in cross_poles.items())
    second = infinity_solution(sextic, (eta2, u6, u8, u10), 6)
    print("quartic-sextic solution:", second)
    sextic = sp.factor(sextic.subs(second))
    assert sp.cancel(sextic - z ** (-12) * sextic.subs(z, 1 / z)) == 0
    print("sextic self-coupling squared:", sp.factor(second[u6] ** 2 / g2))

    three_quartic = sum(
        block(4, level, (4, 6), (4, 4)) * (z ** (level - 4) + (1 - z) ** (level - 4))
        for level in range(4)
    )
    relative = sp.factor(coefficient(z**8 * three_quartic, 8) - block(4, 4, (4, 6), (4, 4)))
    print("signed eta*d/(t*g):", relative)
    assert sp.factor(relative**2 * t2 * g2 / d8 - second[eta2]) == 0
    print("All inversion and signed-coupling compatibility checks passed.")


if __name__ == "__main__":
    main()
