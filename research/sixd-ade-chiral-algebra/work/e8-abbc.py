# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 ABBC reconstruction and the missing BB/AC weight-22 pairing."""

import importlib.util
import json
from pathlib import Path
import time

import sympy as s


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("blocks_e8_abbc", HERE / "virasoro-block-fast.py")
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
z = s.Symbol("z")
C = 29768


def read(name):
    return json.loads((HERE / name).read_text())


def q(value):
    return s.Rational(value)


def block(h, level, left, right):
    return blocks.block(h, level, left, right, C)


def aa_bc_projections(data):
    """Extract AA/BC primary products divided by x*y from AABC at z=1."""
    zero_primary = {int(h): q(v) for h, v in data["zero_AB_AC_spectral_product"].items()}
    zero_poles = {
        w: sum(v * block(h, w-h, (8, 12), (8, 14))
               for h, v in zero_primary.items() if h <= w)
        for w in range(8, 22)
    }
    primary = {int(h): q(v) for h, v in data["one_AA_BC_spectral_product"].items()}
    for weight in (16, 18):
        regular = sum(v * s.binomial(weight + 5 - w, weight - 16)
                      for w, v in zero_poles.items())
        regular -= sum(v * block(h, weight-h, (14, 12), (8, 8))
                       for h, v in primary.items() if h < weight)
        primary[weight] = s.factor(regular)
    return primary


def build():
    aabb = read("e8-aabb-result.json")
    abbb = read("e8-abbb-result.json")
    aaac = read("e8-aaac-result.json")
    aabd = read("e8-aabd-result.json")
    aabe = read("e8-aabe-result.json")
    aabc = read("e8-aabc-result.json")
    gram = read("e8-weight20-gram-result.json")
    api_spec = importlib.util.spec_from_file_location("aaab_e8_abbc", HERE / "e8-aaab.py")
    api = importlib.util.module_from_spec(api_spec)
    api_spec.loader.exec_module(api)
    A2, X2, Y = (q(aabb["AA_primitive_square"][str(h)]) for h in (8, 12, 14))
    rho = q(aabb["rho"])
    rab = api.normalized_products(rho)
    rac = {int(h): q(v) for h, v in aaac["normalized_products"].items()}
    norms = api.composite_norms(Y)
    t = {int(h): q(v) for h, v in aabb["AA_BB_spectral_product"].items()}
    e2 = q(aabb["AB_primitive18_square"])
    rcc = q(aaac["C_ACC_over_a"])
    vbcc = q(aabc["parameters"]["vBC"])
    td = q(aabd["parameters"]["t"])
    wbc = q(aabd["parameters"]["wBC"])
    q12d = q(aabd["one_AA_BD_spectral_product"]["12"])
    kbc = aa_bc_projections(aabc)
    G = s.Matrix([
        [q(gram["AA_norm20"]), q(gram["AA_AB_normalized_product20"])],
        [q(gram["AA_AB_normalized_product20"]), q(gram["AB_normalized_norm20"])],
    ])
    bb = s.Matrix([q(gram["AA_BB_product20"]), q(gram["AB_BB_normalized_product20"])])
    ac = s.Matrix([rac[20], q(aabc["parameters"]["s20"]) / A2])
    composite20 = s.factor((bb.T * G.inv() * ac)[0])
    primitive20 = q(aabe["tE"]) * q(aabe["BBE_square"]) / A2
    svars = {h: s.Symbol(f"s{h}") for h in range(20, 26)}
    t22 = s.Symbol("t22")
    zero_primary = {
        8: X2 * rab[14] / Y,
        12: rab[12] * t[14] / Y,
        14: X2 * rab[14] * vbcc / Y,
        16: X2 * kbc[16] * rab[16] / norms[16],
        18: X2 * kbc[18] * rho / norms[18] + e2 * wbc / Y,
        **svars,
    }
    one_primary = {
        8: rab[12],
        12: t[12] * rab[14] / Y,
        14: t[14] * rcc / Y,
        16: t[16] * rac[16] / norms[16],
        18: t[18] * rac[18] / norms[18] + e2 * q12d * td / Y,
        20: composite20 + primitive20,
        22: t22,
    }
    zero = {
        w: sum(v * block(h, w-h, (12, 8), (12, 14))
               for h, v in zero_primary.items() if h <= w)
        for w in range(8, 26)
    }
    one = {
        w: sum(v * block(h, w-h, (14, 8), (12, 12))
               for h, v in one_primary.items() if h <= w)
        for w in range(8, 24)
    }
    equations = []
    for power in range(1, 12):
        value = zero.get(26-power, 0)
        value += sum((-1)**(24-w) * s.binomial(power-1, 23-w) * v
                     for w, v in one.items() if 24-w <= power)
        equations.append(s.expand(value))
    unknowns = tuple(svars.values()) + (t22,)
    matrix, rhs = s.linear_eq_to_matrix(equations, unknowns)
    rank = matrix.rank()
    solution = s.solve(equations, unknowns, dict=True)
    print("ABBC rank:", rank, "unknowns:", len(unknowns), flush=True)
    assert len(solution) == 1 and all(v in solution[0] for v in unknowns)
    solution = solution[0]
    assert all(s.cancel(e.subs(solution)) == 0 for e in equations)
    function = sum(v * z**(w-26) for w, v in zero.items())
    function += sum(v * (1-z)**(w-24) for w, v in one.items())
    function = s.factor(function.subs(solution))
    residual = s.cancel(function-z**(-30)*function.subs(z, 1/z))
    assert residual == 0
    print("Full ABBC inversion residual: 0", flush=True)
    print("BB/AC primary22 product divided by a*y:", solution[t22], flush=True)
    result = {
        "central_charge": C,
        "normalization": "<A(infinity) B(1) B(z) C(0)>/(a*y)",
        "AA_BC_normalized_product": {str(h): str(v) for h, v in kbc.items()},
        "zero_AB_BC_spectral_product": {
            str(h): str(s.factor(s.sympify(v).subs(solution))) for h, v in zero_primary.items()
        },
        "one_AC_BB_spectral_product": {
            str(h): str(s.factor(s.sympify(v).subs(solution))) for h, v in one_primary.items()
        },
        "BB_AC_normalized_product22": str(solution[t22]),
        "composite20_contribution": str(composite20),
        "primitive20_contribution": str(primitive20),
        "constraint_rank": rank,
        "infinity_residuals": "0",
        "middle_B_inversion_residual": "0",
        "normalized_correlator": str(function),
    }
    (HERE / "e8-abbc-result.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    started = time.monotonic()
    build()
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)
