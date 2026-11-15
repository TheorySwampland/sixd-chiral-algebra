# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact weight-twenty E8 composite Gram matrix from fixed four-point data."""

import argparse
import importlib.util
import json
from pathlib import Path
import time

import sympy as sp


HERE = Path(__file__).resolve().parent
C = 29768


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_gram_fast", "virasoro-block-fast.py")
aaab = module("e8_gram_aaab", "e8-aaab.py")


def block(h, level, left, right):
    return fast.block(h, level, left, right, C)


def rational_dictionary(value):
    return {int(h): sp.Rational(coefficient) for h, coefficient in value.items()}


def channel_poles(couplings, bound, left, right, vacuum=False):
    poles = {}
    for weight in range(bound):
        value = block(0, weight, left, right) if vacuum and weight != 1 else sp.Integer(0)
        value += sum(coefficient * block(h, weight-h, left, right)
                     for h, coefficient in couplings.items() if h <= weight)
        poles[weight] = value
    return poles


def primary_remainder(raw, weight, couplings, left, right, vacuum=False):
    value = raw
    if vacuum:
        value -= block(0, weight, left, right)
    value -= sum(coefficient * block(h, weight-h, left, right)
                 for h, coefficient in couplings.items() if h < weight)
    return sp.factor(value)


def composite_gram(source=HERE / "e8-aabb-result.json", verbose=False):
    started = time.monotonic()
    record = json.loads(source.read_text())
    Y, rho = sp.Rational(record["Y"]), sp.Rational(record["rho"])
    aa = rational_dictionary(record["AA_primitive_square"])
    ab = rational_dictionary(record["AB_spectral_square"])
    crossed = rational_dictionary(record["AA_BB_spectral_product"])
    composites = aaab.composite_norms(Y)
    mixed = {8: sp.Integer(1), **aaab.normalized_products(rho)}
    aa_lower = {**aa, **composites}

    # U = projection of A_{(-5)}A to the weight-20 primary space.
    self_poles = channel_poles(aa, 16, (8, 8), (8, 8), vacuum=True)
    raw_uu = sum(value * sp.binomial(19-h, 4) for h, value in self_poles.items())
    uu = primary_remainder(raw_uu, 20, aa_lower, (8, 8), (8, 8), vacuum=True)
    if verbose:
        print("Completed AA primary20 norm", round(time.monotonic()-started, 3), flush=True)

    # V = projection of A_{(-1)}B divided by a*x.
    aaab_one = channel_poles(mixed, 16, (12, 8), (8, 8))
    uv = primary_remainder(sum(aaab_one.values()), 20, mixed, (8, 8), (8, 12))
    if verbose:
        print("Completed AA/AB primary20 product", round(time.monotonic()-started, 3), flush=True)

    aabb_one = channel_poles(crossed, 24, (8, 8), (12, 12), vacuum=True)
    raw_vv = sum(aabb_one.values())
    vv_unscaled = primary_remainder(raw_vv, 20, ab, (12, 8), (12, 8))
    normalization = aa[8] * aa[12]
    vv = sp.factor(vv_unscaled / normalization)
    determinant = sp.factor(uu*vv-uv**2)
    assert uu > 0 and determinant > 0
    if verbose:
        print("Completed composite Gram", round(time.monotonic()-started, 3), flush=True)
        print("AA norm20:", uu, flush=True)
        print("AA/AB normalized product20:", uv, flush=True)
        print("AB normalized norm20:", vv, flush=True)
        print("Composite determinant:", determinant, flush=True)
    return {
        "AA_norm20": uu,
        "AA_AB_normalized_product20": uv,
        "AB_normalized_norm20": vv,
        "composite_determinant": determinant,
        "AA_BB_product20": crossed[20],
        "AB_normalization_square": normalization,
    }


def schur_complement(gram, ab_bb_normalized, bb_norm):
    """Squared BB coefficient of the primitive orthogonal E20 direction."""
    uu = gram["AA_norm20"]
    uv = gram["AA_AB_normalized_product20"]
    vv = gram["AB_normalized_norm20"]
    uw = gram["AA_BB_product20"]
    vw = sp.Rational(ab_bb_normalized)
    ww = sp.Rational(bb_norm)
    numerator = vv*uw**2-2*uv*uw*vw+uu*vw**2
    return sp.factor(ww-numerator/gram["composite_determinant"])


def complete_gram(gram, source=HERE / "e8-abbb-result.json"):
    record = json.loads(source.read_text())
    vw = sp.Rational(record["normalized_AB_BB_spectral_product"]["20"])
    ww = sp.Rational(record["BB_spectral_square"]["20"])
    primitive = schur_complement(gram, vw, ww)
    full = sp.Matrix([
        [gram["AA_norm20"], gram["AA_AB_normalized_product20"], gram["AA_BB_product20"]],
        [gram["AA_AB_normalized_product20"], gram["AB_normalized_norm20"], vw],
        [gram["AA_BB_product20"], vw, ww],
    ])
    determinant = sp.factor(full.det())
    assert primitive > 0
    assert determinant == gram["composite_determinant"]*primitive
    return {
        **gram,
        "AB_BB_normalized_product20": vw,
        "BB_norm20": ww,
        "BB_primitive20_square": primitive,
        "full_determinant20": determinant,
    }


def extend_weight22(gram, aabb_source=HERE / "e8-aabb-result.json",
                    abbb_source=HERE / "e8-abbb-result.json"):
    record = json.loads(aabb_source.read_text())
    second = json.loads(abbb_source.read_text())
    Y, rho = sp.Rational(record["Y"]), sp.Rational(record["rho"])
    aa = rational_dictionary(record["AA_primitive_square"])
    ab = rational_dictionary(record["AB_spectral_square"])
    crossed = rational_dictionary(record["AA_BB_spectral_product"])
    composites = aaab.composite_norms(Y)
    mixed = {8: sp.Integer(1), **aaab.normalized_products(rho)}
    normalization = gram["AB_normalization_square"]

    aa_lower = {**aa, **composites, 20: gram["AA_norm20"]}
    self_poles = channel_poles(aa, 16, (8, 8), (8, 8), vacuum=True)
    raw_uu = sum(value*sp.binomial(21-h, 6) for h, value in self_poles.items())
    uu = primary_remainder(raw_uu, 22, aa_lower, (8, 8), (8, 8), vacuum=True)

    aaab_one = channel_poles(mixed, 16, (12, 8), (8, 8))
    raw_uv = sum(value*sp.binomial(17-h, 2) for h, value in aaab_one.items())
    mixed_lower = {**mixed, 20: gram["AA_AB_normalized_product20"]}
    uv = primary_remainder(raw_uv, 22, mixed_lower, (8, 8), (8, 12))

    aabb_one = channel_poles(crossed, 24, (8, 8), (12, 12), vacuum=True)
    ab_lower = {**ab, 20: gram["AB_normalized_norm20"]*normalization}
    raw21 = sum(value*(24-h) for h, value in aabb_one.items())
    ab21 = primary_remainder(raw21, 21, ab_lower, (12, 8), (12, 8))
    raw_vv = sum(value*sp.binomial(25-h, 2) for h, value in aabb_one.items())
    vv = primary_remainder(raw_vv, 22, {**ab_lower, 21: ab21}, (12, 8), (12, 8))/normalization
    vv = sp.factor(vv)
    uw = crossed[22]
    vw = sp.Rational(second["normalized_AB_BB_spectral_product"]["22"])
    ww = sp.Rational(second["BB_spectral_square"]["22"])
    matrix = sp.Matrix([[uu, uv, uw], [uv, vv, vw], [uw, vw, ww]])
    minor = sp.factor(uu*vv-uv**2)
    determinant = sp.factor(matrix.det())
    assert uu > 0 and minor > 0 and determinant > 0
    return {
        **gram,
        "AB_spectral21": ab21,
        "AA_norm22": uu,
        "AA_AB_normalized_product22": uv,
        "AB_normalized_norm22": vv,
        "AA_BB_product22": uw,
        "AB_BB_normalized_product22": vw,
        "BB_norm22": ww,
        "composite_minor22": minor,
        "full_determinant22": determinant,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=HERE / "e8-aabb-result.json")
    parser.add_argument("--abbb", type=Path, default=HERE / "e8-abbb-result.json")
    parser.add_argument("--output", type=Path, default=HERE / "e8-weight20-gram-result.json")
    args = parser.parse_args()
    result = complete_gram(composite_gram(args.source, verbose=True), args.abbb)
    print("BB primitive20 square:", result["BB_primitive20_square"], flush=True)
    print("BB primitive20 square decimal:", sp.N(result["BB_primitive20_square"], 16), flush=True)
    result = extend_weight22(result, args.source, args.abbb)
    print("AB spectral21:", result["AB_spectral21"], flush=True)
    print("Full primary22 determinant:", result["full_determinant22"], flush=True)
    args.output.write_text(json.dumps({key: str(value) for key, value in result.items()},
                                     indent=2) + "\n")
    print("Saved", args.output, flush=True)


if __name__ == "__main__":
    main()
