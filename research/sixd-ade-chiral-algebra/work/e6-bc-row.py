# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Further E6 BC row data from exact mixed correlators."""

import importlib.util
from pathlib import Path

import sympy as sp


path = Path(__file__).with_name("e6-quantum.py")
spec = importlib.util.spec_from_file_location("e6_seed", path)
seed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)
z, t = seed.z, seed.t
block = seed.block
A2 = sp.Rational(31524506677060950728, 154582435979723211159375)
B2 = sp.Rational(22468186946883016402441, 3861595890507172669312500)
V2 = sp.Rational(413839487954005242207232, 1010469399969581975827828125)
G2 = sp.Rational(17009541216, 2315510736565)
J2 = sp.Rational(254073024, 34025503031)
GA = sp.Rational(921079542544, 752540989383625)
JB = sp.Rational(18586845953396, 2819863563694125)


def triple_b():
    r, s = sp.symbols("r s")
    function = 0
    for primary, coupling in ((6, sp.Integer(1)), (8, r), (10, s)):
        for level in range(12 - primary):
            function += coupling * block(primary, level, (6, 8), (6, 6)) * (
                z**(primary + level - 12) + (1-z)**(primary + level - 12))
    residual = sp.together(function - z**(-10) * function.subs(z, 1/z)).as_numer_denom()[0]
    equations = sp.Poly(residual, z).all_coeffs()
    solutions = sp.solve(equations, (r, s), dict=True)
    print("CBBB normalized crossing:", solutions, flush=True)
    assert len(solutions) == 1
    function = sp.factor(function.subs(solutions[0]))
    assert sp.cancel(function - z**(-10) * function.subs(z, 1/z)) == 0
    return function, solutions[0]


def bc_bc():
    r = sp.Symbol("r")
    s = (r + sp.Rational(159849491262824, 135894434245665)) * sp.Rational(91079, 64694)
    r10square = A2 * B2 * s**2 / V2
    z12, p8, p10, p12, p14 = unknown = sp.symbols("z12 p8 p10 p12 p14")
    function = 0
    for primary, coupling in ((6, B2), (8, A2 * r**2), (10, r10square), (12, z12)):
        for weight in range(primary, 14):
            function += coupling * block(primary, weight - primary, (8, 6), (8, 6)) * z**(weight - 14)
    for weight in range(16):
        value = block(0, weight, (6, 6), (8, 8)) if weight != 1 else 0
        for primary, coupling in ((6, A2 * r), (8, p8), (10, p10), (12, p12), (14, p14)):
            if weight >= primary:
                value += coupling * block(primary, weight - primary, (6, 6), (8, 8))
        function += value * (1-z)**(weight - 16)
    expansion = sp.expand(sp.series(function.subs(z, 1/t), t, 0, 8).removeO())
    equations = [expansion.coeff(t, degree) for degree in range(1, 8)]
    matrix, rhs = sp.linear_eq_to_matrix(equations, unknown)
    constraints = [sp.factor((vector.T * rhs)[0]) for vector in matrix.T.nullspace()]
    print("BCBC consistency polynomial:", constraints, flush=True)
    gcd = sp.Poly(constraints[0].as_numer_denom()[0], r)
    for expression in constraints[1:]:
        gcd = sp.gcd(gcd, sp.Poly(expression.as_numer_denom()[0], r))
    print("BCBC common polynomial:", sp.factor(gcd.as_expr()), flush=True)
    roots = sp.solve(gcd.as_expr(), r)
    print("BCBC r roots:", roots, flush=True)
    results = []
    for root in roots:
        solutions = sp.solve([eq.subs(r, root) for eq in equations], unknown, dict=True)
        assert len(solutions) == 1
        result = {r: root, **solutions[0]}
        rational = sp.factor(function.subs(result))
        residual = sp.cancel(rational - z**(-16) * rational.subs(z, 1/z))
        print("BCBC branch:", result, "inversion:", residual, flush=True)
        assert residual == 0
        results.append((rational, result))
    return results


def primitive12_projection(triple, branch):
    rational, data = branch
    r = data[sp.Symbol("r")]
    s = sp.factor((r + sp.Rational(159849491262824, 135894434245665)) * sp.Rational(91079, 64694))
    function = triple.subs(sp.Symbol("s"), s)
    bb = seed.coefficient(z**12 * function, 12)
    for h, coupling in ((6, sp.Integer(1)), (8, r), (10, s)):
        bb -= coupling * block(h, 12-h, (6, 8), (6, 6))
    bb = sp.factor(bb)
    print("BC.PBB divided by ab:", bb, flush=True)
    gram = sp.Matrix([
        [sp.Rational(126763851850866770676481874576277504, 4806506347770655483150565141803525),
         sp.Rational(179471602590146155721017080002110848, 7810572815127315160119668355430728125)],
        [sp.Rational(179471602590146155721017080002110848, 7810572815127315160119668355430728125),
         sp.Rational(5104908499006464337075055067709311835473693948044,
                     2366491193248806858723965265041839584418306640625)]])
    aa_scaled = sp.Rational(8261564173999648315575052288, 157842969573958329296483534375)
    bb_scaled = sp.factor(GA * JB / G2 * bb)
    vector = sp.Matrix([aa_scaled, bb_scaled])
    coefficients = gram.inv() * vector
    coefficients = coefficients.applyfunc(sp.factor)
    projection_norm = sp.factor(G2 / J2 * (vector.T * coefficients)[0])
    primitive_norm = sp.factor(data[sp.Symbol("z12")] - projection_norm)
    print("BC primary12 composite coefficients divided by g/j:", list(coefficients), flush=True)
    print("BC primitive12 coupling square:", primitive_norm, flush=True)
    print("CBBB s:", s, flush=True)
    assert primitive_norm > 0


if __name__ == "__main__":
    triple, _ = triple_b()
    for branch in bc_bc():
        primitive12_projection(triple, branch)
