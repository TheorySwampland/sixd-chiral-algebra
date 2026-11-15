"""Count bounded E8 row choices without constructing any covariance matrix."""

from collections import Counter
from functools import lru_cache
import json
from pathlib import Path


DEGREES = (2, 8, 12, 14, 18, 20, 24, 30)
GROUPS = {
    "two_base": tuple((8, degree) for degree in DEGREES if degree >= 8) + tuple((12, degree) for degree in DEGREES if degree >= 12),
    "quantum_four": ((8, 8), (8, 12), (8, 14), (12, 12)),
    "seed_stress": ((2, 2), (2, 8), (2, 12)),
    "full_stress": tuple((2, degree) for degree in DEGREES),
    "sum_at_most_36": ((8, 8), (8, 12), (8, 14), (12, 12), (8, 18),
                       (12, 14), (8, 20), (14, 14), (12, 18), (8, 24),
                       (12, 20), (14, 18), (14, 20), (12, 24), (18, 18)),
    "initial_six": ((8, 8), (8, 12), (8, 14), (12, 12), (8, 18), (12, 14)),
}


@lru_cache(maxsize=None)
def factor_types(total, start=0):
    if total < 0:
        return ()
    result = [()] if total == 0 else []
    for index in range(start, len(DEGREES)):
        degree = DEGREES[index]
        if degree <= total:
            result.extend((degree,) + tail for tail in factor_types(total - degree, index))
    return tuple(result)


@lru_cache(maxsize=None)
def jet_series(signature, bound):
    coefficients = [1] + [0] * bound
    for multiplicity in signature:
        for step in range(1, multiplicity + 1):
            for degree in range(step, bound + 1):
                coefficients[degree] += coefficients[degree - step]
    return tuple(coefficients)


def count_block(factors, derivative_bound):
    signature = tuple(sorted(Counter(factors).values()))
    return sum(jet_series(signature, derivative_bound))


def count_group(pairs):
    maximum_loss = max(h + k - 2 for h, k in pairs)
    by_loss = {}
    by_pair = {f"{h},{k}": 0 for h, k in pairs}
    largest = {"columns": 0}
    for loss in range(2, maximum_loss + 1, 2):
        record = {"columns": 0, "factor_blocks": 0, "largest_block": 0}
        for h, k in pairs:
            for factors in factor_types(h + k - 2 - loss):
                columns = count_block(factors, loss + 1)
                record["columns"] += columns
                record["factor_blocks"] += 1
                by_pair[f"{h},{k}"] += columns
                if columns > record["largest_block"]:
                    record.update({"largest_block": columns, "largest_input_pair": [h, k], "largest_output_factors": factors})
                if columns > largest["columns"]:
                    largest = {"columns": columns, "loss": loss, "input_pair": [h, k], "output_factors": factors}
        by_loss[loss] = record
    return {"pairs": pairs, "total_columns": sum(by_pair.values()), "pair_counts": by_pair,
            "largest_block": largest, "by_loss": by_loss}


def main():
    results = {name: count_group(pairs) for name, pairs in GROUPS.items()}
    for name, result in results.items():
        print(name, "total", result["total_columns"], "largest", result["largest_block"], flush=True)
    print("loss two_base_columns two_base_max sum36_columns sum36_max initial6_columns initial6_max", flush=True)
    for loss in range(2, 41, 2):
        records = [results[name]["by_loss"].get(loss, {}) for name in ("two_base", "sum_at_most_36", "initial_six")]
        print(loss, records[0].get("columns", 0), records[0].get("largest_block", 0),
              records[1].get("columns", 0), records[1].get("largest_block", 0),
              records[2].get("columns", 0), records[2].get("largest_block", 0), flush=True)
    destination = Path(__file__).with_name("e8-two-base-count-result.json")
    destination.write_text(json.dumps({"degrees": DEGREES, "groups": results}, indent=2) + "\n")
    print("saved", destination, flush=True)


if __name__ == "__main__":
    main()
