# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 ABBB and BBBB reconstruction from the fixed AA/AB data."""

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


fast = module("virasoro_fast_e8_abbb", "virasoro-block-fast.py")
aaab = module("e8_aaab_for_abbb", "e8-aaab.py")
C = 29768
Z = sp.Symbol("z")


def block(h, level, left, right):
    return fast.block(h, level, left, right, C)


def fixed_data():
    record = json.loads((HERE / "e8-aabb-result.json").read_text())
    y = sp.Rational(record["Y"])
    rho = sp.Rational(record["rho"])
    squares = {int(h): sp.Rational(v) for h, v in record["AA_primitive_square"].items()}
    crossed = {int(h): sp.Rational(v) for h, v in record["AA_BB_spectral_product"].items()}
    ab_squares = {int(h): sp.Rational(v) for h, v in record["AB_spectral_square"].items()}
    primitive18 = sp.Rational(record["AB_primitive18_square"])
    return record, y, rho, squares, crossed, ab_squares, primitive18


def abbb(squares, crossed, rho):
    products = aaab.normalized_products(rho)
    norms = aaab.composite_norms(squares[14])
    k = {
        8: products[12],
        12: products[12]*crossed[12]/squares[12],
        14: products[14]*crossed[14]/squares[14],
        16: products[16]*crossed[16]/norms[16],
        18: sp.Symbol("k18"),
        20: sp.Symbol("k20"),
        22: sp.Symbol("k22"),
    }
    zero, one = {}, {}
    for weight in range(8, 20):
        zero[weight] = sum(
            value*block(h, weight-h, (12, 12), (12, 8))
            for h, value in k.items() if h <= weight
        )
    for weight in range(8, 24):
        one[weight] = sum(
            value*block(h, weight-h, (8, 12), (12, 12))
            for h, value in k.items() if h <= weight
        )
    equations = []
    for power in range(1, 8):
        value = zero.get(20-power, 0)
        value += sum(
            (-1)**(24-weight)*sp.binomial(power-1, 23-weight)*coefficient
            for weight, coefficient in one.items() if 24-weight <= power
        )
        equations.append(sp.expand(value))
    variables = tuple(k[h] for h in (18, 20, 22))
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    print("ABBB unknown rank:", DomainMatrix.from_Matrix(matrix).rank(), flush=True)
    solutions = sp.solve(equations, variables, dict=True)
    assert len(solutions) == 1
    solution = solutions[0]
    values = {h: sp.factor(value.subs(solution)) for h, value in k.items()}
    function = sum(value*Z**(weight-20) for weight, value in zero.items())
    function += sum(value*(1-Z)**(weight-24) for weight, value in one.items())
    function = sp.factor(function.subs(solution))
    assert sp.cancel(function-Z**(-20)*function.subs(Z, 1/Z)) == 0
    assert sp.cancel(function-(Z-1)**(-24)*function.subs(Z, Z/(Z-1))) == 0
    print("ABBB full inversion and permutation residuals: 0", flush=True)
    return values, function


def bbbb(squares, crossed, rho, primitive_ab18, mixed):
    norms = aaab.composite_norms(squares[14])
    q18 = crossed[18]**2/norms[18]
    normalized_d18 = sp.factor(mixed[18]-rho*crossed[18]/norms[18])
    d18 = sp.factor(squares[8]*squares[12]*normalized_d18**2/primitive_ab18)
    spectral = {
        8: crossed[8]**2/squares[8],
        12: crossed[12]**2/squares[12],
        14: crossed[14]**2/squares[14],
        16: crossed[16]**2/norms[16],
        18: q18+d18,
        20: sp.Symbol("b20"),
        22: sp.Symbol("b22"),
    }
    poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 24):
        value = block(0, weight, (12, 12), (12, 12))
        for h, coefficient in spectral.items():
            if h <= weight:
                value += coefficient*block(h, weight-h, (12, 12), (12, 12))
        poles[weight] = value
        print("BBBB pole weight", weight, flush=True)
    equations = []
    for power in range(1, 24):
        value = poles.get(24-power, 0)-poles[power]
        value += sum(
            (-1)**(24-weight)*sp.binomial(power-1, 23-weight)*coefficient
            for weight, coefficient in poles.items() if 24-weight <= power
        )
        equations.append(sp.expand(value))
    variables = tuple(spectral[h] for h in (20, 22))
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    print("BBBB unknown rank:", DomainMatrix.from_Matrix(matrix).rank(), flush=True)
    solutions = sp.solve(equations, variables, dict=True)
    assert len(solutions) == 1
    solution = solutions[0]
    values = {h: sp.factor(value.subs(solution)) for h, value in spectral.items()}
    function = 1+sum(
        value*(Z**(weight-24)+(1-Z)**(weight-24))
        for weight, value in poles.items()
    )
    function = sp.factor(function.subs(solution))
    assert sp.cancel(function-Z**(-24)*function.subs(Z, 1/Z)) == 0
    print("BBBB full inversion residual: 0", flush=True)
    print("BB primitive18 square:", d18, flush=True)
    return values, function, sp.factor(q18), d18, normalized_d18


def main():
    started = time.monotonic()
    record, y, rho, squares, crossed, ab_squares, primitive_ab18 = fixed_data()
    mixed, _ = abbb(squares, crossed, rho)
    values, _, q18, d18, normalized_d18 = bbbb(
        squares, crossed, rho, primitive_ab18, mixed
    )
    assert values[8] == ab_squares[12]
    result = {
        "Y": str(y),
        "rho": str(rho),
        "normalized_AB_BB_spectral_product": {str(h): str(v) for h, v in mixed.items()},
        "normalized_AB_BB_primitive18_product": str(normalized_d18),
        "BB_composite18_square": str(q18),
        "BB_primitive18_square": str(d18),
        "BB_spectral_square": {str(h): str(v) for h, v in values.items()},
        "ABBB_inversion_residual": "0",
        "ABBB_permutation_residual": "0",
        "BBBB_inversion_residual": "0",
    }
    output = HERE / "e8-abbb-result.json"
    output.write_text(json.dumps(result, indent=2)+"\n")
    print("Saved", output, flush=True)
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
