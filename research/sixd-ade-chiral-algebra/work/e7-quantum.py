# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""E7 sextic seed crossing and the zero sextic-octic coupling branch."""

import importlib.util
from itertools import combinations
from pathlib import Path

import sympy as sp


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("virasoro_block_e7", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
C = 9583
z, t = sp.symbols("z t")


def block(h, level, left=(6, 6), right=(6, 6)):
    return blocks.block(h, level, left, right, C)


def self_correlator():
    a2, x2, y2 = sp.symbols("a2 x2 y2")
    poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 12):
        poles[weight] = block(0, weight)
        for primary, coupling in ((6, a2), (8, x2), (10, y2)):
            if weight >= primary:
                poles[weight] += coupling * block(primary, weight - primary)
    function = 1 + sum(value * (z ** (weight - 12) + (1 - z) ** (weight - 12))
                       for weight, value in poles.items())
    numerator = sp.together(function - z ** (-12) * function.subs(z, 1 / z)).as_numer_denom()[0]
    equations = sp.Poly(numerator, z).all_coeffs()
    solution = sp.solve(equations, (a2, x2, y2), dict=True)
    print("6666 crossing:", solution, flush=True)
    assert len(solution) == 1
    function = sp.factor(function.subs(solution[0]))
    assert sp.cancel(function - z ** (-12) * function.subs(z, 1 / z)) == 0
    return function, solution[0]


def zero_branch_mixed():
    u2, w2, p6, p10, p12, p14 = sp.symbols("u2 w2 p6 p10 p12 p14")
    function = 0
    for weight in range(8, 14):
        coefficient = u2 * block(8, weight - 8, (8, 6), (8, 6))
        if weight >= 12:
            coefficient += w2 * block(12, weight - 12, (8, 6), (8, 6))
        function += coefficient * z ** (weight - 14)
    for weight in range(16):
        coefficient = block(0, weight, (6, 6), (8, 8)) if weight != 1 else 0
        for primary, coupling in ((6, p6), (10, p10), (12, p12), (14, p14)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (6, 6), (8, 8))
        function += coefficient * (1 - z) ** (weight - 16)
    expansion = sp.expand(sp.series(function.subs(z, 1 / t), t, 0, 10).removeO())
    equations = [expansion.coeff(t, n) for n in range(1, 10)]
    solution = sp.solve(equations, (u2, w2, p6, p10, p12, p14), dict=True)
    print("x=0 mixed crossing:", solution, flush=True)
    variables = (u2, w2, p6, p10, p12, p14)
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    augmented = matrix.row_join(rhs)
    prime = 1000003
    residues = augmented.applyfunc(lambda value: int(sp.numer(value)) *
                                  pow(int(sp.denom(value)), -1, prime) % prime)
    for rows in combinations(range(9), 7):
        minor = residues[list(rows), :]
        determinant = int(minor.det()) % prime
        if determinant:
            print("inconsistent augmented minor row powers:", tuple(n + 1 for n in rows), flush=True)
            print("augmented minor modulo", prime, ":", minor.tolist(), flush=True)
            print("nonzero augmented determinant:", determinant, flush=True)
            break
    else:
        raise AssertionError("No modular inconsistency certificate")
    assert solution == []
    if len(solution) == 1:
        function = sp.factor(function.subs(solution[0]))
        residual = sp.cancel(function - z ** (-16) * function.subs(z, 1 / z))
        print("mixed inversion residual:", residual, flush=True)
        assert residual == 0
    return solution


def zero_branch_three_one():
    candidate = z ** -2 + 4 * z ** -1 + (1 - z) ** -2 + 4 / (1 - z)
    residual = sp.factor(candidate - z ** -10 * candidate.subs(z, 1 / z))
    print("x=0 AAAB residual divided by y*v:", residual, flush=True)
    assert residual != 0
    assert residual.subs(z, 2) == -sp.Rational(99, 128)


def general_mixed():
    x2, v2 = sp.symbols("x2 v2")
    u2, w2, p6, p8, p10, p12, p14 = variables = sp.symbols("u2 w2 p6 p8 p10 p12 p14")
    function = 0
    for weight in range(6, 14):
        coefficient = 0
        for primary, coupling in ((6, x2), (8, u2), (10, v2), (12, w2)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (8, 6), (8, 6))
        function += coefficient * z ** (weight - 14)
    for weight in range(16):
        coefficient = block(0, weight, (6, 6), (8, 8)) if weight != 1 else 0
        for primary, coupling in ((6, p6), (8, p8), (10, p10), (12, p12), (14, p14)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (6, 6), (8, 8))
        function += coefficient * (1 - z) ** (weight - 16)
    expansion = sp.expand(sp.series(function.subs(z, 1 / t), t, 0, 8).removeO())
    solutions = sp.solve([expansion.coeff(t, n) for n in range(1, 8)], variables, dict=True)
    print("general 6688 crossing:", solutions, flush=True)
    assert len(solutions) == 1
    solved = sp.factor(function.subs(solutions[0]))
    residual = sp.cancel(solved - z ** -16 * solved.subs(z, 1 / z))
    print("general mixed inversion residual:", residual, flush=True)
    assert residual == 0
    return solutions[0]


def general_three_one():
    r, s, q = sp.symbols("r s q")
    function = 0
    for weight in range(6, 12):
        coefficient = 0
        for primary, coupling in ((6, r), (8, s), (10, q)):
            if weight >= primary:
                coefficient += coupling * block(primary, weight - primary, (6, 8), (6, 6))
        function += coefficient * (z ** (weight - 12) + (1 - z) ** (weight - 12))
    numerator = sp.together(function - z ** -10 * function.subs(z, 1 / z)).as_numer_denom()[0]
    solution = sp.solve(sp.Poly(numerator, z).all_coeffs(), q, dict=True)
    print("6668 crossing:", solution, flush=True)
    assert len(solution) == 1
    return solution[0][q]


def coupling_curve(mixed, three_one):
    X, V = sp.symbols("x2 v2")
    U = mixed[sp.Symbol("u2")]
    P = mixed[sp.Symbol("p6")]
    zero_solution = sp.solve((U, P), (X, V), dict=True)
    print("u=0 candidates:", zero_solution, flush=True)
    assert len(zero_solution) == 1
    print("u=0 candidate sign:", zero_solution[0][X] > 0, zero_solution[0][V] > 0, flush=True)
    r, s = sp.symbols("r s")
    alpha, beta = three_one.coeff(r), three_one.coeff(s)
    ax = sp.Rational(95186726974400, 604692900635729)
    ay = sp.Rational(19006934300, 55356220497)
    a0 = sp.Rational(1076044622523216113178984000, 2745805149620258838999485395069)
    curve = sp.factor(V * (P ** 2 + U * (ax * X - a0))
                      - ay * X * (alpha ** 2 * P ** 2 + beta ** 2 * U ** 2 + 2 * alpha * beta * P * U))
    numerator = sp.Poly(sp.together(curve).as_numer_denom()[0], X, V)
    print("coupling curve total degree, monomial count:", numerator.total_degree(), len(numerator.terms()), flush=True)
    print("coupling curve factor:", sp.factor(numerator.as_expr()), flush=True)


if __name__ == "__main__":
    self_correlator()
    zero_branch_three_one()
    zero_branch_mixed()
    mixed = general_mixed()
    three_one = general_three_one()
    coupling_curve(mixed, three_one)
