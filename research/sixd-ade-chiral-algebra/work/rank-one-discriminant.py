# /// script
# dependencies = ["sympy"]
# ///
"""Exact differential-operator check of the localized Virasoro primitive."""

import sympy as s

t = s.symbols("t0:10")
a, b, kappa, lam, mu = s.symbols("a b kappa lambda mu")


def total_derivative(expr, order=1):
    for _ in range(order):
        expr = s.expand(sum(s.diff(expr, t[j]) * t[j + 1] for j in range(len(t) - 1)))
    return expr


def add(*operators):
    powers = set().union(*(operator.keys() for operator in operators))
    return {j: s.factor(sum(operator.get(j, 0) for operator in operators)) for j in powers}


def compose(left, right):
    result = {}
    for i, f in left.items():
        for j, g in right.items():
            for r in range(i + 1):
                power = i + j - r
                result[power] = result.get(power, 0) + f * s.binomial(i, r) * total_derivative(g, r)
    return {j: s.factor(f) for j, f in result.items()}


def adjoint(operator):
    result = {}
    for i, f in operator.items():
        for r in range(i + 1):
            result[i - r] = result.get(i - r, 0) + (-1) ** i * s.binomial(i, r) * total_derivative(f, r)
    return {j: s.factor(f) for j, f in result.items()}


def frechet(expr):
    return {j: s.diff(expr, t[j]) for j in range(len(t)) if expr.has(t[j])}


def equal(left, right):
    for j in set(left) | set(right):
        assert s.simplify(left.get(j, 0) - right.get(j, 0)) == 0


H = {1: 2 * t[0], 0: t[1]}
F = a * t[2] / t[0] + b * t[1] ** 2 / t[0] ** 2
dF = frechet(F)
delta = add(
    compose(dF, H),
    compose(H, adjoint(dF)),
    {1: -2 * F, 0: -total_derivative(F)},
)
metric_correction = 4 * t[2] / t[0] - 5 * t[1] ** 2 / t[0] ** 2
equal(delta, {
    3: 4 * a,
    1: -2 * (a + b) * metric_correction,
    0: -(a + b) * total_derivative(metric_correction),
})
equal({j: value.subs({a: kappa / 4, b: -kappa / 4}) for j, value in delta.items()}, {3: kappa})

jacobi = (lam + 2 * mu) * lam**3 - (mu + 2 * lam) * mu**3 - (lam - mu) * (lam + mu) ** 3
assert s.expand(jacobi) == 0

# General order-two vector field: leading coefficients force the primitive.
aa = s.Function("aa")(t[0])
bb = s.Function("bb")(t[0])
general_F = aa * t[2] + bb * t[1] ** 2
general_delta = add(
    compose(frechet(general_F), H),
    compose(H, adjoint(frechet(general_F))),
    {1: -2 * general_F, 0: -total_derivative(general_F)},
)
assert s.simplify(general_delta[3] - 4 * t[0] * aa) == 0
assert s.simplify(general_delta[2] - 6 * t[1] * (aa + t[0] * s.diff(aa, t[0]))) == 0
coefficient_t2 = s.expand(general_delta[1]).coeff(t[2])
forced = coefficient_t2.subs(aa, kappa / (4 * t[0])).doit()
assert s.simplify(forced.subs(bb, -kappa / (4 * t[0] ** 2))) == 0

# On t=x^2/2, reuse jet variables as x,x',... .
G = kappa / 2 * (t[2] / t[0] ** 2 - t[1] ** 2 / t[0] ** 3)
cover_delta = add(compose(frechet(G), {1: 1}), compose({1: 1}, adjoint(frechet(G))))
pulled_back = compose(compose({0: 1 / t[0]}, {3: kappa}), {0: 1 / t[0]})
equal(cover_delta, pulled_back)
assert s.simplify(G.xreplace({jet: -jet for jet in t}) + G) == 0

print("Localized primitive, central Jacobi, order-two uniqueness, and reflection-cover checks passed.")
print("Primitive: F=(kappa/4)*(t''/t-(t')^2/t^2).")
print("Cover lift: G=(kappa/2)*(x''/x^2-(x')^2/x^3).")
