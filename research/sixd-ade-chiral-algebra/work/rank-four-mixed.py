# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Mixed physical spin-three/spin-four four-point reconstruction at c=484.

Run with uv run research/sixd-ade-chiral-algebra/work/rank-four-mixed.py.
No principal W-algebra OPE is supplied to the calculation.
"""

from functools import lru_cache
import sympy as sp


def partition(total, cap=None, minimum=1):
    if total == 0:
        return [()]
    return [(i,) + tail for i in range(min(total, cap or total), minimum - 1, -1)
            for tail in partition(total - i, i, minimum)]


@lru_cache(None)
def block(h, level, left=(4, 3), right=(4, 3), c=484):
    h, c = sp.Integer(h), sp.Integer(c)
    basis = partition(level, minimum=2 if h == 0 else 1)

    @lru_cache(None)
    def act(mode, word):
        if mode < 0:
            return {(-mode,) + word: sp.Integer(1)}
        if mode == 0:
            return {word: h + sum(word)}
        if not word:
            return {}
        first, *tail = word
        tail = tuple(tail)
        result = {}
        def add(target, coefficient):
            result[target] = result.get(target, 0) + coefficient
        for target, coefficient in act(mode, tail).items():
            add((first,) + target, coefficient)
        for target, coefficient in act(mode - first, tail).items():
            add(target, (mode + first) * coefficient)
        if mode == first:
            add(tail, c * mode * (mode**2 - 1) / 12)
        return {target: coefficient for target, coefficient in result.items() if coefficient != 0}

    @lru_cache(None)
    def inner(a, b):
        if not a:
            return sp.Integer(not b)
        return sum(value * inner(a[1:], target) for target, value in act(a[0], b).items())

    gram = sp.Matrix([[inner(a, b) for b in basis] for a in basis])
    assert gram == gram.T
    def ward(pair):
        return sp.Matrix([sp.prod(h + part * pair[0] - pair[1] + sum(word[index + 1:])
                                  for index, part in enumerate(word)) for word in basis])
    return sp.factor((ward(left).T * gram.inv() * ward(right))[0])


def main():
    z, t = sp.symbols("z t")
    x, y, u, v = sp.symbols("x y u v")
    mixed = {3: x, 4: x * block(3, 1), 5: x * block(3, 2) + y,
             6: x * block(3, 3) + y * block(5, 1)}
    crossed = {0: 1, 1: 0}
    for weight in range(2, 8):
        crossed[weight] = block(0, weight, (3, 3), (4, 4))
        if weight >= 4:
            crossed[weight] += u * block(4, weight - 4, (3, 3), (4, 4))
        if weight >= 6:
            crossed[weight] += v * block(6, weight - 6, (3, 3), (4, 4))
    correlator = sum(value * z**(weight - 7) for weight, value in mixed.items())
    correlator += sum(value * (1 - z)**(weight - 8) for weight, value in crossed.items())
    at_infinity = sp.expand(sp.series(correlator.subs(z, 1/t), t, 0, 4).removeO())
    equations = [at_infinity.coeff(t, power) for power in range(1, 4)]
    solution = sp.solve(equations, (y, u, v), dict=True)
    print("infinity solution:", solution)
    assert len(solution) == 1
    correlator = sp.factor(correlator.subs(solution[0]))
    crossing = sp.factor(correlator - z**(-8) * correlator.subs(z, 1/z))
    print("inversion residual:", crossing)
    print("remaining unknown:", correlator.free_symbols - {x, z})
    assert crossing == 0
    assert correlator.free_symbols == {x, z}
    series = sp.expand(sp.series(z**7 * correlator, z, 0, 9).removeO())
    coefficient7 = sp.factor(series.coeff(z, 7) - x * block(3, 4) - y * block(5, 2))
    coefficient8 = sp.factor(series.coeff(z, 8) - x * block(3, 5) - y * block(5, 3)
                             - coefficient7 * block(7, 1))
    coefficient7 = sp.factor(coefficient7.subs(solution[0]))
    coefficient8 = sp.factor(coefficient8.subs(solution[0]))
    print("a7:", coefficient7)
    print("a8:", coefficient8)
    root = sp.solve(coefficient8, x)
    print("zero locus:", root)
    c = sp.Integer(484)
    exotic = 12 * (c + 2) * (c + 10)**2 * (5*c - 4) / (c*(c + 7)*(2*c - 1)*(5*c + 22))
    assert root == [exotic]


if __name__ == "__main__":
    main()
