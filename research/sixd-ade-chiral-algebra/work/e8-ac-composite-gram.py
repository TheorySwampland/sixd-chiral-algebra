# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Basis-resolved E8 AC projections at weights twenty and twenty-two."""

import argparse
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def read(filename):
    return json.loads((HERE / filename).read_text())


def rational(value):
    return sp.Rational(value)


def matrix_rows(matrix):
    return [[str(value) for value in matrix.row(i)] for i in range(matrix.rows)]


def projection20():
    base = read("e8-aabb-result.json")
    gram = read("e8-weight20-gram-result.json")
    aaac = read("e8-aaac-result.json")
    aabc = read("e8-aabc-result.json")
    aabe = read("e8-aabe-result.json")
    a2 = rational(base["AA_primitive_square"]["8"])
    y2 = rational(base["AA_primitive_square"]["14"])
    composite = sp.Matrix([
        [rational(gram["AA_norm20"]), rational(gram["AA_AB_normalized_product20"])],
        [rational(gram["AA_AB_normalized_product20"]), rational(gram["AB_normalized_norm20"])],
    ])
    pairings = sp.Matrix([
        rational(aaac["normalized_products"]["20"]),
        rational(aabc["parameters"]["s20"])/a2,
    ])
    coordinates = (composite.inv()*pairings).applyfunc(sp.factor)
    assert composite*coordinates == pairings
    norm = sp.factor((pairings.T*coordinates)[0])
    physical_norm = sp.factor(a2*y2*norm)
    expected = rational(aabc["derived"]["AC_composite20_square"])
    assert physical_norm == expected
    primitive_square = rational(aabe["ACE_square"])
    return {
        "normalization_square": a2*y2,
        "composite20_gram": composite,
        "AC20_normalized_composite_pairings": pairings,
        "AC20_normalized_composite_coordinates": coordinates,
        "AC20_normalized_composite_norm": norm,
        "AC20_composite_square": physical_norm,
        "AC20_primitive_square": primitive_square,
        "AC20_full_spectral_square": sp.factor(physical_norm+primitive_square),
    }


def gram22(acca_source):
    base = read("e8-aabb-result.json")
    gram = read("e8-weight20-gram-result.json")
    aabc = read("e8-aabc-result.json")
    acca = json.loads(acca_source.read_text())
    a2 = rational(base["AA_primitive_square"]["8"])
    y2 = rational(base["AA_primitive_square"]["14"])
    r22 = rational(aabc["derived"]["regular22_AA_AC_normalized_product"])
    s22 = rational(aabc["derived"]["regular22_AB_AC_normalized_product"])/a2
    n22 = rational(acca["AC_spectral_square"]["22"])/(a2*y2)
    matrix = sp.Matrix([
        [rational(gram["AA_norm22"]), rational(gram["AA_AB_normalized_product22"]), r22],
        [rational(gram["AA_AB_normalized_product22"]), rational(gram["AB_normalized_norm22"]), s22],
        [r22, s22, n22],
    ])
    first = matrix[0, 0]
    second = sp.factor(matrix[:2, :2].det())
    determinant = sp.factor(matrix.det())
    assert first > 0 and second > 0 and determinant > 0
    projected_coordinates = (matrix[:2, :2].inv()*matrix[:2, 2]).applyfunc(sp.factor)
    residual_norm = sp.factor(n22-(matrix[2, :2]*projected_coordinates)[0])
    assert determinant == second*residual_norm
    return {
        "primary22_gram_in_AA_AB_AC_basis": matrix,
        "primary22_first_minor": first,
        "primary22_second_minor": second,
        "primary22_determinant": determinant,
        "AC22_projection_coordinates_on_AA_AB": projected_coordinates,
        "AC22_orthogonal_normalized_square": residual_norm,
        "AC22_orthogonal_physical_square": sp.factor(a2*y2*residual_norm),
        "BB22_known_pairings_in_this_basis": [
            rational(gram["AA_BB_product22"]),
            rational(gram["AB_BB_normalized_product22"]),
        ],
    }


def resolve_bb22(result, abbc_source):
    record = json.loads(abbc_source.read_text())
    old = read("e8-weight20-gram-result.json")
    third = rational(record["BB_AC_normalized_product22"])
    pairings = sp.Matrix([*result["BB22_known_pairings_in_this_basis"], third])
    gram = result["primary22_gram_in_AA_AB_AC_basis"]
    coordinates = (gram.inv()*pairings).applyfunc(sp.factor)
    assert gram*coordinates == pairings
    norm = sp.factor((pairings.T*coordinates)[0])
    expected = rational(old["BB_norm22"])
    if norm != expected:
        raise ArithmeticError(("BB22 full norm mismatch", sp.factor(norm-expected)))
    return {
        "BB22_all_pairings_in_AA_AB_AC_basis": pairings,
        "BB22_coordinates_in_AA_AB_AC_basis": coordinates,
        "BB22_norm_from_coordinates": norm,
        "BB22_norm_residual": sp.Integer(0),
    }


def serializable(value):
    if isinstance(value, sp.MatrixBase):
        return matrix_rows(value)
    if isinstance(value, list):
        return [str(v) for v in value]
    return str(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--acca", type=Path, default=HERE / "e8-acca-result.json")
    parser.add_argument("--abbc", type=Path, default=HERE / "e8-abbc-result.json")
    parser.add_argument("--output", type=Path, default=HERE / "e8-ac-composite-gram-result.json")
    args = parser.parse_args()
    result = projection20()
    print("AC20 composite coordinates:", list(result["AC20_normalized_composite_coordinates"]), flush=True)
    print("AC20 composite square:", result["AC20_composite_square"], flush=True)
    if args.acca.exists():
        full = gram22(args.acca)
        result.update(full)
        print("Primary22 determinant:", full["primary22_determinant"], flush=True)
        acca = json.loads(args.acca.read_text())
        assert result["AC20_full_spectral_square"] == rational(acca["AC_spectral_square"]["20"])
        print("AC20 full spectral consistency: 0", flush=True)
        if args.abbc.exists():
            result.update(resolve_bb22(result, args.abbc))
            print("BB22 coordinates:", list(result["BB22_coordinates_in_AA_AB_AC_basis"]), flush=True)
            print("BB22 full norm consistency: 0", flush=True)
    else:
        print("ACCA input not present; only weight20 coordinate data saved.", flush=True)
    output = {key: serializable(value) for key, value in result.items()}
    output["basis20"] = ["AA_primary20", "AB_primary20/(a*x)"]
    output["resolved_vector20"] = "composite projection of AC_primary20/(a*y)"
    output["basis22"] = ["AA_primary22", "AB_primary22/(a*x)", "AC_primary22/(a*y)"]
    output["BB22_resolution"] = (
        "Complete, using the oriented BB-AC product from ABBC."
        if "BB22_coordinates_in_AA_AB_AC_basis" in result
        else "Requires the oriented BB-AC primary22 pairing; two known pairings do not fix its signed coordinate."
    )
    args.output.write_text(json.dumps(output, indent=2)+"\n")
    print("Saved", args.output, flush=True)


if __name__ == "__main__":
    main()
