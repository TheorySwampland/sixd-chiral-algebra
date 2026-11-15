"""Exact candidate PBW characters; these are not physical spectrum computations.

Run with uv run character.py A 2 --cutoff 12.
For A1, also compare the naive reflection-invariant Cartan jet algebra.
"""

import argparse
import json


def ade_data(family: str, rank: int) -> tuple[list[int], int, int]:
    if family == "A" and rank >= 1:
        return list(range(2, rank + 2)), rank + 1, rank * (rank + 2)
    if family == "D" and rank >= 4:
        return sorted([*range(2, 2 * rank, 2), rank]), 2 * rank - 2, rank * (2 * rank - 1)
    exceptional = {
        6: ([2, 5, 6, 8, 9, 12], 12, 78),
        7: ([2, 6, 8, 10, 12, 14, 18], 18, 133),
        8: ([2, 8, 12, 14, 18, 20, 24, 30], 30, 248),
    }
    if family == "E" and rank in exceptional:
        return exceptional[rank]
    raise ValueError("Use A with rank >= 1, D with rank >= 4, or E with rank 6, 7, 8")


def product_character(degrees: list[int], cutoff: int) -> list[int]:
    coefficients = [1] + [0] * cutoff
    for degree in degrees:
        for weight in range(degree, cutoff + 1):
            for total in range(weight, cutoff + 1):
                coefficients[total] += coefficients[total - weight]
    return coefficients


def reflection_character(cutoff: int) -> list[int]:
    # Project a weight-one differential polynomial generator onto even length.
    ordinary = product_character([1], cutoff)
    signed = [1] + [0] * cutoff
    for weight in range(1, cutoff + 1):
        for total in range(weight, cutoff + 1):
            signed[total] -= signed[total - weight]
    return [(positive + negative) // 2 for positive, negative in zip(ordinary, signed)]


def filtered_character(degrees: list[int], cutoff: int) -> list[dict[int, int]]:
    """Count candidate monomials by weight and maximal additive R degree."""
    coefficients = [dict() for _ in range(cutoff + 1)]
    coefficients[0][0] = 1
    for degree in degrees:
        for weight in range(degree, cutoff + 1):
            for total in range(weight, cutoff + 1):
                for r_degree, multiplicity in coefficients[total - weight].items():
                    output_degree = r_degree + degree
                    coefficients[total][output_degree] = (
                        coefficients[total].get(output_degree, 0) + multiplicity
                    )
    return [dict(sorted(row.items())) for row in coefficients]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=["A", "D", "E"])
    parser.add_argument("rank", type=int)
    parser.add_argument("--cutoff", type=int, default=12)
    parser.add_argument(
        "--r-filtration", action="store_true",
        help="also count candidate monomials by additive generator R degree",
    )
    args = parser.parse_args()
    if args.cutoff < 0:
        parser.error("cutoff must be nonnegative")
    try:
        degrees, dual_coxeter, dimension = ade_data(args.family, args.rank)
    except ValueError as error:
        parser.error(str(error))
    result = {
        "type": f"{args.family}{args.rank}",
        "degrees": degrees,
        "central_charge": args.rank + 4 * dual_coxeter * dimension,
        "cutoff": args.cutoff,
        "candidate_character": product_character(degrees, args.cutoff),
    }
    if args.family == "A" and args.rank == 1:
        result["naive_invariant_jet_character"] = reflection_character(args.cutoff)
    if args.r_filtration:
        result["candidate_r_filtration"] = filtered_character(degrees, args.cutoff)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
