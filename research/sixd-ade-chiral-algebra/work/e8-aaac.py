# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 <A8(infinity) A8(1) A8(z) C14(0)> reconstruction."""

import importlib.util
import json
from functools import lru_cache
from pathlib import Path
import time

import sympy as sp
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent
C = 29768
Z = sp.Symbol("z")
V = sp.Symbol("v")


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_aaac_fast", "virasoro-block-fast.py")
aaab = module("e8_aaac_aaab", "e8-aaab.py")
aaab.blocks = fast


def block(h, level, left, right):
    return fast.block(h, level, left, right, C)


def load_fixed_data():
    record = json.loads((HERE / "e8-aabb-result.json").read_text())
    squares = {int(h): sp.Rational(value)
               for h, value in record["AA_primitive_square"].items()}
    rho = sp.Rational(record["rho"])
    previous_products = aaab.normalized_products(rho)
    # x*C_AC^B/(a*y) = x*C_AB^C/(a*y), with C_AC^B=C_AB^C.
    value_v = sp.factor(squares[12] * previous_products[14] / squares[14])
    return record, squares, value_v


@lru_cache(None)
def build_correlator(verbose=False):
    """Return G/(a*y), its channel products, and seven infinity equations.

The free input v is x*C_AC^B/(a*y). The known AABB/AAAB data fixes v.
"""
    p14, p16, p18, p20 = sp.symbols("p14 p16 p18 p20")
    unknowns = (p14, p16, p18, p20)
    products = {8: sp.Integer(1), 12: V, 14: p14, 16: p16, 18: p18, 20: p20}
    zero, one = {}, {}
    for weight in range(8, 22):
        zero[weight] = sum(
            coefficient * block(h, weight-h, (8, 8), (8, 14))
            for h, coefficient in products.items() if h <= weight
        )
    for weight in range(8, 16):
        one[weight] = sum(
            coefficient * block(h, weight-h, (14, 8), (8, 8))
            for h, coefficient in products.items() if h <= weight
        )
    equations = []
    for power in range(1, 8):
        value = zero.get(22-power, 0)
        value += sum(
            (-1)**(16-weight) * sp.binomial(power-1, 15-weight) * coefficient
            for weight, coefficient in one.items() if 16-weight <= power
        )
        equations.append(sp.expand(value))
    matrix, rhs = sp.linear_eq_to_matrix(equations, unknowns)
    rank = DomainMatrix.from_Matrix(matrix).rank()
    solutions = sp.solve(equations, unknowns, dict=True)
    if len(solutions) != 1:
        raise ArithmeticError(("Unexpected solution set", rank, solutions))
    solution = solutions[0]
    if any(variable not in solution for variable in unknowns):
        raise ArithmeticError(("Unfixed channel product", solution))
    products = {h: sp.factor(value.subs(solution)) for h, value in products.items()}
    function = sum(value * Z**(weight-22) for weight, value in zero.items())
    function += sum(value * (1-Z)**(weight-16) for weight, value in one.items())
    function = sp.factor(function.subs(solution))
    inversion = sp.cancel(function-Z**(-22)*function.subs(Z, 1/Z))
    permutation = sp.cancel(function-(Z-1)**(-16)*function.subs(Z, Z/(Z-1)))
    if inversion != 0 or permutation != 0:
        raise ArithmeticError(("Full crossing failed", inversion, permutation))
    if verbose:
        print("AAAC infinity rank:", rank, "unknowns:", len(unknowns), flush=True)
        print("AAAC normalized products:", products, flush=True)
        print("AAAC full inversion residual: 0", flush=True)
        print("AAAC identical-A permutation residual: 0", flush=True)
    return function, products, equations, rank


def aa_norm_twenty(y2):
    """Norm of the AA weight-20 primary projection, after lower families."""
    squares = aaab.self_squares(y2)
    norms = aaab.composite_norms(y2)
    poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 16):
        poles[weight] = block(0, weight, (8, 8), (8, 8))
        poles[weight] += sum(
            coefficient * block(h, weight-h, (8, 8), (8, 8))
            for h, coefficient in squares.items() if h <= weight
        )
    value = sum(coefficient * sp.binomial(19-h, 4) for h, coefficient in poles.items())
    value -= block(0, 20, (8, 8), (8, 8))
    for h, coefficient in {**squares, **norms}.items():
        value -= coefficient * block(h, 20-h, (8, 8), (8, 8))
    return sp.factor(value)


def compact_correlator(function):
    """Write the S3-covariant numerator in sigma, delta."""
    sigma = Z**2-Z+1
    delta = Z**2*(1-Z)**2
    b, d = sp.symbols("b d")
    numerator = sp.cancel(function*Z**14*(1-Z)**8)
    residual = sp.Poly(sp.expand(numerator-sigma**7-b*sigma**4*delta-d*sigma*delta**2), Z)
    solution = sp.solve(residual.all_coeffs(), (b, d), dict=True)
    if len(solution) != 1:
        raise ArithmeticError(("Unexpected compact form", solution))
    return {str(variable): sp.factor(value) for variable, value in solution[0].items()}


def main():
    started = time.monotonic()
    record, squares, value_v = load_fixed_data()
    function, products, _, rank = build_correlator(verbose=True)
    compact = compact_correlator(function)
    fixed_products = {h: sp.factor(value.subs(V, value_v)) for h, value in products.items()}
    generic_y = sp.Symbol("Y")
    norm_twenty = aa_norm_twenty(generic_y)
    norms = aaab.composite_norms(squares[14])
    norms[20] = sp.factor(norm_twenty.subs(generic_y, squares[14]))
    projected_squares = {
        h: sp.factor(squares[8]*squares[14]*fixed_products[h]**2/norms[h])
        for h in (16, 18, 20)
    }
    acc_square = sp.factor(squares[8]*fixed_products[14]**2)
    acb_square = sp.factor(squares[8]*squares[14]*value_v**2/squares[12])
    if acb_square != sp.Rational(record["AB_spectral_square"]["14"]):
        raise ArithmeticError("The fixed AC->B coefficient does not match cyclicity")
    for h, value in norms.items():
        if value <= 0:
            raise ArithmeticError(("Nonpositive computed AA norm", h, value))
    print("Fixed v:", value_v, flush=True)
    print("Compact numerator coefficients:", compact, flush=True)
    print("Fixed C_ACC/a:", fixed_products[14], flush=True)
    print("C_ACC squared:", acc_square, flush=True)
    print("AA weight20 norm:", norms[20], flush=True)
    print("AC squared projections onto AA composites:", projected_squares, flush=True)
    result = {
        "central_charge": C,
        "normalization": "G/(a*y), with a=C_AAA and y=C_AAC",
        "fixed_v": str(value_v),
        "normalized_products": {str(h): str(value) for h, value in fixed_products.items()},
        "generic_normalized_products": {str(h): str(value) for h, value in products.items()},
        "compact_numerator": {key: str(value) for key, value in compact.items()},
        "C_ACC_over_a": str(fixed_products[14]),
        "C_ACC_square": str(acc_square),
        "C_ACB_square": str(acb_square),
        "AA_composite_norm": {str(h): str(value) for h, value in norms.items()},
        "AA_composite20_norm_affine_Y": str(norm_twenty),
        "AC_AA_composite_projection_square": {str(h): str(value)
                                             for h, value in projected_squares.items()},
        "infinity_rank": rank,
        "inversion_residual": "0",
        "identical_A_permutation_residual": "0",
    }
    (HERE / "e8-aaac-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
