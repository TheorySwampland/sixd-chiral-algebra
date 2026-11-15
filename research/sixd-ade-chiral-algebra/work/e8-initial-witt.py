"""Bounded fixed-stress-row covariance on E8 AA,AB,AC,BB,AD,BC only."""

from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent


def load(name, filename):
    spec = spec_from_file_location(name, DIRECTORY / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUNTS = load("e8_initial_counts", "e8-two-base-count.py")
SOLVER = load("e8_initial_affine", "witt-affine.py")
PAIRS = ((8, 8), (8, 12), (8, 14), (12, 12), (8, 18), (12, 14))
PRIME = 1_000_003


def main():
    preflight = COUNTS.count_group(PAIRS)
    print("preflight", preflight["total_columns"], preflight["largest_block"], flush=True)
    if preflight["largest_block"]["columns"] > SOLVER.MAX_COLUMNS:
        raise RuntimeError("Preflight exceeds the affine solver cap; no covariance blocks constructed")
    blocks = []
    totals = {}
    for loss in range(2, 25, 2):
        total = {"columns": 0, "rank_mod_prime": 0, "kernel_dimension_mod_prime": 0}
        for h, k in PAIRS:
            for factors in COUNTS.factor_types(h + k - 2 - loss):
                result = SOLVER.solve_block(h, k, loss, factors, [], PRIME)
                count = len(result["basis"])
                dimension = len(result["kernel_vectors"])
                block = {"loss": loss, "input_weights": [h, k], "output_factors": factors,
                         "columns": count, "rank_mod_prime": result["rank"],
                         "kernel_dimension_mod_prime": dimension, "pivot_certificate": result["pivot_certificate"]}
                if dimension:
                    block["cochain_basis"] = [{"mu_power": power, "jets": monomial} for monomial, power in result["basis"]]
                    block["kernel_vectors"] = [[[index, coefficient] for index, coefficient in sorted(vector.items())]
                                               for vector in result["kernel_vectors"]]
                blocks.append(block)
                total["columns"] += count
                total["rank_mod_prime"] += result["rank"]
                total["kernel_dimension_mod_prime"] += dimension
        totals[loss] = total
        print("result", loss, total, flush=True)
    destination = DIRECTORY / "e8-initial-witt-result.json"
    destination.write_text(json.dumps({"degrees": COUNTS.DEGREES, "input_pairs": PAIRS, "prime": PRIME,
                                       "arithmetic": "modular; characteristic-zero kernel upper bounds",
                                       "preflight": preflight, "totals": totals, "blocks": blocks}, indent=2) + "\n")
    print("saved", destination, flush=True)


if __name__ == "__main__":
    main()
