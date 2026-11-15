# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact E8 AAAE20 correlator normalized by C_AAC*C_ACE."""

import importlib.util
import json
from pathlib import Path
import time

import sympy as sp
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("e8_aaae_fast", HERE / "virasoro-block-fast.py")
fast = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fast)
C = 29768
z = sp.Symbol("z")


def block(h, level):
    return fast.block(h, level, (8, 8), (8, 20), C)


def correlator(variable=None):
    """Return <A∞ A1 A(z) E0>/(C_AAC*C_ACE)."""
    if variable is None:
        variable = z
    return (variable**2-variable+1)/(variable**14*(1-variable)**2)


def normalized_products():
    """Immediate normalized AA/AE primary products through weight 26."""
    return {
        14: sp.Integer(1),
        16: sp.Rational(263543, 216567),
        18: sp.Rational(555837510607688, 1214570996478315),
        20: sp.Rational(186088557085702855656575044,
                        1496693550107531700428120225),
        22: sp.Rational(6321289828605637363449483510571950846108211,
                        225681374678901729905524874968183281660305817),
        24: sp.Rational(10386914044997011272417784585412408824250119448687760862367,
                        1878172641346366899790249086928038623167957752985958396927829),
        26: sp.Rational(611756714744005630754091147690807252885298661857390898479112665575230171888,
                        620260059490470035885670693900338542251891065308656308451840292922307621526217),
    }


def derive_products():
    products = {14: sp.Integer(1)}
    for weight in range(16, 27, 2):
        value = sp.Integer(weight-14)
        value -= sum(coefficient*block(h, weight-h) for h, coefficient in products.items())
        products[weight] = sp.factor(value)
    for weight in range(15, 28, 2):
        residual = sum(coefficient*block(h, weight-h)
                       for h, coefficient in products.items() if h <= weight)-(weight-14)
        assert sp.factor(residual) == 0
    return products


def main():
    started = time.monotonic()
    products = derive_products()
    for h, value in normalized_products().items():
        assert products[h] == value
    print("Normalized AA/AE products:", products, flush=True)
    print("All seven odd-level Ward residuals: 0", flush=True)
    variables = {h: sp.Symbol(f"r{h}") for h in range(16, 27, 2)}
    ansatz = {14: sp.Integer(1), **variables}
    zero = {
        weight: sum(coefficient*block(h, weight-h)
                    for h, coefficient in ansatz.items() if h <= weight)
        for weight in range(14, 28)
    }
    equations = [zero[weight]-(weight-14) for weight in range(15, 28)]
    matrix, rhs = sp.linear_eq_to_matrix(equations, tuple(variables.values()))
    rank = DomainMatrix.from_Matrix(matrix).rank()
    assert rank == 6
    assert all(sp.factor(equation.subs({variables[h]: products[h] for h in variables})) == 0
               for equation in equations)
    print("Infinity constraint rank:", rank, "of six unknown products", flush=True)
    principal_parts = sum(
        zero[weight].subs({variables[h]: products[h] for h in variables})*z**(weight-28)
        for weight in range(14, 28)
    )+(1-z)**(-2)+13*(1-z)**(-1)
    function = correlator()
    assert sp.cancel(principal_parts-function) == 0
    assert sp.cancel(function-z**(-28)*function.subs(z, 1/z)) == 0
    assert sp.cancel(function-(z-1)**(-16)*function.subs(z, z/(z-1))) == 0
    print("Principal-part and both covariance residuals: 0", flush=True)
    result = {
        "central_charge": C,
        "normalized_AA_AE_product": {str(h): str(value) for h, value in products.items()},
        "normalized_correlator": "(z**2-z+1)/(z**14*(1-z)**2)",
        "infinity_constraint_rank": rank,
        "odd_level_residual": "0",
        "principal_part_residual": "0",
        "inversion_residual": "0",
        "permutation_residual": "0",
    }
    output = HERE / "e8-aaae-result.json"
    output.write_text(json.dumps(result, indent=2)+"\n")
    print("Saved", output, flush=True)
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
