# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact E6 seed correlator reconstruction from the physical PBW channels.

No principal W-algebra structure constants enter the reconstruction.
"""

import importlib.util
from pathlib import Path

import sympy as sp


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("virasoro_block_e6", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
z, t = sp.symbols("z t")
C = 3750


def block(h, level, left=(5, 5), right=(5, 5)):
    return blocks.block(h, level, left, right, C)


def self_correlator():
    x, y = sp.symbols("x y")
    poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 10):
        poles[weight] = block(0, weight)
        if weight >= 6:
            poles[weight] += x * block(6, weight - 6)
        if weight >= 8:
            poles[weight] += y * block(8, weight - 8)
    function = 1 + sum(value * (z ** (weight - 10) + (1 - z) ** (weight - 10))
                       for weight, value in poles.items())
    numerator = sp.together(function - z**(-10) * function.subs(z, 1 / z)).as_numer_denom()[0]
    equations = sp.Poly(numerator, z).all_coeffs()
    solutions = sp.solve(equations, (x, y), dict=True)
    print("5555 crossing solution:", solutions, flush=True)
    assert len(solutions) == 1
    function = sp.factor(function.subs(solutions[0]))
    assert sp.cancel(function - z**(-10) * function.subs(z, 1 / z)) == 0
    return function, solutions[0], (x, y)


def coefficient(function, degree):
    return sp.expand(sp.series(function, z, 0, degree + 1).removeO()).coeff(z, degree)


def mixed_correlator(x):
    eta2, u6, u8, u10 = sp.symbols("eta2 u6 u8 u10")
    mixed = sum(x * block(5, weight - 5, (6, 5), (6, 5)) * z**(weight - 11)
                for weight in range(5, 11))
    mixed += sum(eta2 * block(9, weight - 9, (6, 5), (6, 5)) * z**(weight - 11)
                 for weight in range(9, 11))
    for weight in range(12):
        value = block(0, weight, (5, 5), (6, 6)) if weight != 1 else 0
        for primary, coupling in ((6, u6), (8, u8), (10, u10)):
            if weight >= primary:
                value += coupling * block(primary, weight - primary, (5, 5), (6, 6))
        mixed += value * (1 - z)**(weight - 12)
    expansion = sp.expand(sp.series(mixed.subs(z, 1 / t), t, 0, 6).removeO())
    solutions = sp.solve([expansion.coeff(t, n) for n in range(1, 6)],
                         (eta2, u6, u8, u10, sp.Symbol("y")), dict=True)
    print("5566 crossing solution:", solutions, flush=True)
    assert len(solutions) == 1
    mixed = sp.factor(mixed.subs(solutions[0]))
    assert sp.cancel(mixed - z**(-12) * mixed.subs(z, 1 / z)) == 0
    return mixed, solutions[0]


def sextic_correlator(a2, b2, v2):
    poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 12):
        poles[weight] = block(0, weight, (6, 6), (6, 6))
        for primary, coupling in ((6, a2), (8, b2), (10, v2)):
            if weight >= primary:
                poles[weight] += coupling * block(primary, weight - primary, (6, 6), (6, 6))
    function = 1 + sum(value * (z**(weight - 12) + (1 - z)**(weight - 12))
                       for weight, value in poles.items())
    residual = sp.cancel(function - z**(-12) * function.subs(z, 1 / z))
    print("6666 inversion residual:", residual, flush=True)
    assert residual == 0
    return sp.factor(function)


def primary12_gram(first, mixed, sextic, x, y, s2, a2, b2, v2, products):
    aa = coefficient(z**10 * first, 12) - block(0, 12)
    for h, coupling in ((6, x), (8, y), (10, s2)):
        aa -= coupling * block(h, 12 - h)
    bb = coefficient(z**12 * sextic, 12) - block(0, 12, (6, 6), (6, 6))
    for h, coupling in ((6, a2), (8, b2), (10, v2)):
        bb -= coupling * block(h, 12 - h, (6, 6), (6, 6))
    ab = coefficient(z**12 * mixed.subs(z, 1 - z), 12) - block(0, 12, (5, 5), (6, 6))
    for h in (6, 8, 10):
        ab -= products[sp.Symbol(f"u{h}")] * block(h, 12 - h, (5, 5), (6, 6))
    aa, ab, bb = map(sp.factor, (aa, ab, bb))
    print("primary12 AA/BB Gram:", aa, ab, bb, flush=True)
    print("primary12 Gram determinant:", sp.factor(aa * bb - ab**2), flush=True)
    assert aa * bb - ab**2 != 0


def main():
    function, solution, variables = self_correlator()
    print("remaining variables:", function.free_symbols - {z}, flush=True)
    x, y = variables
    xv = solution[x]
    s2 = sp.factor(coefficient(z**10 * function, 10) - block(0, 10)
                   - xv * block(6, 4) - y * block(8, 2))
    print("55->composite10 coupling square:", s2, flush=True)
    mixed, second = mixed_correlator(xv)
    xv = sp.factor(xv.subs(second))
    yv = second[y]
    s2v = sp.factor(s2.subs(second))
    print("556 square:", xv, flush=True)
    print("558 square:", yv, flush=True)
    print("55->composite10 square:", s2v, flush=True)
    a2 = sp.factor(second[sp.Symbol("u6")]**2 / xv)
    b2 = sp.factor(second[sp.Symbol("u8")]**2 / yv)
    v2 = sp.factor(second[sp.Symbol("u10")]**2 / s2v)
    print("666 square:", a2, flush=True)
    print("668 square:", b2, flush=True)
    print("66->composite10 square:", v2, flush=True)
    sextic = sextic_correlator(a2, b2, v2)
    primary12_gram(function.subs(second), mixed, sextic, xv, yv, s2v, a2, b2, v2, second)
    print("All rational crossing identities passed.", flush=True)


if __name__ == "__main__":
    main()
