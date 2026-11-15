# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Project the unit-normalized spin-three four-point function at c=484.

Run with uv run research/sixd-ade-chiral-algebra/work/rank-four-gram.py.
Only Virasoro commutators, Ward coefficients, and the singular WW OPE enter.
"""

from functools import lru_cache

import sympy as sp


def partition(total, cap=None, minimum=1):
    if total == 0:
        return [()]
    cap = min(total, cap or total)
    return [
        (first,) + tail
        for first in range(cap, minimum - 1, -1)
        for tail in partition(total - first, first, minimum)
    ]


def virasoro_block_coefficient(central_charge, internal_weight, level, external_weight=3):
    c = sp.Integer(central_charge)
    h = sp.Integer(internal_weight)
    external = sp.Integer(external_weight)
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
    def inner(left, right):
        if not left:
            return sp.Integer(not right)
        return sum(
            coefficient * inner(left[1:], target)
            for target, coefficient in act(left[0], right).items()
        )

    gram = sp.Matrix([[inner(left, right) for right in basis] for left in basis])
    assert gram == gram.T
    ward = sp.Matrix([
        sp.prod(h + (part - 1) * external + sum(word[index + 1:]) for index, part in enumerate(word))
        for word in basis
    ])
    return sp.factor((ward.T * gram.inv() * ward)[0])


def main():
    c = sp.Integer(484)
    x, z = sp.symbols("x z")
    vacuum = {level: virasoro_block_coefficient(c, 0, level) for level in range(2, 9)}
    assert vacuum[2] == vacuum[3] == 18 / c
    assert vacuum[4] == sp.Rational(81, 5) / c + sp.Rational(4608, 5) / (c * (5 * c + 22))
    assert vacuum[5] == 2 * vacuum[4] - 18 / c
    singular = {0: 1, 2: vacuum[2], 3: vacuum[3], 4: vacuum[4] + x, 5: vacuum[5] + 2 * x}
    correlator = 1 + sum(value * (z**(weight - 6) + (1 - z)**(weight - 6)) for weight, value in singular.items())
    assert sp.cancel(correlator - z**(-6) * correlator.subs(z, 1 / z)) == 0
    series = sp.expand(sp.series(z**6 * correlator, z, 0, 9).removeO())
    primary6 = sp.factor(series.coeff(z, 6) - vacuum[6] - x * virasoro_block_coefficient(c, 4, 2))
    primary8 = sp.factor(series.coeff(z, 8) - vacuum[8] - x * virasoro_block_coefficient(c, 4, 4) - primary6 * virasoro_block_coefficient(c, 6, 2))
    print("c =", c)
    print("a6 =", primary6)
    print("a8 =", primary8)
    print("a8 constant =", primary8.subs(x, 0))
    print("a8 slope =", sp.diff(primary8, x))
    assert primary8.subs(x, 0) > 0 and sp.diff(primary8, x) > 0


if __name__ == "__main__":
    main()
