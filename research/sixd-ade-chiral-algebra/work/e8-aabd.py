# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 <D18(infinity) A8(1) A8(z) B12(0)> crossing."""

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
T, VD, WBC = sp.symbols("t vD wBC")


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_aabd_fast", "virasoro-block-fast.py")
aaab = module("e8_aabd_aaab", "e8-aaab.py")


def block(h, level, left, right):
    return fast.block(h, level, left, right, CHARGE)


def fixed_data():
    base = json.loads((HERE / "e8-aabb-result.json").read_text())
    abbb = json.loads((HERE / "e8-abbb-result.json").read_text())
    aaad = json.loads((HERE / "e8-aaad-result.json").read_text())
    squares = {int(h): sp.Rational(value) for h, value in base["AA_primitive_square"].items()}
    e2 = sp.Rational(base["AB_primitive18_square"])
    products_ab = aaab.normalized_products(sp.Rational(base["rho"]))
    products_ad = {int(h): sp.sympify(value, locals={"t": T})
                   for h, value in aaad["normalized_products"].items()}
    norms = aaab.composite_norms(squares[14])
    signed_bbd = sp.Rational(abbb["normalized_AB_BB_primitive18_product"])
    # signed_bbd = e*C_BBD/(a*x), whereas the one-channel product is
    # x*C_BBD/(a*e).
    crossed_b = sp.factor(squares[12]*signed_bbd/e2)
    return squares, e2, products_ab, products_ad, norms, crossed_b


@lru_cache(None)
def build_correlator(verbose=False):
    """Return F/(a*e), the solved parameters, and normalized pole spectra."""
    squares, e2, rab, rad, norms, crossed_b = fixed_data()
    zero_spectral = {
        12: rab[12],
        14: squares[12]*rab[14]*T/squares[14],
        16: squares[12]*rab[16]*rad[16]/norms[16],
        18: VD+squares[12]*rab[18]*rad[18]/norms[18],
    }
    one_spectral = {8: sp.Integer(1), 12: crossed_b, 14: WBC}
    zero, one = {}, {}
    for weight in range(12, 20):
        zero[weight] = sum(
            value*block(h, weight-h, (8, 18), (8, 12))
            for h, value in zero_spectral.items() if h <= weight
        )
    for weight in range(8, 16):
        one[weight] = sum(
            value*block(h, weight-h, (12, 18), (8, 8))
            for h, value in one_spectral.items() if h <= weight
        )
    # The shared AD infinity family starts at B12, giving O(z^-2).
    infinity = sp.expand(zero.get(19, 0)-one.get(15, 0))
    function = sum(value*Z**(weight-20) for weight, value in zero.items())
    function += sum(value*(1-Z)**(weight-16) for weight, value in one.items())
    # Dilation exchanges the two A fields. The infinity insertion contributes
    # +18, the three finite insertions contribute -(8+8+12), hence z^-10.
    residual = sp.together(function-Z**(-10)*function.subs(Z, 1/Z))
    equations = [infinity]
    equations.extend(sp.Poly(residual.as_numer_denom()[0], Z).all_coeffs())
    variables = (T, VD, WBC)
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    rank = DomainMatrix.from_Matrix(matrix).rank()
    solutions = sp.solve(equations, variables, dict=True)
    if len(solutions) != 1:
        raise ArithmeticError(("Unexpected solution set", rank, solutions))
    solution = solutions[0]
    if any(variable not in solution for variable in variables):
        raise ArithmeticError(("Unfixed parameter", rank, solution))
    function = sp.factor(function.subs(solution))
    infinity = sp.factor(infinity.subs(solution))
    inversion = sp.cancel(function-Z**(-10)*function.subs(Z, 1/Z))
    if infinity != 0 or inversion != 0:
        raise ArithmeticError(("Reconstruction residual", infinity, inversion))
    zero_spectral = {h: sp.factor(value.subs(solution)) for h, value in zero_spectral.items()}
    one_spectral = {h: sp.factor(value.subs(solution)) for h, value in one_spectral.items()}
    if verbose:
        print("AABD combined rank:", rank, "unknowns:", len(variables), flush=True)
        print("AABD parameter solution:", solution, flush=True)
        print("AABD infinity residual: 0", flush=True)
        print("AABD full middle-A inversion residual: 0", flush=True)
    return function, solution, zero_spectral, one_spectral, rank


def main():
    started = time.monotonic()
    function, solution, zero_spectral, one_spectral, rank = build_correlator(verbose=True)
    squares, e2, _, _, _, _ = fixed_data()
    coupling_squares = {
        "ACD": sp.factor(squares[12]*e2*solution[T]**2/squares[14]),
        "ADD": sp.factor(squares[8]*solution[VD]**2),
        "BCD": sp.factor(squares[8]*e2*solution[WBC]**2/squares[14]),
    }
    print("New coupling squares:", coupling_squares, flush=True)
    result = {
        "central_charge": CHARGE,
        "normalization": "F/(a*e), F=<D18(infinity) A8(1) A8(z) B12(0)>",
        "parameter_definition": {
            "t": "y*C_ACD/(x*e)",
            "vD": "C_ADD/a",
            "wBC": "y*C_BCD/(a*e)",
        },
        "parameters": {str(variable): str(value) for variable, value in solution.items()},
        "coupling_square": {key: str(value) for key, value in coupling_squares.items()},
        "zero_AB_AD_spectral_product": {str(h): str(value) for h, value in zero_spectral.items()},
        "one_AA_BD_spectral_product": {str(h): str(value) for h, value in one_spectral.items()},
        "normalized_correlator": str(function),
        "constraint_rank": rank,
        "infinity_residual": "0",
        "middle_A_inversion_residual": "0",
    }
    (HERE / "e8-aabd-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
