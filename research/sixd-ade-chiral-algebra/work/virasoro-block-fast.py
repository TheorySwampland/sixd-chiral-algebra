# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""Exact Virasoro Ward blocks with cached FLINT rational linear solves.

The public block(h, level, left, right, c) interface agrees with
rank-four-mixed.py. It returns a SymPy Rational. Each descendant Gram
matrix is constructed once per (h, level, c), and each right Ward vector
is solved once. No explicit Gram inverse is formed.
"""

import argparse
from functools import lru_cache
import importlib.util
from math import prod
from pathlib import Path
import time

from flint import fmpq, fmpq_mat
import sympy as sp


@lru_cache(None)
def _partition(total, cap, minimum):
    if total == 0:
        return ((),)
    return tuple(
        (first,) + tail
        for first in range(min(total, cap), minimum - 1, -1)
        for tail in _partition(total - first, first, minimum)
    )


def partition(total, cap=None, minimum=1):
    """Return the same descending partition basis as the established routine."""
    return list(_partition(int(total), int(cap or total), int(minimum)))


def _rational(value):
    value = sp.Rational(value)
    return fmpq(int(value.p), int(value.q))


def _sympy(value):
    return sp.Rational(int(value.numerator), int(value.denominator))


@lru_cache(maxsize=128)
def _shapovalov(h, level, c):
    """Return (basis, Gram matrix, construction seconds)."""
    started = time.monotonic()
    h, c = sp.Rational(h), sp.Rational(c)
    level = int(level)
    if level < 0:
        raise ValueError("The descendant level must be nonnegative")
    words = _partition(level, level, 2 if h == 0 else 1)
    integral = h.q == 1 and c.q == 1 and int(c) % 2 == 0
    weight = int(h) if integral else _rational(h)
    charge = int(c) if integral else _rational(c)

    @lru_cache(None)
    def act(mode, word):
        if mode < 0:
            return (((-mode,) + word, 1),)
        if mode == 0:
            return ((word, weight + sum(word)),)
        if not word:
            return ()
        first, tail = word[0], word[1:]
        result = {}

        def add(target, coefficient):
            result[target] = result.get(target, 0) + coefficient

        for target, coefficient in act(mode, tail):
            add((first,) + target, coefficient)
        for target, coefficient in act(mode - first, tail):
            add(target, (mode + first) * coefficient)
        if mode == first:
            if integral:
                central = charge * mode * (mode**2 - 1) // 12
            else:
                central = charge * mode * (mode**2 - 1) / 12
            add(tail, central)
        return tuple((target, coefficient) for target, coefficient in result.items() if coefficient)

    @lru_cache(None)
    def inner(left, right):
        if not left:
            return int(not right)
        return sum(
            coefficient * inner(left[1:], target)
            for target, coefficient in act(left[0], right)
        )

    size = len(words)
    entries = [0] * (size * size)
    for row, left in enumerate(words):
        for col in range(row + 1):
            value = inner(left, words[col])
            entries[row * size + col] = value
            entries[col * size + row] = value
    matrix = fmpq_mat(size, size, entries)
    # The recursion caches are local and are released after construction.
    return words, matrix, time.monotonic() - started


def _ward(h, words, pair):
    h = _rational(h)
    first, second = map(_rational, pair)
    return tuple(
        prod(
            h + part * first - second + sum(word[index + 1:])
            for index, part in enumerate(word)
        )
        for word in words
    )


@lru_cache(maxsize=256)
def _solved(h, level, right, c):
    words, gram, _ = _shapovalov(h, level, c)
    if not words:
        return ()
    ward = _ward(h, words, right)
    rhs = fmpq_mat(len(words), 1, ward)
    solution = gram.solve(rhs, algorithm="dixon")
    return tuple(solution[index, 0] for index in range(len(words)))


@lru_cache(maxsize=2048)
def block(h, level, left=(4, 3), right=(4, 3), c=484):
    """Exact coefficient rho(left)^T Gram^-1 rho(right)."""
    h, c = sp.Rational(h), sp.Rational(c)
    left, right = tuple(map(sp.Rational, left)), tuple(map(sp.Rational, right))
    words, _, _ = _shapovalov(h, int(level), c)
    if not words:
        return sp.Integer(0)
    left_vector = _ward(h, words, left)
    solution = _solved(h, int(level), right, c)
    return _sympy(sum(a * b for a, b in zip(left_vector, solution)))


def gram_info(h, level, c):
    words, _, seconds = _shapovalov(sp.Rational(h), int(level), sp.Rational(c))
    return {"dimension": len(words), "construction_seconds": seconds}


def clear_cache():
    block.cache_clear()
    _solved.cache_clear()
    _shapovalov.cache_clear()


def _reference_check():
    path = Path(__file__).with_name("rank-four-mixed.py")
    spec = importlib.util.spec_from_file_location("reference_virasoro_block", path)
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    checks = [
        (0, 8, (8, 8), (12, 12), 29768),
        (8, 6, (12, 8), (12, 8), 29768),
        (12, 5, (8, 8), (8, 12), 29768),
        (0, 9, (6, 6), (10, 10), 9583),
        (6, 6, (10, 6), (10, 6), 9583),
    ]
    for args in checks:
        actual = block(*args)
        expected = reference.block(*args)
        if actual != expected:
            raise ArithmeticError(("Reference mismatch", args, actual, expected))
        print("Exact reference match:", args, flush=True)


def _benchmark(h, level, left, right, c):
    started = time.monotonic()
    result = block(h, level, left, right, c)
    elapsed = time.monotonic() - started
    words, gram, built = _shapovalov(sp.Rational(h), level, sp.Rational(c))
    rhs = fmpq_mat(len(words), 1, _ward(h, words, right))
    solution = fmpq_mat(len(words), 1, _solved(sp.Rational(h), level, tuple(map(sp.Rational, right)),
                                              sp.Rational(c)))
    if gram * solution != rhs:
        raise ArithmeticError("Exact matrix-solve residual is nonzero")
    print("Benchmark:", {"h": h, "level": level, "c": c, "dimension": len(words),
                         "gram_seconds": round(built, 6), "total_seconds": round(elapsed, 6),
                         "numerator_digits": len(str(result.p)),
                         "denominator_digits": len(str(result.q)),
                         "solve_residual": 0}, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--level", type=int, default=23)
    parser.add_argument("--central", type=int, default=29768)
    args = parser.parse_args()
    if args.check:
        _reference_check()
    print("Starting benchmark", flush=True)
    _benchmark(0, args.level, (8, 8), (12, 12), args.central)


if __name__ == "__main__":
    main()
