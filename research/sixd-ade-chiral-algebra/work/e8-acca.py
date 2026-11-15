# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Complete E8 AC spectral row and reconstruct the ACCA correlator."""

import importlib.util
import json
from pathlib import Path
import time

import sympy as sp
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent
C = 29768
Z = sp.Symbol("z")


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_acca_fast", "virasoro-block-fast.py")
aaab = module("e8_acca_aaab", "e8-aaab.py")


def record(filename):
    return json.loads((HERE / filename).read_text())


def rational_map(values):
    return {int(h): sp.Rational(v) for h, v in values.items()}


def block(h, level, left, right):
    return fast.block(h, level, left, right, C)


def fixed_data():
    aabb = record("e8-aabb-result.json")
    aaac = record("e8-aaac-result.json")
    aabd = record("e8-aabd-result.json")
    aabe = record("e8-aabe-result.json")
    aabc = record("e8-aabc-result.json")
    sq = rational_map(aabb["AA_primitive_square"])
    rac = rational_map(aaac["normalized_products"])
    norms = aaab.composite_norms(sq[14])
    acd2 = sp.Rational(aabd["coupling_square"]["ACD"])
    ace2 = sp.Rational(aabe["ACE_square"])
    composite20 = sp.Rational(aabc["derived"]["AC_composite20_square"])
    ac = {
        8: sq[14],
        12: sp.Rational(aabb["AB_spectral_square"]["14"]),
        14: sq[8]*rac[14]**2,
        16: sq[8]*sq[14]*rac[16]**2/norms[16],
        18: sq[8]*sq[14]*rac[18]**2/norms[18]+acd2,
        20: composite20+ace2,
        21: sp.Rational(aabc["derived"]["AC_odd21_square"]),
    }
    crossed = {
        8: sq[8]*rac[14],
        12: sq[12]*sp.Rational(aabc["parameters"]["vBC"]),
        **{h: sp.Symbol(f"t{h}") for h in (14, 16, 18, 20, 22, 24, 26)},
    }
    return sq, {h: sp.factor(v) for h, v in ac.items()}, crossed


def build_correlator():
    sq, ac, crossed = fixed_data()
    zero, one = {}, {}
    for weight in range(8, 22):
        zero[weight] = sum(
            value*block(h, weight-h, (14, 8), (14, 8))
            for h, value in ac.items() if h <= weight
        )
    for weight in range(28):
        value = block(0, weight, (8, 8), (14, 14)) if weight != 1 else 0
        for h, coefficient in crossed.items():
            if h <= weight:
                value += coefficient*block(h, weight-h, (8, 8), (14, 14))
        one[weight] = value
        print("ACCA crossed pole weight", weight, flush=True)
    equations = []
    for power in range(1, 14):
        value = zero.get(22-power, 0)
        value += sum(
            (-1)**(28-weight)*sp.binomial(power-1, 27-weight)*coefficient
            for weight, coefficient in one.items() if 28-weight <= power
        )
        equations.append(sp.expand(value))
    variables = tuple(crossed[h] for h in (14, 16, 18, 20, 22, 24, 26))
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    rank = DomainMatrix.from_Matrix(matrix).rank()
    print("ACCA rank:", rank, "unknowns:", len(variables), flush=True)
    solutions = sp.solve(equations, variables, dict=True)
    assert len(solutions) == 1
    solution = solutions[0]
    assert all(variable in solution for variable in variables)
    assert all(sp.cancel(equation.subs(solution)) == 0 for equation in equations)
    fixed_crossed = {h: sp.factor(value.subs(solution)) for h, value in crossed.items()}
    function = sum(value*Z**(weight-22) for weight, value in zero.items())
    function += sum(value*(1-Z)**(weight-28) for weight, value in one.items())
    function = sp.factor(function.subs(solution))
    assert sp.cancel(function-Z**(-28)*function.subs(Z, 1/Z)) == 0
    print("Full ACCA inversion residual: 0", flush=True)
    # At the first regular zero-channel weight22, only the one-channel
    # principal parts contribute to the constant Taylor coefficient.
    primary22 = sum(one.values()).subs(solution)
    primary22 -= sum(
        value*block(h, 22-h, (14, 8), (14, 8))
        for h, value in ac.items()
    )
    ac[22] = sp.factor(primary22)
    return function, ac, fixed_crossed, rank


def main():
    started = time.monotonic()
    function, ac, crossed, rank = build_correlator()
    result = {
        "central_charge": C,
        "normalization": "H=<A8(infinity) C14(1) C14(z) A8(0)>",
        "AC_spectral_square": {str(h): str(value) for h, value in ac.items()},
        "AA_CC_spectral_product": {str(h): str(value) for h, value in crossed.items()},
        "normalized_correlator": str(function),
        "constraint_rank": rank,
        "infinity_residuals": ["0"]*13,
        "inversion_residual": "0",
    }
    output = HERE / "e8-acca-result.json"
    output.write_text(json.dumps(result, indent=2)+"\n")
    print("AC regular primary22 norm:", ac[22], flush=True)
    print("AC regular primary22 norm (decimal):", sp.N(ac[22], 16), flush=True)
    print("Saved", output, flush=True)
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
