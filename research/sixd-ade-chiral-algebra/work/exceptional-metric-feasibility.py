"""Count E7/E8 hydrodynamic coefficient spaces without constructing tables."""

from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location("exceptional_seed", Path(__file__).with_name("exceptional-seed.py"))
seed = module_from_spec(spec)
spec.loader.exec_module(seed)
DEGREE = {
    7: (2, 6, 8, 10, 12, 14, 18),
    8: (2, 8, 12, 14, 18, 20, 24, 30),
}


def count_type(rank):
    degrees = DEGREE[rank]

    @lru_cache(None)
    def count(weight, start=0):
        if start == rank:
            return int(weight == 0)
        if weight < 0:
            return 0
        return sum(count(weight - a * degrees[start], start + 1) for a in range(weight // degrees[start] + 1))

    pairs = []
    for i, left in enumerate(degrees):
        for right in degrees[i:]:
            weight = left + right - 2
            pairs.append({
                "pair": (left, right),
                "metric": count(weight),
                "connection": tuple(count(weight - degree) for degree in degrees),
            })
    weights = sorted({
        w for left in degrees for right in degrees
        for w in (left + right - 2, *(left + right - 2 - d for d in degrees))
    })
    sizes = {weight: count(weight) for weight in weights if count(weight)}
    roots = seed.e8_root()
    if rank == 7:
        roots = [root for root in roots if root[6] + root[7] == 0]
        forms = [root[:6] + (root[6] - root[7],) for root in roots]
        cartan_diagonal = (1,) * 6 + (2,)
    else:
        forms = roots
        cartan_diagonal = (1,) * 8
    q = sum(form[0] ** 2 for form in forms)
    assert all(
        sum(form[i] * form[j] for form in forms) == (q * cartan_diagonal[i] if i == j else 0)
        for i in range(rank) for j in range(rank)
    )
    result = {
        "rank": rank,
        "orbit_size": len(forms),
        "q": q,
        "metric_pairs": len(pairs),
        "ordered_connection_pairs": rank**2,
        "metric_coefficients": sum(row["metric"] for row in pairs),
        "upper_connection_coefficients": sum(sum(row["connection"]) for row in pairs),
        "ordered_connection_coefficients": sum(
            count(left + right - 2 - degree)
            for left in degrees for right in degrees for degree in degrees
        ),
        "largest_scalar_fit": max(sizes.values()),
        "largest_connection_component": max(max(row["connection"]) for row in pairs),
        "largest_connection_one_form": max(sum(row["connection"]) for row in pairs),
        "shared_inverse_entry_count": sum(n * n for n in sizes.values()),
        "shared_elimination_cube_sum": sum(n**3 for n in sizes.values()),
        "interpolation_matvec_entry_count": sum(row["metric"] ** 2 for row in pairs) + sum(
            count(left + right - 2 - degree) ** 2
            for left in degrees for right in degrees for degree in degrees
        ),
        "hessian_accumulations_at_minimum_samples": max(sizes.values()) * len(forms) * rank**3,
        "dimension_by_weight": sizes,
    }
    return result


if __name__ == "__main__":
    for rank in (7, 8):
        result = count_type(rank)
        print(f"E{rank}:")
        for key, value in result.items():
            if key != "rank":
                print(f"  {key}: {value}")
