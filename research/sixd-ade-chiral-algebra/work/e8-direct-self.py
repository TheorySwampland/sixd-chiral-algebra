# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Direct E8 weight-eight self crossing from Virasoro Ward blocks.

No principal W-algebra OPE coefficient is supplied to the reconstruction.
"""

import importlib.util
from pathlib import Path
import time

import sympy as sp


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("virasoro_block_e8_self", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
C = 29768
z = sp.Symbol("z")


def block(h, level):
    return blocks.block(h, level, (8, 8), (8, 8), C)


def main():
    started = time.monotonic()
    a, x, y = sp.symbols("a2 x2 y2")
    poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 16):
        poles[weight] = block(0, weight)
        for primary, coupling_square in ((8, a), (12, x), (14, y)):
            if weight >= primary:
                poles[weight] += coupling_square * block(primary, weight - primary)
        print("completed pole weight", weight, "elapsed", round(time.monotonic() - started, 3), flush=True)
    function = 1 + sum(value * (z**(weight - 16) + (1 - z)**(weight - 16))
                       for weight, value in poles.items())
    numerator = sp.together(function - z**(-16) * function.subs(z, 1 / z)).as_numer_denom()[0]
    equations = sp.Poly(numerator, z).all_coeffs()
    matrix, rhs = sp.linear_eq_to_matrix(equations, (a, x, y))
    print("constraint rank:", matrix.rank(), flush=True)
    solutions = sp.solve(equations, (a, x, y), dict=True)
    print("8888 direct solution:", solutions, flush=True)
    assert len(solutions) == 1
    reconstructed = sp.factor(function.subs(solutions[0]))
    assert sp.cancel(reconstructed - z**(-16) * reconstructed.subs(z, 1 / z)) == 0
    print("full inversion residual: 0", flush=True)
    # Compare only after solving; these reference constants are not inputs.
    reference_a = sp.Rational(6925404577403590259188816316880997984169199616,
                              88045345956435607219790306820008146219375)
    reference_b = sp.Rational(1262945634053482878813101747538432,
                              22228721313722652718481896625)
    reference_c = sp.Rational(7746803635871960523136925916831176283,
                              286342000415603964136102039657877878)
    reference_d = sp.Rational(6083452292682129493352095131537521402807334281560497720000,
                              187613109448471242498376677968303642792143371445967210167)
    residuals = [sp.factor((1 - reference_a * a + reference_b * x).subs(solutions[0])),
                 sp.factor((y - reference_c * x + reference_d * a).subs(solutions[0]))]
    print("reference equation residuals:", residuals, flush=True)
    assert residuals == [0, 0]
    print("total seconds:", round(time.monotonic() - started, 3), flush=True)


if __name__ == "__main__":
    main()
