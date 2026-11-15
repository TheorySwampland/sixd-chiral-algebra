"""Certify primitive Coxeter-gradient coefficients for exceptional seed graphs.

Run with uv run research/sixd-ade-chiral-algebra/work/exceptional-seed.py.
All arithmetic is exact in F_1000003. Nonzero determinants certify the
corresponding rational polynomial independence; no probabilistic conclusion
is drawn from a zero determinant. Only the finite displayed certificates
are used.
"""

from collections import Counter
from itertools import combinations, product
import random


PRIME = 1_000_003
DEGREE = {
    6: (2, 5, 6, 8, 9, 12),
    7: (2, 6, 8, 10, 12, 14, 18),
    8: (2, 8, 12, 14, 18, 20, 24, 30),
}
EDGE = {
    6: ((5, 5, 8), (5, 6, 9), (6, 8, 12)),
    7: ((6, 6, 10), (6, 8, 12), (6, 10, 14), (6, 14, 18)),
    8: ((8, 8, 14), (8, 12, 18), (8, 14, 20), (12, 14, 24), (14, 18, 30)),
}


def e8_root():
    """Twice the standard norm-two E8 roots, with no denominator."""
    answer = []
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            root = [0] * 8
            root[i], root[j] = a, b
            answer.append(tuple(root))
    for root in product((-1, 1), repeat=8):
        if sum(x == -1 for x in root) % 2 == 0:
            answer.append(root)
    assert len(answer) == len(set(answer)) == 240
    return answer


def linear_form(rank):
    root = e8_root()
    if rank == 8:
        return root, (1,) * 8
    if rank == 7:
        root = [a for a in root if a[6] + a[7] == 0]
        assert len(root) == 126
        return [a[:6] + (a[6] - a[7],) for a in root], (1,) * 6 + (pow(2, -1, PRIME),)
    # An E6 minuscule orbit is one charge-27 fiber in the E8 root set.
    charge = Counter((a[5] - a[6], a[6] + a[7]) for a in root)
    key = min(k for k, size in charge.items() if size == 27)
    root = [a for a in root if (a[5] - a[6], a[6] + a[7]) == key]
    assert len(root) == 27
    print(f"E6 orbit complement charge: {key}")
    return [a[:5] + (a[5] + a[6] - a[7],) for a in root], (1,) * 5 + (pow(3, -1, PRIME),)


def invariant(point, form, degree):
    value = {d: 0 for d in degree}
    derivative = {d: [0] * len(point) for d in degree}
    for vector in form:
        linear = sum(a * b for a, b in zip(vector, point)) % PRIME
        for d in degree:
            power = pow(linear, d - 1, PRIME)
            value[d] = (value[d] + power * linear) % PRIME
            for j, coefficient in enumerate(vector):
                derivative[d][j] = (derivative[d][j] + d * coefficient * power) % PRIME
    return value, derivative


def determinant(matrix):
    size = len(matrix)
    if size == 0:
        return 1
    assert all(len(row) == size for row in matrix)
    matrix = [row[:] for row in matrix]
    value = 1
    for column in range(size):
        pivot = next((row for row in range(column, size) if matrix[row][column] % PRIME), None)
        if pivot is None:
            return 0
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            value = -value
        entry = matrix[column][column] % PRIME
        value = value * entry % PRIME
        inverse = pow(entry, -1, PRIME)
        for row in range(column + 1, size):
            factor = matrix[row][column] * inverse % PRIME
            for j in range(column + 1, size):
                matrix[row][j] = (matrix[row][j] - factor * matrix[column][j]) % PRIME
    return value % PRIME


def monomial(degree, weight):
    """Exponent tuples for every monomial of the requested weighted degree."""
    if not degree:
        return [()] if weight == 0 else []
    return [
        (exponent,) + tail
        for exponent in range(weight // degree[0] + 1)
        for tail in monomial(degree[1:], weight - exponent * degree[0])
    ]


def monomial_value(exponent, degree, value):
    answer = 1
    for count, d in zip(exponent, degree):
        answer = answer * pow(value[d], count, PRIME) % PRIME
    return answer


def certificate(rank):
    form, inverse_metric = linear_form(rank)
    degree = DEGREE[rank]
    generator = random.Random(9100 + rank)
    # Recording the seed and generation rule makes every evaluation point exact.
    point = tuple(generator.randrange(1, 1000) for _ in range(rank))
    _, derivative = invariant(point, form, degree)
    jacobian = determinant([derivative[d] for d in degree])
    assert jacobian != 0, (rank, "Jacobian", point)
    print(f"E{rank} Jacobian at {point}: {jacobian} mod {PRIME}")

    for left, right, target in EDGE[rank]:
        lower_degree = tuple(d for d in degree if d < target)
        exponent = monomial(lower_degree, target)
        size = len(exponent) + 1
        evaluation = []
        for _ in range(size):
            point = tuple(generator.randrange(1, 1000) for _ in range(rank))
            value, derivative = invariant(point, form, degree)
            row = [monomial_value(e, lower_degree, value) for e in exponent]
            gradient = sum(a * b * metric for a, b, metric in zip(derivative[left], derivative[right], inverse_metric)) % PRIME
            row.append(gradient)
            evaluation.append(row)
        minor = determinant(evaluation)
        assert minor != 0, (rank, left, right, target, size)
        print(f"E{rank} {left},{right}->{target}: decomposable={len(exponent)}, determinant={minor} mod {PRIME}")


if __name__ == "__main__":
    for rank in (6, 7, 8):
        certificate(rank)
