# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Physical scalar Virasoro projections at A5, c=845.

Run with uv run research/sixd-ade-chiral-algebra/work/rank-five-spectrum.py.
"""

import importlib.util
from pathlib import Path

import sympy as sp


def local_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mixed_module = local_module("rank_four_mixed", "rank-four-mixed.py")
character_module = local_module("ade_character", "character.py")
C = 845


def block(h, level, left=(3, 3), right=(3, 3)):
    if h == 0 and level == 1:
        return sp.Integer(0)
    return mixed_module.block(h, level, left, right, C)


def identical_three():
    x, z = sp.symbols("x z")
    vacuum = {level: block(0, level) for level in range(2, 10)}
    singular = {0: 1, 2: vacuum[2], 3: vacuum[3], 4: vacuum[4] + x, 5: vacuum[5] + 2*x}
    correlator = 1 + sum(value*(z**(weight - 6)+(1-z)**(weight - 6)) for weight, value in singular.items())
    assert sp.cancel(correlator-z**(-6)*correlator.subs(z, 1/z)) == 0
    series = sp.expand(sp.series(z**6*correlator, z, 0, 10).removeO())
    a6 = sp.factor(series.coeff(z, 6)-vacuum[6]-x*block(4, 2))
    a8 = sp.factor(series.coeff(z, 8)-vacuum[8]-x*block(4, 4)-a6*block(6, 2))
    return a6, a8


def mixed_three(q, cutoff):
    """Reconstruct <W3(inf) Wq(1) Wq(z) W3(0)> from physical pole channels."""
    leading, second = sp.symbols(f"g{q-1} g{q+1}")
    cross_weights = list(range(4, 2*q, 2))
    crossed = {h: sp.Symbol(f"u{h}") for h in cross_weights}
    z, t = sp.symbols("z t")
    mixed_pair = (q, 3)
    principal = 0
    for h, coupling in [(q-1, leading), (q+1, second)]:
        for n in range(q+3-h):
            principal += coupling*block(h, n, mixed_pair, mixed_pair)*z**(h+n-q-3)
    for weight in range(2*q):
        value = block(0, weight, (3, 3), (q, q))
        for h, coupling in crossed.items():
            if weight >= h:
                value += coupling*block(h, weight-h, (3, 3), (q, q))
        principal += value*(1-z)**(weight-2*q)
    decay = 2*q-4
    expansion = sp.expand(sp.series(principal.subs(z, 1/t), t, 0, decay).removeO())
    equations = [expansion.coeff(t, n) for n in range(1, decay)]
    unknown = [second, *crossed.values()]
    solution = sp.solve(equations, unknown, dict=True)
    print(f"mixed 3{q} solution:", solution)
    if not solution:
        return None
    assert len(solution) == 1
    correlator = sp.factor(principal.subs(solution[0]))
    residual = sp.factor(correlator-z**(-2*q)*correlator.subs(z, 1/z))
    print(f"mixed 3{q} inversion residual:", residual)
    assert residual == 0
    series = sp.expand(sp.series(z**(q+3)*correlator, z, 0, cutoff+1).removeO())
    channels = {q-1: leading, q+1: second.subs(solution[0])}
    for h in range(q+3, cutoff+1):
        value = series.coeff(z, h)
        for old_h, old_coefficient in channels.items():
            value -= old_coefficient*block(old_h, h-old_h, mixed_pair, mixed_pair)
        channels[h] = sp.factor(value)
        print(f"mixed 3{q} primary h{h}:", channels[h])
    return leading, channels, solution[0]


def main():
    print("A5 character:", character_module.product_character(list(range(2, 7)), 10))
    print("c:", C)
    a6, a8 = identical_three()
    print("WW aggregate primary h6:", a6)
    print("WW primary h8:", a8)
    leading34, channels34, solution34 = mixed_three(4, 9)
    leading35, channels35, solution35 = mixed_three(5, 9)
    x = sp.Symbol("x")
    y = solution34[sp.Symbol("g5")].subs(leading34, x)
    z6 = solution35[sp.Symbol("g6")].subs(leading35, y)
    cross_ratio = sp.factor(2 - block(4, 2, (3, 5), (3, 3)))
    determinant = sp.factor(a6*z6-cross_ratio**2*x*y)
    roots = sp.solve(determinant, x)
    print("h6 cross coefficient / (C334 C345):", cross_ratio)
    print("h6 two-channel determinant:", determinant)
    print("primitive-six coupling zeros:", roots)
    zero34 = sp.solve(channels34[8].subs(leading34, x), x)
    zero35 = sp.solve(channels35[9].subs(leading35, y), x)
    print("mixed34 h8 zero:", zero34)
    print("mixed35 h9 zero in x:", zero35)
    assert zero34 == zero35
    assert zero34[0] in roots
    c = sp.Integer(C)
    principal_five = 768*(c+2)*(c+23)/(c*(5*c+22)*(7*c+68))
    exotic = 12*(c+2)*(c+10)**2*(5*c-4)/(c*(c+7)*(2*c-1)*(5*c+22))
    assert set(roots) == {principal_five, exotic}


if __name__ == "__main__":
    main()
