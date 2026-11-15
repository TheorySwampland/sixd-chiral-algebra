"""Count E7/E8 deformation ansatz sizes without constructing cochains or matrices.

Run with uv run research/sixd-ade-chiral-algebra/work/exceptional-feasibility.py.
All counts precede skew symmetry, Jacobi constraints, and gauge quotients.
"""

from functools import lru_cache
from itertools import combinations_with_replacement
import json
from pathlib import Path


@lru_cache(maxsize=None)
def jet_series(multiplicities, bound):
    coefficients = [1] + [0] * bound
    for multiplicity in multiplicities:
        for step in range(1, multiplicity + 1):
            for order in range(step, bound + 1):
                coefficients[order] += coefficients[order - step]
    return tuple(coefficients)


def compute(name, degrees, seed_degrees):
    maximum_loss = 2 * max(degrees) - 2
    maximum_order = maximum_loss + 2

    @lru_cache(maxsize=None)
    def factor_types(total, start=0):
        if total < 0:
            return ()
        result = [()] if total == 0 else []
        for index in range(start, len(degrees)):
            degree = degrees[index]
            if degree <= total:
                result.extend((degree,) + tail for tail in factor_types(total - degree, index))
        return tuple(result)

    def series(factors):
        signature = tuple(sorted(factors.count(degree) for degree in set(factors)))
        return jet_series(signature, maximum_order)

    def coefficient_count(output_r, order, spectral_variables):
        total = 0
        maximum = 0
        witness = None
        number_of_blocks = 0
        for factors in factor_types(output_r):
            coefficients = series(factors)
            if spectral_variables == 0:
                count = coefficients[order]
            elif spectral_variables == 1:
                count = sum(coefficients[:order + 1])
            elif spectral_variables == 2:
                count = sum((order - derivative + 1) * coefficients[derivative] for derivative in range(order + 1))
            else:
                raise ValueError(spectral_variables)
            total += count
            number_of_blocks += 1
            if count > maximum:
                maximum = count
                witness = factors
        return {"count": total, "blocks": number_of_blocks, "largest_factor_block": maximum, "largest_output_factors": witness}

    pair_counts = {f"{h},{k}": 0 for h, k in combinations_with_replacement(degrees, 2)}
    gauge_counts = {str(degree): 0 for degree in degrees}
    sectors = {}
    global_maximum = {"columns": 0}
    mixed_maximum = {"columns": 0}
    for loss in range(2, maximum_loss + 1, 2):
        sector = {"cochains": 0, "mixed_T_cochains": 0, "gauges": 0, "nonT_factor_blocks": 0,
                  "largest_nonT_factor_block": 0, "largest_mixedT_factor_block": 0}
        for h, k in combinations_with_replacement(degrees, 2):
            summary = coefficient_count(h + k - 2 - loss, loss + 1, 1)
            sector["cochains"] += summary["count"]
            pair_counts[f"{h},{k}"] += summary["count"]
            if h == 2:
                sector["mixed_T_cochains"] += summary["count"]
                if summary["largest_factor_block"] > sector["largest_mixedT_factor_block"]:
                    sector["largest_mixedT_factor_block"] = summary["largest_factor_block"]
                if summary["largest_factor_block"] > mixed_maximum["columns"]:
                    mixed_maximum = {"columns": summary["largest_factor_block"], "input_weights": [h, k],
                                     "loss": loss, "output_factors": summary["largest_output_factors"]}
            else:
                sector["nonT_factor_blocks"] += summary["blocks"]
                if summary["largest_factor_block"] > sector["largest_nonT_factor_block"]:
                    sector["largest_nonT_factor_block"] = summary["largest_factor_block"]
                    sector["largest_nonT_input_weights"] = [h, k]
                    sector["largest_nonT_output_factors"] = summary["largest_output_factors"]
                if summary["largest_factor_block"] > global_maximum["columns"]:
                    global_maximum = {"columns": summary["largest_factor_block"], "input_weights": [h, k],
                                      "loss": loss, "output_factors": summary["largest_output_factors"]}
        for degree in degrees:
            summary = coefficient_count(degree - loss, loss, 0)
            sector["gauges"] += summary["count"]
            gauge_counts[str(degree)] += summary["count"]
        sectors[loss] = sector

    seed_pair_counts = {key: value for key, value in pair_counts.items()
                       if all(int(item) in seed_degrees for item in key.split(","))}
    seed_triple_rows = {}
    for triple in combinations_with_replacement(seed_degrees, 3):
        if 2 in triple:
            continue
        rows = {}
        for loss in range(2, sum(triple) - 3, 2):
            summary = coefficient_count(sum(triple) - 4 - loss, loss + 2, 2)
            if summary["count"]:
                rows[loss] = summary["count"]
        seed_triple_rows[",".join(map(str, triple))] = {"by_loss": rows, "total_ambient_rows": sum(rows.values())}

    result = {"type": name, "degrees": degrees, "weak_seed_degrees": seed_degrees,
              "cochain_count": sum(pair_counts.values()), "gauge_count": sum(gauge_counts.values()),
              "mixed_T_cochain_count": sum(value for key, value in pair_counts.items() if key.startswith("2,")),
              "pair_counts": pair_counts, "gauge_counts": gauge_counts, "sectors": sectors,
              "largest_nonT_factor_block": global_maximum, "largest_mixedT_factor_block": mixed_maximum,
              "weak_seed_pair_counts": seed_pair_counts, "weak_seed_triple_ambient_rows": seed_triple_rows}
    print(name, "cochains", result["cochain_count"], "gauges", result["gauge_count"],
          "mixedT", result["mixed_T_cochain_count"], flush=True)
    print(name, "largest nonT block", global_maximum, flush=True)
    print(name, "largest mixedT block", mixed_maximum, flush=True)
    print(name, "seed pair counts", seed_pair_counts, flush=True)
    print(name, "seed triple ambient row totals", {key: value["total_ambient_rows"] for key, value in seed_triple_rows.items()}, flush=True)
    return result


def main():
    results = [compute("E7", (2, 6, 8, 10, 12, 14, 18), (2, 6, 8)),
               compute("E8", (2, 8, 12, 14, 18, 20, 24, 30), (2, 8, 12))]
    destination = Path(__file__).with_name("exceptional-feasibility-result.json")
    destination.write_text(json.dumps(results, indent=2) + "\n")
    print("saved", destination, flush=True)


if __name__ == "__main__":
    main()
