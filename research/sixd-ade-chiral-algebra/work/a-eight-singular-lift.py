# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.6"]
# ///
"""Solve the weight-nine lift of the A7 Newton symbol at c=2023."""

import argparse
import importlib.util
from pathlib import Path
import pickle
import time
from math import factorial

import sympy as s
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("universal_modes", HERE / "a-universal-modes.py")
U = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(U)
LAM = U.LAM


def load(cache):
    record = pickle.loads(cache.read_bytes())
    algebra = U.VOA(record["central"])
    algebra.data = record["ope"]
    algebra.clear()
    return algebra


def top_relation():
    l = LAM
    return U.state([
        (((9, 0),), 1),
        (((2, 0), (7, 0)), -464 * l),
        (((3, 0), (6, 0)), -4680 * l),
        (((4, 0), (5, 0)), -7896 * l),
        (((2, 0), (2, 0), (5, 0)), 62464 * l**2),
        (((2, 0), (3, 0), (4, 0)), 850944 * l**2),
        (((3, 0), (3, 0), (3, 0)), 714240 * l**2),
        (((2, 0), (2, 0), (2, 0), (3, 0)), -2359296 * l**3),
    ])


def constraint_rows(algebra, unknown_words, conditions):
    rows, labels = [], []
    fixed = top_relation()
    for spin, mode in conditions:
        started = time.monotonic()
        columns = [dict(algebra.act_word(spin, mode, word)) for word in unknown_words]
        rhs = dict(U.scale(algebra.act(spin, mode, fixed), -1))
        outputs = sorted(set(rhs).union(*(set(c) for c in columns)))
        for output in outputs:
            row = [c.get(output, 0) for c in columns] + [rhs.get(output, 0)]
            if any(row):
                rows.append(row)
                labels.append((spin, mode, output))
        print(f"Modes ({spin},{mode}): {len(outputs)} rows, {time.monotonic()-started:.2f}s", flush=True)
    return rows, labels


def solve_generic(rows, unknown_words):
    matrix = s.Matrix(rows)
    A, b = matrix[:, :-1], matrix[:, -1]
    transpose = DomainMatrix.from_Matrix(A.T).to_field()
    _, pivots = transpose.rref()
    rank = len(pivots)
    print("Generic rank:", rank, "of", A.cols, flush=True)
    if rank != A.cols:
        return None
    chosen = list(pivots)
    square = A[chosen, :]
    rhs = b[chosen, :]
    dm = DomainMatrix.from_Matrix(square)
    bm = DomainMatrix.from_Matrix(rhs).convert_to(dm.domain)
    numerator, denominator = dm.solve_den(bm)
    den = dm.domain.to_sympy(denominator)
    solution = [s.cancel(x / den) for x in numerator.to_Matrix()]
    residuals = [s.factor(x) for x in A * s.Matrix(solution) - b]
    nonzero = [s.fraction(x)[0] for x in residuals if x != 0]
    gcd = s.factor(s.polys.polytools.terms_gcd(s.gcd_list(nonzero))) if nonzero else s.Integer(0)
    denominator_lcm = s.factor(s.lcm([s.denom(x) for x in solution]))
    print("Residual gcd:", gcd, flush=True)
    print("Solution denominator:", denominator_lcm, flush=True)
    print("Independent constraint rows:", chosen, flush=True)
    return {
        "solution": solution,
        "residuals": residuals,
        "gcd": gcd,
        "denominator": denominator_lcm,
        "selected_rows": chosen,
        "unknown_words": unknown_words,
    }


def verify_source(algebra):
    c, l = algebra.c, LAM
    expected = U.add(
        U.scale(U.gen(6), s.Rational(4, 5)),
        U.scale(algebra.normal(U.gen(2), U.gen(4)), s.Rational(64, 5) * l),
        U.scale(algebra.normal(U.gen(3), U.gen(3)), -s.Rational(288, 5) * l),
        U.scale(algebra.normal(algebra.deriv(U.gen(2), 2), U.gen(2)), 32 * l),
        U.scale(algebra.normal(algebra.deriv(U.gen(2)), algebra.deriv(U.gen(2))), 16 * l),
        U.scale(algebra.deriv(U.gen(4), 2), (35 - 4 * l * (19 + 11 * c)) / 15),
        U.scale(algebra.deriv(U.gen(2), 4), (-5 + 4 * l * (7 + 23 * c)) / 90),
    )
    difference = U.add(algebra.ope(4, 4, 1), U.scale(expected, -1))
    if difference:
        raise ArithmeticError(("source A.3 second pole", difference))
    print("Source A.3 second pole: exact match", flush=True)


def verify_new_identities(algebra):
    for spin in (4, 5, 6):
        for mode in range(2 * spin):
            skew = U.add(*(
                U.scale(algebra.deriv(algebra.ope(spin, spin, mode + r), r),
                        s.Rational((-1) ** (mode + r + 1), factorial(r)))
                for r in range(2 * spin - mode)
            ))
            difference = U.add(algebra.ope(spin, spin, mode), U.scale(skew, -1))
            if difference:
                raise ArithmeticError(("self skew symmetry", spin, mode, difference))
    print("New self-OPE skew checks: 30 exact identities", flush=True)
    checks = [
        (3, 4, 5, 2, 0),
        (3, 4, 5, 1, 2),
        (3, 3, 7, 3, 2),
        (4, 4, 5, 2, 3),
        (3, 5, 5, 2, 1),
        (4, 5, 5, 4, 1),
    ]
    for a, b, c, m, n in checks:
        residual = U.add(
            algebra.act(a, m, algebra.ope(b, c, n)),
            U.scale(algebra.act(b, n, algebra.ope(a, c, m)), -1),
            *(
                U.scale(algebra.mode(algebra.ope(a, b, r), m + n - r, U.gen(c)),
                        -s.binomial(m, r))
                for r in range(m + 1)
            ),
        )
        if residual:
            raise ArithmeticError(("unused Jacobi", a, b, c, m, n, residual))
        print("Unused Jacobi:", (a, b, c, m, n), "exact zero", flush=True)


def verify_exception(result):
    factors = s.factor_list(result["denominator"], LAM)[1]
    for factor, _ in factors:
        for root in s.solve(factor, LAM):
            matrix = s.Matrix(result["rows"]).subs(LAM, root)
            rank_a = DomainMatrix.from_Matrix(matrix[:, :-1]).rank()
            rank_augmented = DomainMatrix.from_Matrix(matrix).rank()
            print("Denominator exception:", root, "ranks", rank_a, rank_augmented, flush=True)
            if rank_a == rank_augmented:
                raise ArithmeticError("A consistent denominator exception requires separate analysis")
    for spin in (2, 3):
        residuals = [
            s.fraction(x)[0]
            for x, label in zip(result["residuals"], result["labels"])
            if label[0] == spin and x != 0
        ]
        print("Spin", spin, "residual gcd:", s.factor(s.gcd_list(residuals)), flush=True)


def primitive_ward(algebra, unknown_words):
    fixed = top_relation()
    A = s.factor(dict(algebra.act(2, 2, fixed)).get(((7, 1),), 0))
    B = s.factor(dict(algebra.act(2, 3, fixed)).get(((7, 0),), 0))
    for word in unknown_words:
        first = dict(algebra.act_word(2, 2, word)).get(((7, 1),), 0)
        second = dict(algebra.act_word(2, 3, word)).get(((7, 0),), 0)
        expected = (15, 21) if word == ((7, 2),) else (0, 0)
        if (first, second) != expected:
            raise ArithmeticError(("primitive correction", word, first, second))
    residual = s.factor(B - s.Rational(7, 5) * A)
    print("Primitive Ward A:", A, flush=True)
    print("Primitive Ward B:", B, flush=True)
    print("Primitive Ward residual:", residual, flush=True)
    return A, B, residual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("/tmp/a-universal-c2023.pkl"))
    parser.add_argument("--save", type=Path, default=Path("/tmp/a-eight-lift.pkl"))
    parser.add_argument("--print-lift", action="store_true")
    args = parser.parse_args()
    algebra = load(args.cache)
    assert algebra.c == 2023
    verify_source(algebra)
    verify_new_identities(algebra)
    unknown_words = tuple(word for word in U.basis(9, 1) if any(d for _, d in word))
    print("Derivative unknowns:", len(unknown_words), flush=True)
    primitive = primitive_ward(algebra, unknown_words)
    conditions = [(2, n) for n in range(2, 11)] + [(3, n) for n in range(2, 12)]
    rows, labels = constraint_rows(algebra, unknown_words, conditions)
    result = solve_generic(rows, unknown_words)
    if result is not None:
        result.update({"labels": labels, "rows": rows, "conditions": conditions,
                       "primitive_ward": primitive})
        verify_exception(result)
        principal = s.Rational(1, 1944)
        residual = [s.factor(x.subs(LAM, principal)) for x in result["residuals"]]
        print("Principal residuals:", sum(x != 0 for x in residual), flush=True)
        if any(residual):
            raise ArithmeticError("Principal parameter did not solve the conditions")
        if args.print_lift:
            for word, coefficient in zip(unknown_words, result["solution"]):
                print("Principal derivative coefficient:", word,
                      s.factor(coefficient.subs(LAM, principal)), flush=True)
        args.save.write_bytes(pickle.dumps(result))
        print("Saved", args.save, flush=True)


if __name__ == "__main__":
    main()
