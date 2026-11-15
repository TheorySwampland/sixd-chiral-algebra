# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 <B12(infinity) A8(1) A8(z) C14(0)> crossing."""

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
S20, S21, VBC = sp.symbols("s20 s21 vBC")


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_aabc_fast", "virasoro-block-fast.py")
aaab = module("e8_aabc_aaab", "e8-aaab.py")


def read_record(filename):
    return json.loads((HERE / filename).read_text())


def rational_map(values):
    return {int(h): sp.Rational(value) for h, value in values.items()}


def block(h, level, left, right):
    return fast.block(h, level, left, right, CHARGE)


def fixed_data():
    base = read_record("e8-aabb-result.json")
    aaac = read_record("e8-aaac-result.json")
    aabd = read_record("e8-aabd-result.json")
    squares = rational_map(base["AA_primitive_square"])
    e2 = sp.Rational(base["AB_primitive18_square"])
    rho = sp.Rational(base["rho"])
    rab = aaab.normalized_products(rho)
    rac = rational_map(aaac["normalized_products"])
    norms = rational_map(aaac["AA_composite_norm"])
    t = sp.Rational(aabd["parameters"]["t"])
    bb_products = rational_map(base["AA_BB_spectral_product"])
    return squares, e2, rho, rab, rac, norms, t, bb_products


@lru_cache(None)
def build_correlator(verbose=False):
    """Return F/(x*y), fixed parameters, and oriented pole spectra."""
    sq, e2, rho, rab, rac, norms, t, bb = fixed_data()
    a2, y2 = sq[8], sq[14]
    zero_spectral = {
        8: sp.Integer(1),
        12: a2*rab[12]*rab[14]/y2,
        14: a2*rab[14]*rac[14]/y2,
        16: a2*rab[16]*rac[16]/norms[16],
        18: a2*rho*rac[18]/norms[18]+e2*t/y2,
        20: S20,
        21: S21,
    }
    one_spectral = {
        8: a2*rab[14]/y2,
        12: bb[14]/y2,
        14: VBC,
    }
    zero, one = {}, {}
    for weight in range(8, 22):
        zero[weight] = sum(
            value*block(h, weight-h, (8, 12), (8, 14))
            for h, value in zero_spectral.items() if h <= weight
        )
    for weight in range(8, 16):
        one[weight] = sum(
            value*block(h, weight-h, (14, 12), (8, 8))
            for h, value in one_spectral.items() if h <= weight
        )
    infinity = []
    for power in range(1, 4):
        value = zero.get(22-power, 0)
        value += sum(
            (-1)**(16-weight)*sp.binomial(power-1, 15-weight)*coefficient
            for weight, coefficient in one.items() if 16-weight <= power
        )
        infinity.append(sp.expand(value))
    function = sum(value*Z**(weight-22) for weight, value in zero.items())
    function += sum(value*(1-Z)**(weight-16) for weight, value in one.items())
    # Dilation exchanges the two middle A fields: 12-(8+8+14)=-18.
    residual = sp.together(function-Z**(-18)*function.subs(Z, 1/Z))
    equations = infinity+sp.Poly(residual.as_numer_denom()[0], Z).all_coeffs()
    variables = (S20, S21, VBC)
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    rank = DomainMatrix.from_Matrix(matrix).rank()
    solutions = sp.solve(equations, variables, dict=True)
    if len(solutions) != 1 or any(v not in solutions[0] for v in variables):
        raise ArithmeticError(("Unexpected solution set", rank, solutions))
    solution = solutions[0]
    if any(sp.cancel(value.subs(solution)) != 0 for value in infinity):
        raise ArithmeticError("Infinity constraints do not vanish")
    function = sp.factor(function.subs(solution))
    if sp.cancel(function-Z**(-18)*function.subs(Z, 1/Z)) != 0:
        raise ArithmeticError("Full inversion does not vanish")
    zero_spectral = {h: sp.factor(value.subs(solution)) for h, value in zero_spectral.items()}
    one_spectral = {h: sp.factor(value.subs(solution)) for h, value in one_spectral.items()}
    if verbose:
        print("AABC combined rank:", rank, "unknowns:", len(variables), flush=True)
        print("AABC solution:", solution, flush=True)
        print("AABC infinity residuals: 0, 0, 0", flush=True)
        print("AABC full middle-A inversion residual: 0", flush=True)
    return function, solution, zero_spectral, one_spectral, rank


def gram_consequence(solution):
    """Extract the odd-21 square and the composite part at weight twenty."""
    sq, _, _, _, rac, norms, _, _ = fixed_data()
    record = read_record("e8-weight20-gram-result.json")
    g11 = sp.Rational(record["AA_norm20"])
    g12 = sp.Rational(record["AA_AB_normalized_product20"])
    g22 = sp.Rational(record["AB_normalized_norm20"])
    gram = sp.Matrix([[g11, g12], [g12, g22]])
    # Basis: primary projections (AA, AB/(a*x)).
    # Pair against AC/(a*y): (r20_AC, s20/a^2).
    pairings = sp.Matrix([rac[20], solution[S20]/sq[8]])
    normalized_composite = sp.factor((pairings.T*gram.inv()*pairings)[0])
    composite = sp.factor(sq[8]*sq[14]*normalized_composite)
    aa_part = sp.factor(sq[8]*sq[14]*rac[20]**2/norms[20])
    ab_orthogonal_part = sp.factor(
        sq[8]*sq[14]*(solution[S20]/sq[8]-g12*rac[20]/g11)**2
        /(g22-g12**2/g11)
    )
    if sp.cancel(composite-aa_part-ab_orthogonal_part) != 0:
        raise ArithmeticError("Weight-twenty projection decomposition failed")
    ab_odd = sp.Rational(record["AB_spectral21"])
    ac_odd = sp.factor(sq[12]*sq[14]*solution[S21]**2/ab_odd)
    bcc_square = sp.factor(sq[12]*solution[VBC]**2)
    return {
        "C_BCC_square": bcc_square,
        "AC_odd21_square": ac_odd,
        "AC_composite20_square": composite,
        "AC_AA_composite20_square": aa_part,
        "AC_AB_orthogonal_composite20_square": ab_orthogonal_part,
        "AC_normalized_composite20_pairings": list(pairings),
    }


def regular_twenty_two(zero_spectral, one_spectral, left_zero, right_zero, left_one, right_one):
    """Primary coefficient at the first regular zero-channel weight 22."""
    constant = sum(
        value*block(h, weight-h, left_one, right_one)
        for weight in range(16)
        for h, value in one_spectral.items()
        if h <= weight
    )
    lower = sum(
        value*block(h, 22-h, left_zero, right_zero)
        for h, value in zero_spectral.items()
    )
    return sp.factor(constant-lower)


def main():
    started = time.monotonic()
    function, solution, zero_spectral, one_spectral, rank = build_correlator(verbose=True)
    derived = gram_consequence(solution)
    derived["regular22_AB_AC_normalized_product"] = regular_twenty_two(
        zero_spectral, one_spectral, (8, 12), (8, 14), (14, 12), (8, 8)
    )
    # The zero spectrum includes the oriented odd-21 product, so its level-one
    # descendant is subtracted in the preceding expression.
    _, _, _, _, rac, _, _, _ = fixed_data()
    derived["regular22_AA_AC_normalized_product"] = regular_twenty_two(
        rac, {h: rac[h] for h in (8, 12, 14)}, (8, 8), (8, 14), (14, 8), (8, 8)
    )
    for key, value in derived.items():
        print(key+":", value, flush=True)
    result = {
        "central_charge": CHARGE,
        "normalization": "F/(x*y), F=<B12(infinity) A8(1) A8(z) C14(0)>",
        "parameter_definition": {
            "s20": "oriented AB-AC weight20 spectral product/(x*y)",
            "s21": "oriented AB-AC weight21 spectral product/(x*y)",
            "vBC": "C_BCC/x",
        },
        "parameters": {str(key): str(value) for key, value in solution.items()},
        "zero_AB_AC_spectral_product": {str(h): str(value) for h, value in zero_spectral.items()},
        "one_AA_BC_spectral_product": {str(h): str(value) for h, value in one_spectral.items()},
        "normalized_correlator": str(function),
        "derived": {key: [str(x) for x in value] if isinstance(value, list) else str(value)
                    for key, value in derived.items()},
        "constraint_rank": rank,
        "infinity_residuals": ["0", "0", "0"],
        "middle_A_inversion_residual": "0",
        "composite20_decomposition_residual": "0",
    }
    (HERE / "e8-aabc-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
