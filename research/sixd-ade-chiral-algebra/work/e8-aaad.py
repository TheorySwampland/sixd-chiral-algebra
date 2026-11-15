# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 <A8(infinity) A8(1) A8(z) D18(0)> reconstruction."""

import importlib.util
import json
from functools import lru_cache
from pathlib import Path
import time

import sympy as sp
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent
CHARGE = 29768
Z = sp.Symbol("z")
T = sp.Symbol("t")
spec = importlib.util.spec_from_file_location("e8_aaad_fast", HERE / "virasoro-block-fast.py")
fast = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fast)


def block(h, level, left, right):
    return fast.block(h, level, left, right, CHARGE)


@lru_cache(None)
def build_correlator(verbose=False):
    """Return G/(x*e), with t=y*C_ACD/(x*e), and exact spectral products."""
    variables = {h: sp.Symbol(f"p{h}") for h in (14, 16, 18, 20, 22, 24)}
    products = {12: sp.Integer(1), **variables}
    zero, one = {}, {}
    for weight in range(12, 26):
        zero[weight] = sum(
            coefficient * block(h, weight-h, (8, 8), (8, 18))
            for h, coefficient in products.items() if h <= weight
        )
    for weight in range(12, 16):
        one[weight] = sum(
            coefficient * block(h, weight-h, (18, 8), (8, 8))
            for h, coefficient in products.items() if h <= weight
        )
    equations = []
    for power in range(1, 12):
        coefficient = zero.get(26-power, 0)
        coefficient += sum(
            (-1)**(16-weight) * sp.binomial(power-1, 15-weight) * value
            for weight, value in one.items() if 16-weight <= power
        )
        equations.append(sp.expand(coefficient))
    matrix, rhs = sp.linear_eq_to_matrix(equations, tuple(variables.values()))
    rank = DomainMatrix.from_Matrix(matrix).rank()
    # Keep the actual C14-channel product as the remaining coordinate.
    reduced = [equation.subs(variables[14], T) for equation in equations]
    unknowns = tuple(variables[h] for h in (16, 18, 20, 22, 24))
    solutions = sp.solve(reduced, unknowns, dict=True)
    if len(solutions) != 1 or any(v not in solutions[0] for v in unknowns):
        raise ArithmeticError(("Unexpected remaining parameter count", rank, solutions))
    solution = {variables[14]: T, **solutions[0]}
    if any(sp.cancel(equation.subs(solution)) != 0 for equation in equations):
        raise ArithmeticError("Infinity constraints do not vanish")
    products = {h: sp.factor(value.subs(solution)) for h, value in products.items()}
    function = sum(value * Z**(weight-26) for weight, value in zero.items())
    function += sum(value * (1-Z)**(weight-16) for weight, value in one.items())
    function = sp.factor(function.subs(solution))
    inversion = sp.cancel(function-Z**(-26)*function.subs(Z, 1/Z))
    permutation = sp.cancel(function-(Z-1)**(-16)*function.subs(Z, Z/(Z-1)))
    if inversion != 0 or permutation != 0:
        raise ArithmeticError(("Full crossing failed", inversion, permutation))
    if verbose:
        print("AAAD infinity rank:", rank, "variables:", len(variables), flush=True)
        print("AAAD normalized products:", products, flush=True)
        print("AAAD full inversion residual: 0", flush=True)
        print("AAAD identical-A permutation residual: 0", flush=True)
    return function, products, rank


def compact_correlator(function):
    sigma = Z**2-Z+1
    delta = Z**2*(1-Z)**2
    b = sp.Symbol("b")
    numerator = sp.cancel(function*Z**14*(1-Z)**4)
    polynomial = sp.Poly(sp.expand(numerator-sigma**3-b*delta), Z)
    solutions = sp.solve(polynomial.all_coeffs(), b, dict=True)
    if len(solutions) != 1:
        raise ArithmeticError(("Unexpected compact correlator", solutions))
    return sp.factor(solutions[0][b])


def main():
    started = time.monotonic()
    function, products, rank = build_correlator(verbose=True)
    compact = compact_correlator(function)
    record = json.loads((HERE / "e8-aabb-result.json").read_text())
    x2 = sp.Rational(record["AA_primitive_square"]["12"])
    y2 = sp.Rational(record["AA_primitive_square"]["14"])
    e2 = sp.Rational(record["AB_primitive18_square"])
    multiplier = sp.factor(x2*e2/y2)
    print("Compact delta coefficient:", compact, flush=True)
    print("C_ACD squared:", multiplier*T**2, flush=True)
    result = {
        "central_charge": CHARGE,
        "normalization": "G/(x*e), x=C_AAB, e=C_ABD",
        "parameter": "t=y*C_ACD/(x*e), y=C_AAC",
        "normalized_products": {str(h): str(value) for h, value in products.items()},
        "compact_delta_coefficient": str(compact),
        "C_ACD_square": str(multiplier*T**2),
        "C_ACD_square_multiplier": str(multiplier),
        "infinity_rank": rank,
        "number_of_unknown_products": 6,
        "remaining_parameter_count": 1,
        "inversion_residual": "0",
        "identical_A_permutation_residual": "0",
    }
    (HERE / "e8-aaad-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
