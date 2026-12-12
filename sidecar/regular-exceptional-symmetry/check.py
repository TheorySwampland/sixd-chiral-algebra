"""Exact sign and coefficient checks for regular E(3|6). Python 3.9+.

No Hilbert space or field theory is simulated. The program evaluates twice
the bracket in a monomial basis, so all coefficients are integers.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import product, combinations_with_replacement

AXES = range(3)
W = range(2)
ZERO = (0, 0, 0)
H, PLUS, MINUS = 3, 4, 5
# Standard sl2 action. Columns are the images of e_+ and e_-.
ACT = {H: ((1, 0), (0, -1)), PLUS: ((0, 0), (1, 0)), MINUS: ((0, 1), (0, 0))}
COMM = {(H, PLUS): (2, PLUS), (H, MINUS): (-2, MINUS), (PLUS, MINUS): (1, H)}


def mu(a, b):
    """List the coefficient and basis element for mu(u,v) in sl2."""
    if a != b:
        return -1, H
    return (2, PLUS) if a == 0 else (-2, MINUS)


def odd(i, a):
    return 6 + 2 * i + a


def eps(i, j, k):
    return (j - i) * (k - i) * (k - j) // 2


def exponent(*indices):
    return tuple(indices.count(i) for i in AXES)


def sign(x, y):
    return -1 if x[0] >= 6 and y[0] >= 6 else 1


@lru_cache(maxsize=12000)
def bracket(x, y):
    """Return the sparse terms of 2[x,y]. Use generator order V,C,Y."""
    i, a = x
    j, b = y
    if i > j:
        return tuple((t, -sign(x, y) * c) for t, c in bracket(y, x))
    total = tuple(a[k] + b[k] for k in AXES)
    terms = defaultdict(int)

    def add(generator, value, derivative=None):
        if value:
            power = total
            if derivative is not None:
                power = tuple(total[r] - int(r == derivative) for r in AXES)
                if min(power) < 0:
                    raise ArithmeticError("invalid derivative")
            terms[generator, power] += value

    if i < 3:
        add(j, 2 * b[i], i)
        if j < 3:
            add(i, -2 * a[j], j)
        elif j >= 6:
            l, u = divmod(j - 6, 2)
            add(j, -a[i], i)
            if i == l:
                for r in AXES:
                    add(odd(r, u), 2 * a[r], r)
    elif i < 6:
        if j < 6:
            if i != j:
                c, target = COMM[i, j]
                add(target, 2 * c)
        else:
            l, v = divmod(j - 6, 2)
            for u in W:
                add(odd(l, u), 2 * ACT[i][v][u])
    else:
        l, u = divmod(i - 6, 2)
        h, v = divmod(j - 6, 2)
        c, target = mu(u, v)
        for k in AXES:
            orient = eps(l, h, k)
            add(k, 2 * orient * (v - u))
            add(target, -orient * c * (b[k] - a[k]), k)
    return tuple((t, c) for t, c in terms.items() if c)


def jacobi(x, y, z):
    answer = defaultdict(int)
    for r, s, t in ((x, y, z), (y, z, x), (z, x, y)):
        for w, a in bracket(s, t):
            for target, b in bracket(r, w):
                answer[target] += sign(r, t) * a * b
    if any(answer.values()):
        raise ArithmeticError((x, y, z, dict(answer)))


def check_jets():
    # A nested first-order bidifferential expression has total order <= 2.
    # Its constant term tests all monomial triples of total degree <= 2.
    count = 0
    for degree in range(3):
        for positions in combinations_with_replacement(range(9), degree):
            powers = [exponent(*(j % 3 for j in positions if j // 3 == i)) for i in AXES]
            for kinds in product(range(12), repeat=3):
                jacobi(*zip(kinds, powers))
                count += 1
    print(f"Jacobi, ordered jet triples through total degree 2: {count}")


def check_pair(left, right, expected):
    """Compare linear combinations of monomials using the unscaled bracket."""
    diff = defaultdict(int)
    for x, a in left.items():
        for y, b in right.items():
            for z, c in bracket(x, y):
                diff[z] += a * b * c
    for z, c in expected.items():
        diff[z] -= 2 * c
    if any(diff.values()):
        raise ArithmeticError((left, right, {k: v for k, v in diff.items() if v}))


def q(i, u):
    return {(odd(i, u), ZERO): 1}


def special(j, v):
    return {(odd(i, v), exponent(k)): eps(i, j, k)
            for i, k in product(AXES, repeat=2) if eps(i, j, k)}


def check_embedding():
    for i, j, u, v in product(AXES, AXES, W, W):
        expected = defaultdict(int)
        expected[j, exponent(i)] += v - u
        if i == j:
            for k in AXES:
                expected[k, exponent(k)] -= v - u
            c, a = mu(u, v)
            expected[a, ZERO] += c
        check_pair(q(i, u), special(j, v), expected)
        quadratic = {(r, exponent(k, r)): eps(i, j, k) * (v - u)
                     for k, r in product(AXES, repeat=2) if eps(i, j, k)}
        check_pair(special(i, u), special(j, v), quadratic)
        translations = {(k, ZERO): eps(i, j, k) * (v - u) for k in AXES}
        check_pair(q(i, u), q(j, v), translations)
    print("Residual odd pairs (translation, mixed, projective): 108")


def check_transverse():
    a = q(0, 0)
    check_pair(a, {(odd(1, 1), exponent(1)): 1}, {(2, exponent(1)): 1})
    check_pair(a, {(odd(2, 1), exponent(2)): -1}, {(1, exponent(2)): 1})
    check_pair(a, {(odd(2, 1), exponent(1)): -1, (odd(1, 1), exponent(2)): -1},
               {(1, exponent(1)): 1, (2, exponent(2)): -1})
    print("Transverse sl2 primitives: 3")


def line_lift(n):
    """Twice the lift of x_1^n d/dx_1. Here mu(u_+,u_-) = -H."""
    ans = {(0, (n, 0, 0)): 2}
    if n:
        ans[H, (n - 1, 0, 0)] = -n
    return ans


def check_line():
    for m in range(8):
        check_pair(q(0, 0), line_lift(m), {})
        for n in range(8):
            expected = {} if n == m else {
                t: 2 * (n - m) * c for t, c in line_lift(m + n - 1).items()
            }
            check_pair(line_lift(m), line_lift(n), expected)
    # The projective x_1 Euler field and the lift of x_1^2 differ by a boundary.
    primitive = {(odd(1, 1), exponent(0, 2)): 1, (odd(2, 1), exponent(0, 1)): -1}
    difference = {(1, exponent(0, 1)): 1, (2, exponent(0, 2)): 1, (H, exponent(0)): 1}
    check_pair(q(0, 0), primitive, difference)
    print("Line action: 8 closed lifts, 64 brackets, 1 projective primitive")


if __name__ == "__main__":
    check_jets()
    check_embedding()
    check_transverse()
    check_line()
