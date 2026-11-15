# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Finite PBW mode engine for Linshaw's recursively normalized W(c,lambda).

Basis words are right-nested a_{(-d-1)} products, ordered by (spin,d).
Thus a one-letter (spin,d) is ∂^d W^spin / d!.
The induction is Linshaw 1710.02275v5, equations (5.19)--(5.27)
and the exact pole-zero system from (5.10), (5.13), and (5.18).
"""

import argparse
from functools import cache
from math import factorial
from pathlib import Path
import pickle
import time

import sympy as s


LAM = s.Symbol("lam")
ZERO = ()
VAC = (((), s.Integer(1)),)


def state(items):
    d = {}
    for word, coefficient in items:
        d[word] = d.get(word, 0) + coefficient
    return tuple(sorted((w, s.expand(c)) for w, c in d.items() if s.expand(c) != 0))


def add(*values):
    return state(item for value in values for item in value)


def scale(value, coefficient):
    return state((w, coefficient * c) for w, c in value)


def gen(spin):
    return ((((spin, 0),), s.Integer(1)),)


def wt(word):
    return sum(j + d for j, d in word)


@cache
def basis(weight, parity=None, minimum=(2, 0)):
    if weight == 0:
        return ((),) if parity in (None, 0) else ()
    result = []
    for j in range(2, weight + 1):
        for d in range(weight - j + 1):
            key = (j, d)
            if key < minimum:
                continue
            next_parity = None if parity is None else (parity - j) % 2
            for tail in basis(weight - j - d, next_parity, key):
                result.append((key,) + tail)
    return tuple(result)


class MissingOPE(Exception):
    pass


class VOA:
    def __init__(self, central):
        self.c = s.sympify(central)
        self.data = {}
        self._seed()

    def clear(self):
        self.ope.cache_clear()
        self.act_word.cache_clear()
        self.word_mode.cache_clear()
        self.derivative_word.cache_clear()

    def put(self, i, j, k, value):
        assert i <= j
        self.data[i, j, k] = value
        self.clear()

    def deriv(self, value, order=1):
        for _ in range(order):
            value = add(*(scale(self.derivative_word(w), c) for w, c in value))
        return value

    @cache
    def derivative_word(self, word):
        if not word:
            return ZERO
        (j, d), tail = word[0], word[1:]
        return add(
            scale(self.act(j, -d - 2, state([(tail, 1)])), d + 1),
            self.act(j, -d - 1, self.derivative_word(tail)),
        )

    @cache
    def ope(self, i, j, k):
        if k < 0:
            raise ValueError("Use modes for negative products")
        if k >= i + j or i + j - k - 1 == 1:
            return ZERO
        if i <= j:
            try:
                return self.data[i, j, k]
            except KeyError as error:
                raise MissingOPE((i, j, k)) from error
        return add(
            *(
                scale(
                    self.deriv(self.ope(j, i, k + r), r),
                    s.Rational((-1) ** (k + r + 1), factorial(r)),
                )
                for r in range(i + j - k)
            )
        )

    def act(self, i, mode, value):
        return add(*(scale(self.act_word(i, mode, w), c) for w, c in value))

    @cache
    def act_word(self, i, mode, word):
        target_weight = i + wt(word) - mode - 1
        if target_weight < 0:
            return ZERO
        if not word:
            return ZERO if mode >= 0 else state([(((i, -mode - 1),), 1)])
        (j, d), tail = word[0], word[1:]
        if mode >= 0 and not tail:
            return add(*(
                scale(self.deriv(self.ope(i, j, mode - r), d - r),
                      s.binomial(mode, r) / factorial(d - r))
                for r in range(min(mode, d) + 1)
            ))
        if mode < 0 and (i, -mode - 1) <= (j, d):
            return state([(((i, -mode - 1),) + word, 1)])
        answer = self.act(j, -d - 1, self.act_word(i, mode, tail))
        limit = min(mode, i + j - 1) if mode >= 0 else i + j - 1
        for k in range(limit + 1):
            coefficient = s.binomial(mode, k)
            if coefficient:
                answer = add(
                    answer,
                    scale(
                        self.mode(self.ope(i, j, k), mode - d - 1 - k, state([(tail, 1)])),
                        coefficient,
                    ),
                )
        return answer

    def mode(self, value, mode, target):
        return add(
            *(
                scale(self.word_mode(w, mode, v), c * d)
                for w, c in value
                for v, d in target
            )
        )

    @cache
    def word_mode(self, word, mode, target):
        if not word:
            return state([(target, 1)]) if mode == -1 else ZERO
        if wt(word) + wt(target) - mode - 1 < 0:
            return ZERO
        (i, d), tail = word[0], word[1:]
        if not tail:
            return scale(self.act_word(i, mode - d, target), (-1) ** d * s.binomial(mode, d))
        p = -d - 1
        answer = ZERO
        first_limit = wt(tail) + wt(target) - mode - 1
        second_limit = i + wt(target) - 1
        for r in range(max(first_limit, second_limit) + 1):
            coefficient = (-1) ** r * s.binomial(p, r)
            if r <= first_limit:
                answer = add(
                    answer,
                    scale(self.act(i, p - r, self.word_mode(tail, mode + r, target)), coefficient),
                )
            if r <= second_limit:
                inner = self.act_word(i, r, target)
                answer = add(
                    answer,
                    scale(
                        self.mode(state([(tail, 1)]), mode + p - r, inner),
                        (1 if p % 2 else -1) * coefficient,
                    ),
                )
        return answer

    def normal(self, left, right):
        return self.mode(left, -1, right)

    def _seed(self):
        c, l = self.c, LAM
        for total in range(4, 8):
            for i in range(2, total // 2 + 1):
                j = total - i
                for k in range(total):
                    self.data[i, j, k] = ZERO
        self.put(2, 2, 3, scale(VAC, c / 2))
        self.put(2, 2, 1, scale(gen(2), 2))
        self.put(2, 2, 0, self.deriv(gen(2)))
        self.put(2, 3, 1, scale(gen(3), 3))
        self.put(2, 3, 0, self.deriv(gen(3)))
        self.put(3, 3, 5, scale(VAC, c / 3))
        self.put(3, 3, 3, scale(gen(2), 2))
        self.put(3, 3, 2, self.deriv(gen(2)))
        self.put(3, 3, 1, gen(4))
        self.put(3, 3, 0, add(scale(self.deriv(gen(4)), s.Rational(1, 2)),
                              scale(self.deriv(gen(2), 3), -s.Rational(1, 12))))
        self.put(2, 4, 5, scale(VAC, 3 * c))
        self.put(2, 4, 3, scale(gen(2), 10))
        self.put(2, 4, 2, scale(self.deriv(gen(2)), 3))
        self.put(2, 4, 1, scale(gen(4), 4))
        self.put(2, 4, 0, self.deriv(gen(4)))
        self.put(2, 5, 3, scale(gen(3), 185 - 80 * l * (c + 2)))
        self.put(2, 5, 2, scale(self.deriv(gen(3)), 55 - 16 * l * (c + 2)))
        self.put(2, 5, 1, scale(gen(5), 5))
        self.put(2, 5, 0, self.deriv(gen(5)))
        self.put(3, 4, 3, scale(gen(3), 31 - 16 * l * (c + 2)))
        self.put(3, 4, 2, scale(self.deriv(gen(3)), s.Rational(8, 3) * (5 - 2 * l * (c + 2))))
        self.put(3, 4, 1, gen(5))
        self.put(3, 4, 0, add(
            scale(self.deriv(gen(5)), s.Rational(2, 5)),
            scale(self.normal(gen(2), self.deriv(gen(3))), s.Rational(32, 5) * l),
            scale(self.normal(self.deriv(gen(2)), gen(3)), -s.Rational(48, 5) * l),
            scale(self.deriv(gen(3), 3), s.Rational(2, 15) * (-5 + 2 * l * (c - 1))),
        ))

    def solve_one(self, i, j, k, equation):
        self.put(i, j, k, ZERO)
        residual = equation()
        words = basis(i + j - k - 1, (i + j) % 2)
        if not words:
            if residual:
                raise ArithmeticError(("empty ansatz residual", i, j, k, residual))
            return
        probe = state([(words[0], 1)])
        self.put(i, j, k, probe)
        delta = add(equation(), scale(residual, -1))
        if len(delta) != 1 or delta[0][0] != words[0]:
            raise ArithmeticError(("non-scalar equation", i, j, k, delta))
        coefficient = delta[0][1]
        self.put(i, j, k, scale(residual, -1 / coefficient))

    def jacobi_526(self, total, k):
        j = total - 4
        first, second = self.ope(j, 3, 1), self.ope(j, 3, 0)
        return add(
            self.act(j, 1, self.ope(3, 3, k)),
            scale(self.act(3, k, first), -1),
            scale(self.mode(first, k, gen(3)), -1),
            scale(self.mode(second, k + 1, gen(3)), -1),
        )

    def jacobi_527(self, total, i, k):
        j = total - i - 1
        return add(
            self.act(3, k, self.ope(i, j, 1)),
            scale(self.act(i, 1, self.ope(3, j, k)), -1),
            *(
                scale(self.mode(self.ope(3, i, r), k + 1 - r, gen(j)), -s.binomial(k, r))
                for r in range(k + 1)
            ),
        )

    def extend(self, total):
        started = time.monotonic()
        for k in range(total - 1, 1, -1):
            self.solve_one(3, total - 3, k, lambda: self.jacobi_526(total, k))
            self.put(2, total - 2, k, add(
                self.act(3, 1, self.ope(2, total - 3, k)),
                scale(self.ope(3, total - 3, k), 2 * k - 1),
            ))
            for i in range(3, total // 2):
                self.solve_one(i + 1, total - i - 1, k,
                               lambda i=i: self.jacobi_527(total, i, k))
        self.put(2, total - 2, 1, scale(gen(total - 2), total - 2))
        self.put(2, total - 2, 0, self.deriv(gen(total - 2)))
        self.put(3, total - 3, 1, gen(total - 2))
        self.solve_one(4, total - 4, 1, lambda: self.jacobi_526(total, 1))
        for i in range(4, total // 2):
            self.solve_one(i + 1, total - i - 1, 1,
                           lambda i=i: self.jacobi_527(total, i, 1))
        self._pole_zero(total)
        print(f"Completed pair-weight {total}: {time.monotonic()-started:.2f}s", flush=True)

    def remainder_zero(self, i, j):
        lead = ((i + j - 2, 1),)
        value = self.ope(i, j, 0)
        coefficient = dict(value).get(lead, 0)
        return add(value, scale(self.deriv(gen(i + j - 2)), -coefficient)), coefficient

    def _pole_zero(self, total):
        m = s.Integer(total)
        b = 2 / (m - 3)
        beta = 12 / ((m - 3) * (m - 4))
        gamma = 2 / (m - 4)
        a = 4 / (m - 4)
        d = self.deriv(gen(total - 2))
        D34, _ = self.remainder_zero(3, 4)
        D3m4, _ = self.remainder_zero(3, total - 4)
        D4m5, _ = self.remainder_zero(4, total - 5)
        D3m5, _ = self.remainder_zero(3, total - 5)
        C4m5 = add(self.ope(4, total - 5, 1), scale(gen(total - 3), -a))
        common = self.mode(D34, 1, gen(total - 5))
        K = [
            add(scale(d, b), self.act(3, 1, D3m4)),
            add(scale(d, beta), self.act(3, 1, D4m5), scale(common, -1)),
            add(common, scale(self.deriv(self.ope(4, total - 4, 1)), gamma),
                self.act(4, 1, D3m5), scale(self.act(3, 0, C4m5), -1)),
        ]
        matrix = s.Matrix([
            [(m - 5) / (m - 3), s.Rational(1, 2), 0],
            [-beta, 1, s.Rational(3, 5)],
            [a, -gamma, s.Rational(2, 5)],
        ])
        inverse = matrix.inv()
        X = [add(*(scale(K[j], inverse[i, j]) for j in range(3))) for i in range(3)]
        self.put(3, total - 3, 0, X[0])
        self.put(4, total - 4, 0, X[1])
        if total >= 10:
            self.put(5, total - 5, 0, X[2])
        else:
            difference = add(X[2], scale(self.ope(5, total - 5, 0), -1))
            if difference:
                raise ArithmeticError(("pole-zero reverse consistency", total, difference))
        for i in range(6, total // 2 + 1):
            Dold, beta_i = self.remainder_zero(i - 1, total - i)
            D3, _ = self.remainder_zero(3, i - 1)
            value = scale(add(
                scale(X[0], beta_i), scale(self.ope(i - 1, total - i + 1, 0), -1),
                scale(d, beta_i), self.act(3, 1, Dold),
                scale(self.mode(D3, 1, gen(total - i)), -1),
            ), s.Rational(i, i - 2))
            self.put(i, total - i, 0, value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--central", default="2023")
    parser.add_argument("--pair-weight", default=8, type=int)
    parser.add_argument("--save", type=Path)
    args = parser.parse_args()
    algebra = VOA(s.sympify(args.central))
    for total in range(8, args.pair_weight + 1):
        algebra.extend(total)
    print("W4_(1) W4:", algebra.ope(4, 4, 1))
    if args.save:
        args.save.write_bytes(pickle.dumps({"central": algebra.c, "ope": algebra.data}))
        print("Saved", args.save)


if __name__ == "__main__":
    main()
