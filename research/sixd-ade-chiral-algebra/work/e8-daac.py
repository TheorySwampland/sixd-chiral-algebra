# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""E8 DAAC crossing and the complete primary boundary of the AD simple pole."""

import importlib.util
import json
from functools import lru_cache
from pathlib import Path
import time

import sympy as sp


HERE = Path(__file__).resolve().parent
CHARGE = 29768
Z = sp.Symbol("z")
WCCD = sp.Symbol("wCCD")


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_daac_fast", "virasoro-block-fast.py")
aabd = module("e8_daac_aabd", "e8-aabd.py")
aaab = module("e8_daac_aaab", "e8-aaab.py")


def record(filename):
    return json.loads((HERE / filename).read_text())


def rmap(values):
    return {int(h): sp.Rational(value) for h, value in values.items()}


def block(h, level, left, right):
    return fast.block(h, level, left, right, CHARGE)


def pole_coefficients(spectral, cap, left, right):
    return {
        weight: sum(value*block(h, weight-h, left, right)
                    for h, value in spectral.items() if h <= weight)
        for weight in range(cap)
    }


def regular_products(zero_spectral, one_spectral, cap_zero, cap_one,
                     left_zero, right_zero, left_one, right_one, maximum=25):
    """Subtract every preceding primary family, including odd weights."""
    one = pole_coefficients(one_spectral, cap_one, left_one, right_one)
    known = dict(zero_spectral)
    new = {}
    for weight in range(cap_zero, maximum+1):
        order = weight-cap_zero
        value = sum(
            coefficient*sp.binomial(cap_one-w+order-1, order)
            for w, coefficient in one.items()
        )
        value -= sum(
            coefficient*block(h, weight-h, left_zero, right_zero)
            for h, coefficient in known.items()
        )
        new[weight] = sp.factor(value)
        known[weight] = new[weight]
    return new


@lru_cache(None)
def build_correlator(verbose=False):
    """Return <D∞ A1 A(z) C0>/(a*d), where d=C_ACD."""
    base = record("e8-aabb-result.json")
    aabd_data = record("e8-aabd-result.json")
    aabe_data = record("e8-aabe-result.json")
    aaad_data = record("e8-aaad-result.json")
    aaac_data = record("e8-aaac-result.json")
    aabc_data = record("e8-aabc-result.json")
    gram_data = record("e8-weight20-gram-result.json")
    sq = rmap(base["AA_primitive_square"])
    a2, x2, y2 = sq[8], sq[12], sq[14]
    e2 = sp.Rational(base["AB_primitive18_square"])
    t = sp.Rational(aabd_data["parameters"]["t"])
    rab = aaab.normalized_products(sp.Rational(base["rho"]))
    rac = rmap(aaac_data["normalized_products"])
    rad = {int(h): sp.Rational(sp.sympify(value).subs(sp.Symbol("t"), t))
           for h, value in aaad_data["normalized_products"].items()}
    norms = rmap(aaac_data["AA_composite_norm"])
    _, _, zero_abd, one_abd, _ = aabd.build_correlator()
    regular_abd = regular_products(
        zero_abd, one_abd, 20, 16, (8, 18), (8, 12), (12, 18), (8, 8)
    )
    gram20 = sp.Matrix([
        [sp.Rational(gram_data["AA_norm20"]),
         sp.Rational(gram_data["AA_AB_normalized_product20"])],
        [sp.Rational(gram_data["AA_AB_normalized_product20"]),
         sp.Rational(gram_data["AB_normalized_norm20"])],
    ])
    pair_ad20 = sp.Matrix([rad[20], regular_abd[20]/x2])
    pair_ac20 = sp.Matrix([rac[20], sp.Rational(aabc_data["parameters"]["s20"])/a2])
    mixed_composite20 = sp.factor((pair_ad20.T*gram20.inv()*pair_ac20)[0])
    primitive20 = sp.factor(
        sp.Rational(aabe_data["vD"])*sp.Rational(aabe_data["tE"])
        * y2*sp.Rational(aabe_data["BBE_square"])/(a2*e2*t)
    )
    odd21 = sp.factor(
        y2*regular_abd[21]*sp.Rational(aabc_data["parameters"]["s21"])
        /(t*sp.Rational(gram_data["AB_spectral21"]))
    )
    zero_spectral = {
        12: rab[14]/t,
        14: rac[14],
        16: y2*rad[16]*rac[16]/(t*norms[16]),
        18: sp.Rational(aabd_data["parameters"]["vD"])
        + y2*rad[18]*rac[18]/(t*norms[18]),
        20: y2*mixed_composite20/t+primitive20,
        21: odd21,
    }
    one_spectral = {
        8: sp.Integer(1),
        12: sp.Rational(aabd_data["parameters"]["wBC"])/t,
        14: WCCD,
    }
    zero = pole_coefficients(zero_spectral, 22, (8, 18), (8, 14))
    one = pole_coefficients(one_spectral, 16, (14, 18), (8, 8))
    infinity = sp.factor(zero[21]-one[15])
    solutions = sp.solve(infinity, WCCD)
    if len(solutions) != 1:
        raise ArithmeticError(("Unexpected CCD solution", solutions))
    value_w = solutions[0]
    one_spectral = {h: sp.factor(value.subs(WCCD, value_w)) for h, value in one_spectral.items()}
    function = sum(value*Z**(weight-22) for weight, value in zero.items())
    function += sum(value*(1-Z)**(weight-16) for weight, value in one.items())
    function = sp.factor(function.subs(WCCD, value_w))
    inversion = sp.cancel(function-Z**(-12)*function.subs(Z, 1/Z))
    if infinity.subs(WCCD, value_w) != 0 or inversion != 0:
        raise ArithmeticError(("DAAC residual", infinity.subs(WCCD, value_w), inversion))
    regular_daac = regular_products(
        zero_spectral, one_spectral, 22, 16, (8, 18), (8, 14), (14, 18), (8, 8)
    )
    boundary = record("e8-boundary25-gram-result.json")
    gram25 = sp.Matrix([[sp.Rational(value) for value in row] for row in boundary["matrix"]])
    pair25 = sp.Matrix([regular_abd[25]/x2, t*regular_daac[25]/y2])
    coordinates25 = gram25.inv()*pair25
    coordinates25 = coordinates25.applyfunc(sp.factor)
    if gram25*coordinates25 != pair25:
        raise ArithmeticError("Boundary coordinate equation failed")
    normalized_norm25 = sp.factor((pair25.T*coordinates25)[0])
    d2 = sp.Rational(aabd_data["coupling_square"]["ACD"])
    ccd_square = sp.factor(a2*d2*value_w**2/y2)
    result = {
        "central_charge": CHARGE,
        "normalization": "F/(a*d), F=<D18(infinity) A8(1) A8(z) C14(0)>, d=C_ACD",
        "wCCD_definition": "y*C_CCD/(a*d)",
        "wCCD": str(value_w),
        "C_CCD_square": str(ccd_square),
        "zero_AD_AC_spectral_product": {str(h): str(sp.factor(value))
                                       for h, value in zero_spectral.items()},
        "one_AA_DC_spectral_product": {str(h): str(value) for h, value in one_spectral.items()},
        "normalized_correlator": str(function),
        "regular_AB_AD_normalized_ae": {str(h): str(value) for h, value in regular_abd.items()},
        "regular_AC_AD_normalized_ad": {str(h): str(value) for h, value in regular_daac.items()},
        "AD20_normalized_composite_pairings": [str(value) for value in pair_ad20],
        "AD20_normalization": "AD20/(x*e)",
        "boundary25_basis": boundary["basis"],
        "boundary25_resolved_vector": "primary projection of A_(0)D, divided by x*e",
        "boundary25_pairings": [str(value) for value in pair25],
        "boundary25_coordinates": [str(value) for value in coordinates25],
        "boundary25_normalized_norm": str(normalized_norm25),
        "boundary25_physical_norm": str(sp.factor(x2*e2*normalized_norm25)),
        "boundary25_coordinate_residual": ["0", "0"],
        "all_regular_primary_weights_through25_subtracted": True,
        "infinity_residual": "0",
        "middle_A_inversion_residual": "0",
    }
    if verbose:
        print("DAAC wCCD:", value_w, flush=True)
        print("DAAC C_CCD squared:", ccd_square, flush=True)
        print("DAAC infinity and full z^-12 covariance residuals: 0", flush=True)
        print("AABD regular25 normalized by a*e:", regular_abd[25], flush=True)
        print("DAAC regular25 normalized by a*d:", regular_daac[25], flush=True)
        print("AD25/(x*e) coordinates:", list(coordinates25), flush=True)
        print("AD25/(x*e) coordinate residual: [0, 0]", flush=True)
    return function, result


def main():
    started = time.monotonic()
    _, result = build_correlator(verbose=True)
    (HERE / "e8-daac-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
