"""Certify E6 high-loss T-covariance vanishing by integer matrices modulo a prime.

Run with uv run research/sixd-ade-chiral-algebra/work/e6-high-loss.py.
No E6 metric coefficients or non-T Jacobi equations enter this calculation.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
import json
from math import comb
from pathlib import Path


WEIGHTS = (2, 5, 6, 8, 9, 12)
PRIME = 1_000_000_007


def factor_types(total, start=0):
    if total == 0:
        yield ()
    for i in range(start, len(WEIGHTS)):
        d = WEIGHTS[i]
        if d <= total:
            for tail in factor_types(total - d, i):
                yield (d,) + tail


def jet_monomials(factors, maximum):
    """One basis element for each commutative jet monomial of order <= maximum."""
    def visit(position, remaining, chosen):
        if position == len(factors):
            yield tuple(zip(factors, chosen)), maximum - sum(chosen)
            return
        minimum = chosen[-1] if position and factors[position] == factors[position - 1] else 0
        for order in range(minimum, remaining + 1):
            yield from visit(position + 1, remaining - order, chosen + [order])

    yield from visit(0, maximum, [])


def covariance_column(h, k, mu_power, monomial):
    """Rows are (lambda power, mu power, sorted output jets).

    Expand {T_lambda Q(a_mu b)} - (D+mu+k lambda)Q(a_mu b)
    - ((h-1)lambda-mu)Q(a_{lambda+mu} b).
    Translation and weight give identically zero lambda^0 and lambda^1 rows.
    """
    result = defaultdict(int)
    for position, (weight, order) in enumerate(monomial):
        for power in range(2, order + 2):
            coefficient = (comb(order, power) if power <= order else 0)
            coefficient += weight * comb(order, power - 1)
            altered = list(monomial)
            altered[position] = (weight, order + 1 - power)
            result[(power, mu_power, tuple(sorted(altered)))] += coefficient
    for power in range(2, mu_power + 2):
        other_mu = mu_power + 1 - power
        coefficient = -(h - 1) * comb(mu_power, other_mu)
        if other_mu >= 1:
            coefficient += comb(mu_power, other_mu - 1)
        result[(power, other_mu, monomial)] += coefficient
    return {row: value for row, value in result.items() if value}


@lru_cache(maxsize=None)
def derivative_terms(monomial, order):
    if order == 0:
        return ((monomial, 1),)
    result = defaultdict(int)
    for old, coefficient in derivative_terms(monomial, order - 1):
        for position, (weight, jet_order) in enumerate(old):
            altered = list(old)
            altered[position] = (weight, jet_order + 1)
            result[tuple(sorted(altered))] += coefficient
    return tuple(result.items())


def add_self_skew(column, power, monomial):
    result = defaultdict(int, column)
    result[(0, power, monomial)] += 1
    for order in range(power + 1):
        coefficient = (-1) ** power * comb(power, order)
        for altered, multiple in derivative_terms(monomial, order):
            result[(0, power - order, altered)] += coefficient * multiple
    return {row: value for row, value in result.items() if value}


def rank_mod_prime(columns):
    pivots = {}
    pivot_rows = []
    pivot_values = []
    for original in columns:
        column = {row: value % PRIME for row, value in original.items() if value % PRIME}
        while column:
            row = min(column)
            coefficient = column[row]
            if row not in pivots:
                inverse = pow(coefficient, PRIME - 2, PRIME)
                pivots[row] = {key: value * inverse % PRIME for key, value in column.items()}
                pivot_rows.append(row)
                pivot_values.append(coefficient)
                break
            for key, value in pivots[row].items():
                replacement = (column.get(key, 0) - coefficient * value) % PRIME
                if replacement:
                    column[key] = replacement
                else:
                    column.pop(key, None)
    return len(pivots), pivot_rows, pivot_values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minimum-loss", type=int, default=7)
    parser.add_argument("--count-only", action="store_true")
    parser.add_argument("--self-skew", action="store_true")
    parser.add_argument("--show-deficient", action="store_true")
    args = parser.parse_args()
    results = []
    by_loss = {}
    for loss in range(args.minimum_loss, 23):
        count = 0
        rank = 0
        block_count = 0
        largest = 0
        for h, k in combinations_with_replacement(WEIGHTS[1:], 2):
            output_r = h + k - 2 - loss
            if output_r < 0:
                continue
            for factors in factor_types(output_r):
                basis = list(jet_monomials(factors, loss + 1))
                if args.count_only:
                    count += len(basis)
                    block_count += 1
                    largest = max(largest, len(basis))
                    continue
                columns = [covariance_column(h, k, power, monomial) for monomial, power in basis]
                if args.self_skew and h == k:
                    columns = [add_self_skew(column, power, monomial) for column, (monomial, power) in zip(columns, basis)]
                block_rank, rows, values = rank_mod_prime(columns)
                result = {
                    "loss": loss, "input_weights": [h, k], "output_factors": factors,
                    "columns": len(columns), "rank_mod_prime": block_rank,
                    "pivot_rows": rows, "pivot_values": values,
                }
                results.append(result)
                count += len(columns)
                rank += block_rank
                block_count += 1
                largest = max(largest, len(columns))
                if args.show_deficient and block_rank != len(columns):
                    print("NONFULL", {key: result[key] for key in result if not key.startswith("pivot")}, flush=True)
        by_loss[loss] = {"columns": count, "rank_mod_prime": rank, "blocks": block_count, "largest_block": largest}
        print(f"loss={loss}: columns={count}, rank_mod={rank}, blocks={block_count}, max_block={largest}", flush=True)
    if args.count_only:
        return
    suffix = "-skew" if args.self_skew else ""
    destination = Path(__file__).with_name(f"e6-high-loss{suffix}-result.json")
    destination.write_text(json.dumps({"prime": PRIME, "self_skew": args.self_skew, "by_loss": by_loss, "blocks": results}, indent=2) + "\n")
    print("total_columns", sum(item["columns"] for item in results), flush=True)
    print("total_rank_mod", sum(item["rank_mod_prime"] for item in results), flush=True)
    print("saved", destination, flush=True)


if __name__ == "__main__":
    main()
