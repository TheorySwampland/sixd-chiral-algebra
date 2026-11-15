# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Fix the E8 weight-twenty resonance with an exact AABE correlator."""

import importlib.util
import json
from pathlib import Path
import time

import sympy as sp
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_aabe_fast", "virasoro-block-fast.py")
aaab = module("e8_aabe_aaab", "e8-aaab.py")
aaae = module("e8_aabe_aaae", "e8-aaae.py")
C = 29768
Z = sp.Symbol("z")


def block(h, level, left, right):
    return fast.block(h, level, left, right, C)


def main():
    started = time.monotonic()
    aabb = json.loads((HERE / "e8-aabb-result.json").read_text())
    gram = json.loads((HERE / "e8-weight20-gram-result.json").read_text())
    squares = {int(h): sp.Rational(v) for h, v in aabb["AA_primitive_square"].items()}
    y, a2, x2 = squares[14], squares[8], squares[12]
    rho = sp.Rational(aabb["rho"])
    g2 = sp.Rational(gram["BB_primitive20_square"])
    e2 = sp.Rational(aabb["AB_primitive18_square"])
    r_ab = aaab.normalized_products(rho)
    r_ae = aaae.normalized_products()
    norms = aaab.composite_norms(y)
    t, vd, vbc = sp.symbols("tE vD vBC")
    zero_primary = {
        14: r_ab[14]*t,
        16: y*t*r_ab[16]*r_ae[16]/norms[16],
        18: vd+y*t*rho*r_ae[18]/norms[18],
    }
    one_primary = {12: sp.Integer(1), 14: vbc}
    zero, one = {}, {}
    for weight in range(14, 20):
        zero[weight] = sum(
            value*block(h, weight-h, (8, 20), (8, 12))
            for h, value in zero_primary.items() if h <= weight
        )
    for weight in range(12, 16):
        one[weight] = sum(
            value*block(h, weight-h, (12, 20), (8, 8))
            for h, value in one_primary.items() if h <= weight
        )
    function = sum(value*Z**(weight-20) for weight, value in zero.items())
    function += sum(value*(1-Z)**(weight-16) for weight, value in one.items())
    residual = sp.together(function-Z**(-8)*function.subs(Z, 1/Z)).as_numer_denom()[0]
    equations = sp.Poly(residual, Z).all_coeffs()
    # The infinity channel AE begins at C14, giving O(z^-2).
    equations.append(zero[19]-one[15])
    variables = (t, vd, vbc)
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    print("AABE rank:", DomainMatrix.from_Matrix(matrix).rank(), flush=True)
    solutions = sp.solve(equations, variables, dict=True)
    assert len(solutions) == 1
    solution = solutions[0]
    assert all(variable in solution for variable in variables)
    function = sp.factor(function.subs(solution))
    assert sp.cancel(function-Z**(-8)*function.subs(Z, 1/Z)) == 0
    assert sp.cancel((zero[19]-one[15]).subs(solution)) == 0
    print("AABE full inversion residual: 0", flush=True)
    print("AABE forbidden infinity coefficient: 0", flush=True)
    values = {str(variable): sp.factor(solution[variable]) for variable in variables}
    ace2 = sp.factor(values["tE"]**2*y*g2/a2)
    ade2 = sp.factor(values["vD"]**2*x2*g2/e2)
    bce2 = sp.factor(values["vBC"]**2*x2*g2/y)
    result = {
        **{key: str(value) for key, value in values.items()},
        "ACE_square": str(ace2),
        "ADE_square": str(ade2),
        "BCE_square": str(bce2),
        "ACE_over_BBE_square": str(sp.factor(ace2/g2)),
        "BBE_square": str(g2),
        "AB_D18_square": str(e2),
        "inversion_residual": "0",
        "infinity_coefficient": "0",
    }
    output = HERE / "e8-aabe-result.json"
    output.write_text(json.dumps(result, indent=2)+"\n")
    print("Resonance ratios:", values, flush=True)
    print("ACE square:", ace2, flush=True)
    print("ACE square (decimal):", sp.N(ace2, 16), flush=True)
    print("ADE square:", ade2, flush=True)
    print("BCE square:", bce2, flush=True)
    print("Saved", output, flush=True)
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
