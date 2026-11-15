# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""E8 AABB rational crossing after the AAAB mixed reconstruction."""

import importlib.util
from pathlib import Path
import pickle
import time
import json

import sympy as sp
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


fast = module("e8_fast", "virasoro-block-fast.py")
aaab = module("e8_aaab", "e8-aaab.py")
aaab.blocks = fast
C = 29768
Y, RHO, Z = sp.symbols("Y rho z")


def block(h, level, left, right):
    return fast.block(h, level, left, right, C)


def primitive_polynomial(value):
    numerator = sp.cancel(value).as_numer_denom()[0]
    return sp.Poly(numerator, RHO, Y).clear_denoms()[1].primitive()[1].as_expr()


def build():
    svars = {h: sp.Symbol(f"s{h}") for h in (8, 12, 14, 16, 18)}
    tvars = {h: sp.Symbol(f"t{h}") for h in (8, 12, 14, 16, 18, 20, 22)}
    zero = {}
    one = {}
    for weight in range(8, 20):
        zero[weight] = sum(
            coefficient * block(h, weight-h, (12, 8), (12, 8))
            for h, coefficient in svars.items() if h <= weight
        )
    for weight in range(24):
        value = block(0, weight, (8, 8), (12, 12)) if weight != 1 else 0
        for h, coefficient in tvars.items():
            if h <= weight:
                value += coefficient * block(h, weight-h, (8, 8), (12, 12))
        one[weight] = value
    equations = []
    for power in range(1, 12):
        value = zero.get(20-power, 0)
        value += sum(
            (-1)**(24-weight) * sp.binomial(power-1, 23-weight) * coefficient
            for weight, coefficient in one.items() if 24-weight <= power
        )
        equations.append(sp.expand(value))
    return svars, tvars, zero, one, equations


def main():
    started = time.monotonic()
    svars, tvars, zero, one, equations = build()
    variables = tuple(svars.values()) + tuple(tvars.values())
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    print("AABB infinity rank:", DomainMatrix.from_Matrix(matrix).rank(),
          "variables:", len(variables), flush=True)
    unknowns = (svars[18],) + tuple(tvars[h] for h in (12, 14, 16, 18, 20, 22))
    unknown_matrix, rest = sp.linear_eq_to_matrix(equations, unknowns)
    pivots = DomainMatrix.from_Matrix(unknown_matrix.T).to_field().rref()[1]
    print("Linear unknown rank:", len(pivots), "of", len(unknowns), flush=True)

    squares = aaab.self_squares(Y)
    products = aaab.normalized_products(RHO)
    norms = aaab.composite_norms(Y)
    substitutions = {
        svars[8]: squares[12],
        svars[12]: squares[8] * products[12]**2,
        svars[14]: squares[8] * squares[12] * products[14]**2 / Y,
        svars[16]: squares[8] * squares[12] * products[16]**2 / norms[16],
        tvars[8]: squares[8] * products[12],
    }
    left_kernel = unknown_matrix.T.nullspace()
    constraints = [
        primitive_polynomial((vector.T * rest)[0].subs(substitutions))
        for vector in left_kernel
    ]
    constraints = [p for p in constraints if p != 0]
    print("Remaining nonzero constraints:", len(constraints), flush=True)
    for i, polynomial in enumerate(constraints):
        poly = sp.Poly(polynomial, RHO, Y)
        print("Constraint", i, "bidegree", (poly.degree(RHO), poly.degree(Y)),
              "terms", len(poly.terms()), flush=True)
    record = {
        "equations": equations, "variables": variables, "unknowns": unknowns,
        "substitutions": substitutions, "constraints": constraints,
        "zero": zero, "one": one, "squares": squares, "products": products, "norms": norms,
    }
    Path("/tmp/e8-aabb.pkl").write_bytes(pickle.dumps(record))
    if constraints:
        groebner = sp.groebner(constraints, RHO, Y, order="lex")
        print("Groebner basis size:", len(groebner.polys), flush=True)
        for i, polynomial in enumerate(groebner.polys):
            poly = polynomial.as_expr()
            if sp.degree(poly, RHO) <= 1:
                print("Groebner", i, sp.factor(poly), flush=True)
            else:
                print("Groebner", i, "bidegree",
                      (sp.degree(poly, RHO), sp.degree(poly, Y)), flush=True)
        record["groebner"] = [p.as_expr() for p in groebner.polys]
        Path("/tmp/e8-aabb.pkl").write_bytes(pickle.dumps(record))
        eliminants = [p.as_expr() for p in groebner.polys if not p.as_expr().has(RHO)]
        candidates = [v for v in sp.solve(sp.gcd_list(eliminants), Y)
                      if v.is_real and v > 0]
        physical = []
        for value_y in candidates:
            rho_equations = [sp.factor(p.subs(Y, value_y)) for p in record["groebner"]]
            rho_equations = [p for p in rho_equations if p != 0]
            for value_rho in sp.solve(sp.gcd_list(rho_equations), RHO):
                point = {Y: value_y, RHO: value_rho}
                if all(sp.cancel(p.subs(point)) == 0 for p in constraints):
                    physical.append(point)
        assert len(physical) == 1
        point = physical[0]
        print("Unique physical point:", point, flush=True)
        known = {variable: sp.factor(value.subs(point))
                 for variable, value in substitutions.items()}
        selected = list(pivots)
        left = unknown_matrix[selected, :]
        right = rest[selected, :].subs(known)
        dm = DomainMatrix.from_Matrix(left)
        bm = DomainMatrix.from_Matrix(right).convert_to(dm.domain)
        num, den = dm.solve_den(bm)
        solution = [sp.cancel(value / dm.domain.to_sympy(den)) for value in num.to_Matrix()]
        values = {**known, **dict(zip(unknowns, solution))}
        assert all(sp.cancel(equation.subs(values)) == 0 for equation in equations)
        function = sum(value * Z**(weight-20) for weight, value in zero.items())
        function += sum(value * (1-Z)**(weight-24) for weight, value in one.items())
        function = sp.factor(function.subs(values))
        inversion = sp.cancel(function - Z**(-24) * function.subs(Z, 1/Z))
        assert inversion == 0
        print("Full AABB inversion residual: 0", flush=True)
        aa_squares = {h: sp.factor(value.subs(point)) for h, value in squares.items()}
        q18_square = sp.factor((squares[8] * squares[12] * RHO**2 / norms[18]).subs(point))
        d18_square = sp.factor(values[svars[18]] - q18_square)
        assert d18_square > 0
        print("AA primitive squares:", aa_squares, flush=True)
        print("AB primitive18 square:", d18_square, flush=True)
        print("AB primitive18 square (decimal):", sp.N(d18_square, 16), flush=True)
        result = {
            "Y": str(point[Y]), "rho": str(point[RHO]),
            "AA_primitive_square": {str(h): str(v) for h, v in aa_squares.items()},
            "AB_spectral_square": {str(h): str(values[v]) for h, v in svars.items()},
            "AB_composite18_square": str(q18_square),
            "AB_primitive18_square": str(d18_square),
            "AA_BB_spectral_product": {str(h): str(values[v]) for h, v in tvars.items()},
            "inversion_residual": "0",
        }
        (HERE / "e8-aabb-result.json").write_text(json.dumps(result, indent=2) + "\n")
        record.update({"physical_point": point, "values": values, "correlator": function,
                       "primitive18_square": d18_square})
        Path("/tmp/e8-aabb.pkl").write_bytes(pickle.dumps(record))
    print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)


if __name__ == "__main__":
    main()
