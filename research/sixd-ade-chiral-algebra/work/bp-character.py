"""Compare the universal BP Heisenberg coset and the A6 PBW character.

Run with uv run research/sixd-ade-chiral-algebra/work/bp-character.py.
This is the finite character exclusion in free-a-identification.md.
"""

import argparse

from character import product_character


def bp_character(cutoff: int) -> list[int]:
    neutral = [0] * (cutoff + 1)
    for charge in range(cutoff // 3 + 1):
        shift = 3 * charge
        term = [1] + [0] * (cutoff - shift)
        for weight in range(1, charge + 1):
            for _ in range(2):
                for total in range(weight, len(term)):
                    term[total] += term[total - weight]
        for degree, coefficient in enumerate(term):
            neutral[degree + shift] += coefficient
    virasoro = product_character([2], cutoff)
    return [
        sum(virasoro[index] * neutral[degree - index] for index in range(degree + 1))
        for degree in range(cutoff + 1)
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=12)
    args = parser.parse_args()
    if args.cutoff < 0:
        parser.error("cutoff must be nonnegative")
    bp = bp_character(args.cutoff)
    physical = product_character(list(range(2, 8)), args.cutoff)
    print("weight  BP-coset  A6-PBW  difference")
    for weight, (left, right) in enumerate(zip(bp, physical)):
        print(f"{weight:6}  {left:8}  {right:6}  {right-left:10}")


if __name__ == "__main__":
    main()
