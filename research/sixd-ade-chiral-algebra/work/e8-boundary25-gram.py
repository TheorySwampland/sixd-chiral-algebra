# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 primary weight-25 Gram matrix from fixed four-point functions."""

import importlib.util
import json
from pathlib import Path
import time

import sympy as sp


HERE = Path(__file__).resolve().parent
C = 29768
Z = sp.Symbol("z")
spec = importlib.util.spec_from_file_location("e8_boundary25_fast", HERE / "virasoro-block-fast.py")
fast = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fast)


def read(filename):
    return json.loads((HERE / filename).read_text())


def rational_map(values):
    return {int(h): sp.Rational(value) for h, value in values.items()}


def block(h, level, pair):
    return fast.block(h, level, pair[0], pair[1], C)


def poles(spectrum, bound, pair, vacuum=False):
    result = {}
    for weight in range(bound):
        value = block(0, weight, pair) if vacuum and weight != 1 else sp.Integer(0)
        value += sum(coefficient*block(h, weight-h, pair)
                     for h, coefficient in spectrum.items() if h <= weight)
        result[weight] = value
    return result


def regular_from_poles(one, one_bound, degree):
    assert degree >= 0
    return sum(coefficient*sp.binomial(one_bound-weight+degree-1, degree)
               for weight, coefficient in one.items())


def rational_coefficient(function, exponent):
    """Exact Laurent coefficient when poles are only at zero and one."""
    numerator, denominator = sp.cancel(function).as_numer_denom()
    constant, factors = sp.factor_list(denominator, Z)
    zero_order = one_order = 0
    for factor, power in factors:
        if factor == Z:
            zero_order = power
        elif factor == Z-1:
            one_order = power
        else:
            raise ArithmeticError(("Unexpected denominator factor", factor))
    target = exponent+zero_order
    if target < 0:
        return sp.Integer(0)
    value = sp.Integer(0)
    for (degree,), coefficient in sp.Poly(numerator, Z).terms():
        remaining = target-degree
        if remaining >= 0:
            if one_order:
                value += coefficient*sp.binomial(one_order+remaining-1, remaining)
            elif remaining == 0:
                value += coefficient
    return sp.factor((-1)**one_order*value/constant)


def extend(spectrum, pair, raw, label):
    spectrum = dict(spectrum)
    for weight in (23, 24, 25):
        value = raw(weight)
        value -= sum(coefficient*block(h, weight-h, pair)
                     for h, coefficient in spectrum.items() if h < weight)
        spectrum[weight] = sp.factor(value)
        print(label, "primary", weight, "completed", flush=True)
    return spectrum


def main():
    started = time.monotonic()
    aabb = read("e8-aabb-result.json")
    aabc = read("e8-aabc-result.json")
    acca = read("e8-acca-result.json")
    old = read("e8-weight20-gram-result.json")
    aa = rational_map(aabb["AA_primitive_square"])
    a2, x2, y2 = aa[8], aa[12], aa[14]

    ab = rational_map(aabb["AB_spectral_square"])
    ab.update({
        20: a2*x2*sp.Rational(old["AB_normalized_norm20"]),
        21: sp.Rational(old["AB_spectral21"]),
        22: a2*x2*sp.Rational(old["AB_normalized_norm22"]),
    })
    ac = rational_map(acca["AC_spectral_square"])
    cross = rational_map(aabc["zero_AB_AC_spectral_product"])
    cross[22] = sp.Rational(aabc["derived"]["regular22_AB_AC_normalized_product"])

    # AABB has no nonnegative-power contribution from its zero principal part.
    aabb_one = poles(rational_map(aabb["AA_BB_spectral_product"]), 24,
                     ((8, 8), (12, 12)), vacuum=True)
    aabc_one = poles(rational_map(aabc["one_AA_BC_spectral_product"]), 16,
                     ((14, 12), (8, 8)))
    ac_function = sp.sympify(acca["normalized_correlator"], locals={"z": Z})
    # This normalization check validates the Laurent extractor, not a new OPE.
    assert rational_coefficient(ac_function, -14) == ac[8]
    ab = extend(ab, ((12, 8), (12, 8)),
                lambda weight: regular_from_poles(aabb_one, 24, weight-20), "AB-AB")
    ac = extend(ac, ((14, 8), (14, 8)),
                lambda weight: rational_coefficient(ac_function, weight-22), "AC-AC")
    cross = extend(cross, ((8, 12), (8, 14)),
                   lambda weight: regular_from_poles(aabc_one, 16, weight-22), "AB-AC/(xy)")

    matrix = sp.Matrix([
        [ab[25]/(a2*x2), cross[25]/a2],
        [cross[25]/a2, ac[25]/(a2*y2)],
    ]).applyfunc(sp.factor)
    determinant = sp.factor(matrix.det())
    schur = sp.factor(matrix[1, 1]-matrix[0, 1]**2/matrix[0, 0])
    assert matrix[0, 0] > 0 and determinant > 0 and schur > 0
    assert determinant == matrix[0, 0]*schur
    print("Weight25 Gram:", matrix, flush=True)
    print("Weight25 determinant:", determinant, flush=True)
    print("Weight25 Schur complement:", schur, flush=True)
    result = {
        "central_charge": C,
        "basis": ["AB_primary25/(a*x)", "AC_primary25/(a*y)"],
        "matrix": [[str(value) for value in matrix.row(i)] for i in range(2)],
        "determinant": str(determinant),
        "schur_complement": str(schur),
        "first_minor_positive": True,
        "determinant_positive": True,
        "schur_identity_residual": "0",
        "new_AB_spectral_square": {str(h): str(ab[h]) for h in (23, 24, 25)},
        "new_AC_spectral_square": {str(h): str(ac[h]) for h in (23, 24, 25)},
        "new_AB_AC_normalized_product": {str(h): str(cross[h]) for h in (23, 24, 25)},
        "accepted_lower_primary_weights": sorted(h for h in ab if h <= 22),
        "odd21_and23_and_full24_subtracted": True,
    }
    output = HERE / "e8-boundary25-gram-result.json"
    output.write_text(json.dumps(result, indent=2)+"\n")
    print("Saved", output, flush=True)
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
