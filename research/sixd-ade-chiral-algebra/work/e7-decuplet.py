# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""E7 weight-ten mixed correlators from complete low primary channels."""

import importlib.util
import json
from pathlib import Path

import sympy as sp


def load_block(name):
    path = Path(__file__).with_name(name)
    spec = importlib.util.spec_from_file_location("e7_decuplet_blocks", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


blocks = load_block("virasoro-block-fast.py")
z, t = sp.symbols("z t")
C = 9583


def block(h, level, left=(6, 6), right=(6, 6)):
    return blocks.block(h, level, left, right, C)


def caaa():
    p, q, r = sp.symbols("p q r")
    function = 0
    for weight in range(6, 12):
        coefficient = 0
        for primary, coupling in ((6, p), (8, q), (10, r)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (6, 10), (6, 6))
        function += coefficient * (z ** (weight - 12) + (1 - z) ** (weight - 12))
    numerator = sp.together(function - z ** -8 * function.subs(z, 1 / z)).as_numer_denom()[0]
    solution = sp.solve(sp.Poly(numerator, z).all_coeffs(), r, dict=True)
    print("CAAA r=y*e in p=a*y,q=x*v:", solution, flush=True)
    assert len(solution) == 1
    function = sp.factor(function.subs(solution[0]))
    assert sp.cancel(function - z ** -8 * function.subs(z, 1 / z)) == 0
    return function, solution[0]


def caaa_primary12(function, solution):
    p, q, r = sp.symbols("p q r")
    coefficient = sp.expand(sp.series(z**12*function, z, 0, 13).removeO()).coeff(z, 12)
    coefficient -= p*block(6, 6, (6, 10), (6, 6))
    coefficient -= q*block(8, 4, (6, 10), (6, 6))
    coefficient -= solution[r]*block(10, 2, (6, 10), (6, 6))
    coefficient = sp.factor(coefficient)
    print("AA dot AC at weight12, p=ay,q=xv:", coefficient, flush=True)
    return coefficient


def aabc():
    p, q, r, k6, k8, k10, k12 = sp.symbols("p q r k6 k8 k10 k12")
    function = 0
    for weight in range(6, 12):
        coefficient = 0
        for primary, coupling in ((6, p), (8, q), (10, r)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (8, 10), (6, 6))
        function += coefficient * z ** (weight - 12)
    for weight in range(6, 14):
        coefficient = 0
        for primary, coupling in ((6, k6), (8, k8), (10, k10), (12, k12)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (6, 10), (6, 8))
        function += coefficient * (1 - z) ** (weight - 14)
    numerator = sp.together(function - (1-z)**-10 * function.subs(z, z/(z-1))).as_numer_denom()[0]
    equations = sp.Poly(numerator, z).all_coeffs()
    solutions = sp.solve(equations, (p, q, r, k12), dict=True)
    print("AABC p=av,q=xd,r=yf; k6=xy,k8=uv,k10=ve:", solutions, flush=True)
    assert len(solutions) == 1
    solved = sp.factor(function.subs(solutions[0]))
    assert sp.cancel(solved-(1-z)**-10*solved.subs(z,z/(z-1))) == 0
    return solved, solutions[0]


def acca():
    Y, V, E2, AE = sp.symbols("Y V E2 AE")
    q12, q14, q15, s8, s10, s12, s14, s16, s18 = variables = sp.symbols(
        "q12 q14 q15 s8 s10 s12 s14 s16 s18")
    origin = {}
    crossed = {}
    for weight in range(6, 16):
        coefficient = 0
        for primary, coupling in ((6, Y), (8, V), (10, E2), (12, q12), (14, q14), (15, q15)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (10, 6), (10, 6))
        origin[16-weight] = coefficient
    for weight in range(20):
        coefficient = block(0, weight, (6, 6), (10, 10)) if weight != 1 else 0
        for primary, coupling in ((6, AE), (8, s8), (10, s10), (12, s12), (14, s14), (16, s16), (18, s18)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (6, 6), (10, 10))
        crossed[20-weight] = coefficient
    equations = [origin.get(n, 0) + sum(
        value * (-1)**power * sp.binomial(n-1, n-power)
        for power, value in crossed.items() if power <= n)
        for n in range(1, 10)]
    solutions = sp.solve(equations, variables, dict=True)
    print("ACCA solutions in Y,V,E2,AE:", solutions, flush=True)
    assert len(solutions) == 1
    function = sum(value*z**-power for power, value in origin.items())
    function += sum(value*(1-z)**-power for power, value in crossed.items())
    solved = sp.factor(function.subs(solutions[0]))
    residual = sp.cancel(solved-z**-20*solved.subs(z, 1/z))
    print("ACCA inversion residual:", residual, flush=True)
    assert residual == 0
    return solved, solutions[0]


if __name__ == "__main__":
    caaa_function, first = caaa()
    aa_ac = caaa_primary12(caaa_function, first)
    _, second = aabc()
    _, third = acca()
    result = {name: {str(key): str(value) for key, value in solution.items()}
              for name, solution in (("CAAA", first), ("AABC", second), ("ACCA", third))}
    result["primary12"] = {"AA_AC": str(aa_ac), "AB_AC": str(second[sp.Symbol("k12")]),
                           "AC_AC": str(third[sp.Symbol("q12")])}
    Path(__file__).with_name("e7-decuplet-data.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
