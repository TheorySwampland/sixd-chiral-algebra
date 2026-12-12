"""Exact checks for Sections 5–7 and Appendix A. Python 3.9+ standard library.

The checks concern finite Lie-algebra and exterior-algebra identities. They do not model a physical
theory, implement the PBW quotient, or test any analytic or Ward assumption.
Run from this directory with uv run --no-project python -B ward.py.
"""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product

if not __debug__:
    raise RuntimeError("Please use Python without -O for these assertion checks.")


def plus(*terms):
    """Add sparse arrays with arbitrary hashable keys."""
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value}


def times(c, term):
    return {key: c * value for key, value in term.items() if c * value}


def unit(i, j):
    return {(i, j): 1}


def multiply(a, b):
    return plus(*({(i, j): x * y} for (i, k), x in a.items()
                  for (l, j), y in b.items() if k == l))


def bracket(a, b, pa, pb):
    return plus(multiply(a, b), times(1 if pa * pb else -1, multiply(b, a)))


def test_casimir():
    # L, L*, U, W in that order. The natural form is b plus (-omega).
    def star(i):
        return (i + 4) % 8

    def symplectic(i):
        return 1 if i % 2 == 0 else -1

    even_orthogonal = [
        plus(unit(i, star(j)), times(-1, unit(j, star(i))))
        for i, j in combinations(range(8), 2)
    ]
    even_symplectic = [
        plus(times(symplectic(i), unit(j, i ^ 1)),
             times(symplectic(j), unit(i, j ^ 1)))
        for i, j in combinations_with_replacement(range(8, 12), 2)
    ]
    odd = [
        plus(unit(j, star(i)), times(symplectic(j), unit(i, j ^ 1)))
        for i, j in product(range(8), range(8, 12))
    ]
    basis = even_orthogonal + even_symplectic + odd
    parity = [0] * 38 + [1] * 32
    assert len(basis) == 70

    def metric(x, y):
        return Q(sum((1 if i < 8 else -1) * v * y.get((j, i), 0)
                     for (i, j), v in x.items()), 2)

    # The Gram matrix in this basis is monomial.
    dual = []
    for x in basis:
        (y,) = [y for y in basis if metric(x, y)]
        dual.append(times(1 / metric(x, y), y))
    assert all(metric(x, y) == int(i == j)
               for i, x in enumerate(basis) for j, y in enumerate(dual))

    for z, pz in zip(basis, parity):
        terms = []
        for x, y, p in zip(basis, dual, parity):
            inner = bracket(y, z, p, pz)
            terms.append(times((-1) ** p, bracket(x, inner, p, p ^ pz)))
        assert plus(*terms) == times(4, z)
        if z in even_symplectic:
            assert not plus(*terms[:28])
    print("Half-supertrace Casimir: ad = 4 on 70/70 basis vectors.")
    print("Ordinary conformal Casimir: 0 on the 10 R generators.")


def test_weights():
    # H, L, R are twice the physical weights. All Casimirs here are times 4.
    count = 0
    selected = []
    conformal = []
    for h in range(15):  # physical energies 0, 1/2, ..., 7
        for x in range(h + 1):
            for y in range(x % 2, x + 1, 2):
                for z in range(-y, y + 1, 2):
                    c6 = x * (x + 8) + y * (y + 4) + z * z
                    if h in (10, 12, 14) and not (h * (h - 12) + c6):
                        conformal.append((h, x, y, z))
                    if h > 12:
                        continue
                    for a in range(h // 2 + 1):
                        for b in range(a % 2, a + 1, 2):
                            if x + y + z + 2 * (a + b) > h:
                                continue
                            count += 1
                            c5 = a * (a + 6) + b * (b + 2)
                            if h * (h + 4) + c6 - 2 * c5 == 16:
                                selected.append((h, x, y, z, a, b))
    assert selected == [(8, 0, 0, 0, 4, 0)]
    assert conformal == [(10, 2, 0, 0), (12, 0, 0, 0)]
    print(f"Superconformal weight filter: 1/{count}, h=4 scalar 14.")
    print("Conformal weight filter at h=5,6,7: vector at 5, scalar at 6.")


def eps(i, j, k):
    return (j - i) * (k - i) * (k - j) // 2


def test_mixed():
    # Solve independently for M[i,j,u,v,a] = L_q_i(u) Y_j(v;x_a).
    # Each right-hand side is in gl(3) + sl(2), in two disjoint blocks.
    I, W = range(3), range(2)
    sl2 = (unit(0, 1), unit(1, 0), plus(unit(0, 0), times(-1, unit(1, 1))))
    euler = plus(*(unit(i, i) for i in I))

    def as_r(mat):
        return {(i + 3, j + 3): v for (i, j), v in mat.items()}

    def mu(u, v):
        return as_r(plus(*({(v, w): w - u} for w in W),
                         *({(u, w): w - v} for w in W)))

    def m(i, j, u, v, a):
        return {(i, j, u, v, a): 1}

    rows = []
    for i, j, u, v in product(I, I, W, W):
        for a, A in product(I, sl2):
            # Two q actions on C_A(x_a). The sign uses [q,C_A] = -Y(Au).
            row = plus(*(times(A.get((w, v), 0), m(i, j, u, w, a)) for w in W),
                       *(times(A.get((w, u), 0), m(j, i, v, w, a)) for w in W))
            rows.append((row, times((u - v) * eps(i, j, a), as_r(A))))
        # The known s_j is the skew-linear sum. Use the physical mixed bracket.
        row = plus(*(times(eps(b, j, a), m(i, b, u, v, a))
                     for b, a in product(I, I)))
        rhs = plus(times(v - u, plus(unit(i, j), times(-(i == j), euler))),
                   times(i == j, mu(u, v)))
        rows.append((row, rhs))

    pivots = {}
    for row, rhs in rows:
        while row:
            key = min(row)
            if key not in pivots:
                scale = Q(1) / row[key]
                pivots[key] = times(scale, row), times(scale, rhs)
                break
            factor = -row[key]
            lhs0, rhs0 = pivots[key]
            row, rhs = plus(row, times(factor, lhs0)), plus(rhs, times(factor, rhs0))
        else:
            assert not rhs, "Inconsistent Ward constraints"
    assert len(pivots) == 108
    solution = {}
    for key in sorted(pivots, reverse=True):
        row, rhs = pivots[key]
        solution[key] = plus(rhs, *(times(-c, solution[j])
                                    for j, c in row.items() if j != key))
    for (i, j, u, v, a), value in solution.items():
        target = plus(*(times((v - u) * eps(i, j, k), unit(a, k)) for k in I),
                      times(Q(-eps(i, j, a), 2), mu(u, v)))
        assert value == target
    print(f"Mixed Ward system: {len(rows)} rows, rational rank {len(pivots)}.")
    print("All 108 solved brackets match (7.4), including the -1/2 current term.")


def test_forms():
    """Check the orientation in Lemma 6.2 over the Gaussian integers.

    A basis 1-form is indexed by 0,...,5 in the order X1,Y1,X2,Y2,X3,Y3.
    Each value (a,b) denotes a + b i. Only integer arithmetic is used.
    """
    def wedge(forms):
        result = {}
        for choices in product(*(form.items() for form in forms)):
            slots = [key for key, _ in choices]
            if len(set(slots)) < len(slots):
                continue
            a, b = 1, 0
            for _, (x, y) in choices:
                a, b = a * x - b * y, a * y + b * x
            for i, j in combinations(slots, 2):
                if i > j:
                    a, b = -a, -b
            key = tuple(sorted(slots))
            x, y = result.get(key, (0, 0))
            result[key] = x + a, y + b
        return {k: v for k, v in result.items() if v != (0, 0)}

    def one(k, sign):
        return {2*k: (1, 0), 2*k + 1: (0, sign)}

    dz = [one(k, 1) for k in range(3)]
    theta = [one(k, -1) for k in range(3)]
    assert wedge(dz + theta) == {tuple(range(6)): (0, -8)}
    for k in range(3):
        i, j = (k+1) % 3, (k+2) % 3
        # 8 i times the interior product by (d/dX_k + i d/dY_k)/2.
        target = {tuple(t for t in range(6) if t != 2*k): (0, 4),
                  tuple(t for t in range(6) if t != 2*k + 1): (4, 0)}
        assert wedge(dz + [theta[i], theta[j]]) == target
    print("Exterior products: 6-form orientation and 3 cyclic contractions.")


if __name__ == "__main__":
    test_casimir()
    test_weights()
    test_forms()
    test_mixed()
