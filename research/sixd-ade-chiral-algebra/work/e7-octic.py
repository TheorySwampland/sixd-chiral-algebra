# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""E7 octic correlators and weight-twelve channel data from rational crossing."""

import importlib.util
from pathlib import Path

import sympy as sp


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("virasoro_block_e7_octic", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
C = 9583
z = sp.Symbol("z")


def block(h, level, left=(8, 8), right=(8, 8)):
    return blocks.block(h, level, left, right, C)


def three_octic():
    r6, r8, r10, s12, s14 = sp.symbols("r6 r8 r10 s12 s14")
    function = 0
    for weight in range(6, 16):
        coefficient = 0
        for primary, coupling in ((6, r6), (8, r8), (10, r10), (12, s12), (14, s14)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (8, 6), (8, 8))
        function += coefficient * (z ** (weight - 16) + (1 - z) ** (weight - 16))
    numerator = sp.together(function - z ** -18 * function.subs(z, 1 / z)).as_numer_denom()[0]
    solution = sp.solve(sp.Poly(numerator, z).all_coeffs(), (s12, s14), dict=True)
    print("ABBB solution:", solution, flush=True)
    assert len(solution) == 1
    solved = sp.factor(function.subs(solution[0]))
    assert sp.cancel(solved - z ** -18 * solved.subs(z, 1 / z)) == 0
    return solved, solution[0]


def four_octic():
    u2, b2, d2, n12, n14 = sp.symbols("u2 b2 d2 n12 n14")
    function = sp.Integer(1)
    for weight in range(16):
        coefficient = block(0, weight) if weight != 1 else 0
        for primary, coupling in ((6, u2), (8, b2), (10, d2), (12, n12), (14, n14)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary)
        function += coefficient * (z ** (weight - 16) + (1 - z) ** (weight - 16))
    numerator = sp.together(function - z ** -16 * function.subs(z, 1 / z)).as_numer_denom()[0]
    solution = sp.solve(sp.Poly(numerator, z).all_coeffs(), (n12, n14), dict=True)
    print("BBBB solution:", solution, flush=True)
    assert len(solution) == 1
    solved = sp.factor(function.subs(solution[0]))
    assert sp.cancel(solved - z ** -16 * solved.subs(z, 1 / z)) == 0
    return solved, solution[0]


if __name__ == "__main__":
    three_octic()
    four_octic()
