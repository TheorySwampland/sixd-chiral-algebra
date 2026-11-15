"""Build the full E7 hydrodynamic PVA over F_1000003.

Run with uv run research/sixd-ade-chiral-algebra/work/e7-hydrodynamic-modp.py.
Interpolation matrices have size at most 80. No Cartan polynomial expansion
or large Jacobi matrix is constructed.
"""

from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import random

PRIME = 1_000_003
DEGREES = (2, 6, 8, 10, 12, 14, 18)
NAMES = ("T", "w6", "w8", "w10", "w12", "w14", "w18")
RANK = len(DEGREES)
RANDOM_SEED = 91072026
MAX_ATTEMPTS = 128
ZERO = (0,) * RANK
source = Path(__file__)
seed_path = source.with_name("exceptional-seed.py")
spec = spec_from_file_location("exceptional_seed", seed_path)
seed = module_from_spec(spec)
spec.loader.exec_module(seed)
FORMS = tuple(
    root[:6] + (root[6] - root[7],)
    for root in seed.e8_root()
    if root[6] + root[7] == 0
)
assert len(FORMS) == 126
METRIC = (1, 1, 1, 1, 1, 1, pow(2, -1, PRIME))
SCALE = (pow(288, -1, PRIME), 1, 1, 1, 1, 1, 1)


@lru_cache(None)
def monomials(weight, start=0):
    if start == len(DEGREES):
        return ((),) if weight == 0 else ()
    if weight < 0:
        return ()
    return tuple(
        (a,) + rest
        for a in range(weight // DEGREES[start] + 1)
        for rest in monomials(weight - a * DEGREES[start], start + 1)
    )


def evaluate_monomial(exponent, values):
    result = 1
    for a, value in zip(exponent, values):
        result = result * pow(value, a, PRIME) % PRIME
    return result


def inverse(matrix):
    n = len(matrix)
    if n == 0:
        return 1, []
    rows = [
        [value % PRIME for value in row] + [int(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    determinant = 1
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return 0, None
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            determinant = -determinant
        entry = rows[j][j]
        determinant = determinant * entry % PRIME
        unit = pow(entry, -1, PRIME)
        rows[j] = [value * unit % PRIME for value in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                factor = rows[i][j]
                rows[i] = [(a - factor * b) % PRIME for a, b in zip(rows[i], rows[j])]
    return determinant % PRIME, [row[n:] for row in rows]


def matvec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) % PRIME for row in matrix]


def add_independent_row(echelon, row):
    reduced = row[:]
    for pivot, vector in echelon:
        factor = reduced[pivot]
        if factor:
            reduced = [(a - factor * b) % PRIME for a, b in zip(reduced, vector)]
    pivot = next((j for j, value in enumerate(reduced) if value), None)
    if pivot is None:
        return False
    unit = pow(reduced[pivot], -1, PRIME)
    echelon.append((pivot, [value * unit % PRIME for value in reduced]))
    echelon.sort(key=lambda pair: pair[0])
    return True


def sample(point):
    values = [0] * RANK
    gradient = [[0] * RANK for _ in DEGREES]
    hessian = [[[0] * RANK for _ in range(RANK)] for _ in DEGREES]
    for form in FORMS:
        linear = sum(a * x for a, x in zip(form, point)) % PRIME
        powers = [pow(linear, j, PRIME) for j in range(max(DEGREES) + 1)]
        for i, degree in enumerate(DEGREES):
            values[i] += powers[degree]
            first = degree * powers[degree - 1]
            second = degree * (degree - 1) * powers[degree - 2]
            for a in range(RANK):
                gradient[i][a] += form[a] * first
                for b in range(RANK):
                    hessian[i][a][b] += form[a] * form[b] * second
    values = [value * scale % PRIME for value, scale in zip(values, SCALE)]
    gradient = [[entry * SCALE[i] % PRIME for entry in row] for i, row in enumerate(gradient)]
    hessian = [
        [[entry * SCALE[i] % PRIME for entry in row] for row in matrix]
        for i, matrix in enumerate(hessian)
    ]
    determinant, inverse_jacobian = inverse(gradient)
    if determinant == 0:
        return None
    # If J has generator rows, invariant one-form coefficients are (J^t)^-1 B.
    transpose_inverse = list(map(list, zip(*inverse_jacobian)))
    metric = {}
    connection = {}
    for i in range(RANK):
        for j in range(RANK):
            if i <= j:
                metric[i, j] = sum(gradient[i][a] * METRIC[a] * gradient[j][a] for a in range(RANK)) % PRIME
            covector = [
                sum(hessian[i][b][a] * METRIC[a] * gradient[j][a] for a in range(RANK)) % PRIME
                for b in range(RANK)
            ]
            connection[i, j] = matvec(transpose_inverse, covector)
    return {
        "point": point, "values": values, "jacobian_determinant": determinant,
        "metric": metric, "connection": connection,
    }


def polynomial(weight, coefficients):
    return {e: c for e, c in zip(monomials(weight), coefficients) if c}


def combine(*items):
    answer = {}
    for term in items:
        for exponent, coefficient in term.items():
            answer[exponent] = (answer.get(exponent, 0) + coefficient) % PRIME
    return {e: c for e, c in answer.items() if c}


def derivative(polynomial_data, variable):
    answer = {}
    for exponent, coefficient in polynomial_data.items():
        if exponent[variable]:
            new = list(exponent)
            new[variable] -= 1
            answer[tuple(new)] = coefficient * exponent[variable] % PRIME
    return answer


def multiply_variable(polynomial_data, variable, scalar=1):
    answer = {}
    for exponent, coefficient in polynomial_data.items():
        new = list(exponent)
        new[variable] += 1
        answer[tuple(new)] = coefficient * scalar % PRIME
    return answer


def scaled(polynomial_data, scalar):
    return {e: c * scalar % PRIME for e, c in polynomial_data.items() if c * scalar % PRIME}


def main():
    assert all(
        sum(form[i] * form[j] for form in FORMS) == (144 * (2 if i == RANK - 1 else 1) if i == j else 0)
        for i in range(RANK) for j in range(RANK)
    )
    weights = sorted({
        weight
        for a in DEGREES for b in DEGREES
        for weight in (a + b - 2, *(a + b - 2 - d for d in DEGREES))
    })
    counts = {
        "symmetric_metric_coefficients": sum(len(monomials(a + b - 2)) for i, a in enumerate(DEGREES) for b in DEGREES[i:]),
        "upper_connection_coefficients": sum(len(monomials(a + b - 2 - d)) for i, a in enumerate(DEGREES) for b in DEGREES[i:] for d in DEGREES),
        "ordered_connection_coefficients": sum(len(monomials(a + b - 2 - d)) for a in DEGREES for b in DEGREES for d in DEGREES),
        "largest_interpolation_dimension": max(len(monomials(w)) for w in weights),
    }
    assert counts == {
        "symmetric_metric_coefficients": 537, "upper_connection_coefficients": 1240,
        "ordered_connection_coefficients": 2068, "largest_interpolation_dimension": 80,
    }
    print("Count before interpolation:", counts)
    selected = {w: [] for w in weights}
    echelon = {w: [] for w in weights}
    samples = []
    generator = random.Random(RANDOM_SEED)
    attempts = 0
    while any(len(selected[w]) < len(monomials(w)) for w in weights):
        attempts += 1
        assert attempts <= MAX_ATTEMPTS, "Bounded sample budget exhausted."
        point = tuple(generator.randrange(1, PRIME) for _ in range(RANK))
        record = sample(point)
        if record is None:
            continue
        index = len(samples)
        samples.append(record)
        for weight in weights:
            if len(selected[weight]) < len(monomials(weight)):
                row = [evaluate_monomial(e, record["values"]) for e in monomials(weight)]
                if add_independent_row(echelon[weight], row):
                    selected[weight].append(index)

    interpolation_inverse = {}
    certificates = {}
    for weight in weights:
        indices = selected[weight]
        matrix = [[evaluate_monomial(e, samples[i]["values"]) for e in monomials(weight)] for i in indices]
        determinant, inv = inverse(matrix)
        assert determinant
        interpolation_inverse[weight] = inv
        certificates[str(weight)] = {
            "dimension": len(indices), "sample_indices": indices,
            "determinant_modp": determinant,
        }

    def interpolate(weight, accessor):
        values = [accessor(samples[index]) for index in selected[weight]]
        coefficients = matvec(interpolation_inverse[weight], values)
        return {"weight": weight, "coefficients": coefficients}

    metrics, connections = {}, {}
    metric_polynomials, connection_polynomials = {}, {}
    for i, a in enumerate(DEGREES):
        for j, b in enumerate(DEGREES):
            weight = a + b - 2
            key = f"{a},{b}"
            if i <= j:
                entry = interpolate(weight, lambda sample_data, pair=(i, j): sample_data["metric"][pair])
                metrics[key] = entry
                metric_polynomials[i, j] = polynomial(weight, entry["coefficients"])
            entries = []
            for k, degree in enumerate(DEGREES):
                entry = interpolate(weight - degree, lambda sample_data, pair=(i, j), k=k: sample_data["connection"][pair][k])
                entries.append(entry)
                connection_polynomials[i, j, k] = polynomial(weight - degree, entry["coefficients"])
            connections[key] = entries

    # Global polynomial identities in invariant coordinates, not sample checks.
    for i, a in enumerate(DEGREES):
        for j, b in enumerate(DEGREES):
            g = metric_polynomials[min(i, j), max(i, j)]
            for k in range(RANK):
                assert combine(connection_polynomials[i, j, k], connection_polynomials[j, i, k]) == derivative(g, k)
            euler = combine(*(multiply_variable(connection_polynomials[i, j, k], k, degree) for k, degree in enumerate(DEGREES)))
            assert euler == scaled(g, a - 1)
    for j, degree in enumerate(DEGREES):
        unit = list(ZERO)
        unit[j] = 1
        assert metric_polynomials[0, j] == {tuple(unit): degree}
        for k in range(RANK):
            assert connection_polynomials[0, j, k] == ({ZERO: 1} if k == j else {})
            assert connection_polynomials[j, 0, k] == ({ZERO: degree - 1} if k == j else {})

    payload = {
        "schema": "e7_hydrodynamic_pva_modp_v1",
        "modulus": PRIME,
        "generator_order": [{"name": name, "degree": degree, "raw_invariant_scale_modp": scale} for name, degree, scale in zip(NAMES, DEGREES, SCALE)],
        "bracket_convention": "{u_i_lambda u_j}=metric[i,j](u)*lambda+sum_k connection[i,j][k](u)*D(u_k)",
        "metric_storage": "Only i<=j degree-pair keys are stored; the metric is symmetric.",
        "connection_storage": "All49 ordered degree-pair keys are stored; each list follows generator_order.",
        "coefficient_storage": "Each coefficient list follows monomial_basis[str(weight)]; empty lists are zero.",
        "monomial_basis": {str(w): monomials(w) for w in weights},
        "metric": metrics,
        "connection": connections,
        "count": counts,
        "construction": {
            "root_condition": "r7+r8=0 in twice-standard E8 roots", "linear_forms": FORMS,
            "cartan_inverse_metric_modp": METRIC, "raw_quadratic_scale": 144,
            "stress_normalization": "T=f2/288",
            "random_seed": RANDOM_SEED,
            "point_rule": "Python random.Random(seed); seven randrange(1,modulus) calls per attempt; skip singular normalized Jacobian.",
            "attempt_limit": MAX_ATTEMPTS, "attempt_count": attempts,
            "sample_points": [record["point"] for record in samples],
            "normalized_invariant_values": [record["values"] for record in samples],
            "normalized_jacobian_determinants_modp": [record["jacobian_determinant"] for record in samples],
            "interpolation_certificate": certificates,
            "script_sha256": sha256(source.read_bytes()).hexdigest(),
            "orbit_script_sha256": sha256(seed_path.read_bytes()).hexdigest(),
        },
        "validation": {
            "global_skew_coefficient_identities": 343,
            "global_euler_identities": 49,
            "stress_ward_identities": "passed in both orientations",
            "raw_quadratic_normalization": "q=144 checked exactly",
            "jacobi_basis": "The table is the certified reduction of the characteristic-zero Cartan-induced PVA; no deformation H2 is computed.",
        },
    }
    output = source.with_suffix(".json")
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    nonzero_metric = sum(bool(c) for entry in metrics.values() for c in entry["coefficients"])
    nonzero_connection = sum(bool(c) for entries in connections.values() for entry in entries for c in entry["coefficients"])
    print(f"Used {len(samples)} regular samples in {attempts} attempts; every interpolation determinant is nonzero.")
    print(f"Nonzero residues: metric={nonzero_metric}/537, ordered connection={nonzero_connection}/2068.")
    print(f"Wrote {output}; all global skew, Euler and stress identities passed.")


if __name__ == "__main__":
    main()
