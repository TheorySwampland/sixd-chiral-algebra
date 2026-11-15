# /// script
# dependencies = ["sympy"]
# ///
"""Count the E7 negative-R ansatz, then solve only mixed Virasoro blocks.

This intentionally does not assemble the 315,012-column full Jacobi matrix.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
import json
from time import monotonic
import sympy as s

started = monotonic()
degrees = (2, 6, 8, 10, 12, 14, 18)
limit = 35
count = [[0] * (limit + 1) for _ in range(limit + 1)]
count[0][0] = 1
for degree in degrees:
    for derivative in range(limit - degree + 1):
        weight = degree + derivative
        for r in range(degree, limit + 1):
            for w in range(weight, limit + 1):
                count[r][w] += count[r - degree][w - weight]
pairs = {}
sectors = defaultdict(int)
for left, right in combinations_with_replacement(degrees, 2):
    leading_R, weight = left + right - 2, left + right - 1
    by_decrease = {
        decrease: sum(count[leading_R - decrease][:weight + 1])
        for decrease in range(1, leading_R + 1)
    }
    pairs[f"{left},{right}"] = sum(by_decrease.values())
    for decrease, size in by_decrease.items():
        sectors[decrease] += size
gauge_count = {
    degree: sum(count[r][degree] for r in range(degree))
    for degree in degrees
}
assert sum(pairs.values()) == 315012
assert sum(gauge_count.values()) == 405
print("Full ansatz:", sum(pairs.values()), "generator changes:", sum(gauge_count.values()), flush=True)
print("Full sector counts:", dict(sectors), flush=True)

lam, mu, z = s.symbols("lam mu z")
jets = {degree: s.symbols(f"u{degree}_0:21") for degree in degrees}
index = {variable: (degree, order) for degree, row in jets.items() for order, variable in enumerate(row)}
all_jets = tuple(index)


@lru_cache(maxsize=256)
def D(expression):
    return s.expand(sum(
        s.diff(expression, variable) * jets[degree][order + 1]
        for variable in expression.free_symbols if variable in index
        for degree, order in (index[variable],)
        if order + 1 < len(jets[degree])
    ))


@lru_cache(maxsize=256)
def vir_jet(degree, order, spectral):
    return s.expand(sum(
        s.binomial(order, r) * (
            spectral ** (order - r) * jets[degree][r + 1]
            + degree * spectral ** (order - r + 1) * jets[degree][r]
        )
        for r in range(order + 1)
    ))


def vir(expression, spectral):
    return s.expand(sum(
        s.diff(expression, variable) * vir_jet(degree, order, spectral)
        for variable in expression.free_symbols if variable in index
        for degree, order in (index[variable],)
    ))


def monomials(max_R, max_weight):
    available = [
        (jets[degree][order], degree, degree + order)
        for degree in degrees if degree <= max_R
        for order in range(max_weight - degree + 1)
    ]
    result = []

    def visit(position, r_left, weight_left, expression, r_used, weight_used):
        if position == len(available):
            result.append((expression, r_used, weight_used))
            return
        variable, r_degree, weight = available[position]
        for exponent in range(min(r_left // r_degree, weight_left // weight) + 1):
            visit(
                position + 1, r_left - exponent * r_degree, weight_left - exponent * weight,
                expression * variable**exponent,
                r_used + exponent * r_degree, weight_used + exponent * weight,
            )
    visit(0, max_R, max_weight, s.Integer(1), 0, 0)
    return result


def polynomial_equations(expression):
    active = [variable for variable in all_jets if variable in expression.free_symbols]
    return s.Poly(expression, lam, mu, z, *active).coeffs() if expression else []


def vector_in_basis(expression, basis):
    active = sorted(set().union(*(term.free_symbols for term in basis)) - {z}, key=s.default_sort_key)
    polynomial = s.Poly(expression, z, *active)
    result = s.Matrix([
        polynomial.coeff_monomial(s.Poly(term, z, *active).monoms()[0])
        for term in basis
    ])
    assert s.expand(sum(coefficient * term for coefficient, term in zip(result, basis)) - expression) == 0
    return result


block_result = []
totals = defaultdict(int)
for degree in degrees[1:]:
    q_monomials = monomials(degree - 1, degree + 1)
    f_monomials = monomials(degree - 1, degree)
    for decrease in range(1, degree + 1):
        basis = [
            z ** (degree + 1 - weight) * term
            for term, r_degree, weight in q_monomials if r_degree == degree - decrease
        ]
        if not basis:
            continue
        changes = [
            term for term, r_degree, weight in f_monomials
            if weight == degree and r_degree == degree - decrease
        ]
        variables = s.symbols(f"q0:{len(basis)}")
        Q = sum(coefficient * term for coefficient, term in zip(variables, basis))
        # Linearized (T,T,u_degree) Jacobi; Q(T,T) is scalar and drops out.
        equation = s.expand(
            vir(Q.subs(z, mu), lam) - vir(Q.subs(z, lam), mu)
            + (lam + degree * mu) * Q.subs(z, lam) + D(Q.subs(z, lam))
            - (mu + degree * lam) * Q.subs(z, mu) - D(Q.subs(z, mu))
            - (lam - mu) * Q.subs(z, lam + mu)
        )
        equations = polynomial_equations(equation)
        matrix, rhs = s.linear_eq_to_matrix(equations, variables)
        assert not any(rhs)
        rank = matrix.rank()
        boundary_vectors = [
            vector_in_basis(vir(change, z) - D(change) - degree * z * change, basis)
            for change in changes
        ]
        boundary = s.Matrix.hstack(*boundary_vectors) if boundary_vectors else s.zeros(len(basis), 0)
        assert matrix * boundary == s.zeros(matrix.rows, boundary.cols)
        boundary_rank = boundary.rank()
        cocycles = len(basis) - rank
        boundary_basis = boundary.columnspace()
        kernel_basis = matrix.nullspace()
        if boundary_basis:
            independent_boundary = s.Matrix.hstack(*boundary_basis)
            _, pivot_rows = independent_boundary.T.rref()
            pivot_rows = list(pivot_rows)
            projector_inverse = independent_boundary[pivot_rows, :].inv()
            projected = [
                vector - independent_boundary * projector_inverse * vector[pivot_rows, :]
                for vector in kernel_basis
            ]
        else:
            projected = kernel_basis
        quotient_basis = s.Matrix.hstack(*projected).columnspace() if projected else []
        assert len(quotient_basis) == cocycles - boundary_rank
        quotient_expressions = [
            str(s.expand(sum(coefficient * term for coefficient, term in zip(vector, basis))))
            for vector in quotient_basis
        ]
        primary_changes = [
            str(s.expand(sum(coefficient * term for coefficient, term in zip(vector, changes))))
            for vector in boundary.nullspace()
        ]
        # Physical stress preservation is stronger than external weight
        # homogeneity: Q(T,u) must have zero lambda^0 and lambda^1 coefficients.
        stress_equations = polynomial_equations(Q.subs(z, 0))
        stress_equations += polynomial_equations(s.expand(Q).coeff(z, 1))
        stress_matrix, stress_rhs = s.linear_eq_to_matrix(stress_equations, variables)
        assert not any(stress_rhs)
        fixed_matrix = matrix.col_join(stress_matrix)
        assert fixed_matrix * boundary == s.zeros(fixed_matrix.rows, boundary.cols)
        fixed_kernel = fixed_matrix.nullspace()
        if boundary_basis:
            fixed_projected = [
                vector - independent_boundary * projector_inverse * vector[pivot_rows, :]
                for vector in fixed_kernel
            ]
        else:
            fixed_projected = fixed_kernel
        fixed_quotient = s.Matrix.hstack(*fixed_projected).columnspace() if fixed_projected else []
        fixed_quotient_expressions = [
            str(s.expand(sum(coefficient * term for coefficient, term in zip(vector, basis))))
            for vector in fixed_quotient
        ]
        row = {
            "generator_weight": degree,
            "additional_R_decrease": decrease,
            "cochains": len(basis),
            "equations": matrix.rows,
            "jacobi_rank": rank,
            "cocycles": cocycles,
            "generator_changes": len(changes),
            "boundary_rank": boundary_rank,
            "mixed_virasoro_cohomology": cocycles - boundary_rank,
            "quotient_representatives": quotient_expressions,
            "primary_generator_changes": primary_changes,
            "fixed_stress_cocycles": len(fixed_kernel),
            "fixed_stress_mixed_cohomology": len(fixed_quotient),
            "fixed_stress_quotient_representatives": fixed_quotient_expressions,
        }
        block_result.append(row)
        for key in ("cochains", "cocycles", "generator_changes", "boundary_rank",
                    "mixed_virasoro_cohomology", "fixed_stress_cocycles", "fixed_stress_mixed_cohomology"):
            totals[key] += row[key]
        print({key: value for key, value in row.items() if not isinstance(value, list)},
              "seconds", round(monotonic() - started, 2), flush=True)

result = {
    "degrees": degrees,
    "full_cochain_count": sum(pairs.values()),
    "pair_counts": pairs,
    "full_R_sector_counts": dict(sectors),
    "generator_change_counts": gauge_count,
    "mixed_virasoro_blocks": block_result,
    "mixed_virasoro_totals": dict(totals),
    "seconds": monotonic() - started,
}
output = Path(__file__).with_name("e7-deformation-count.json")
output.write_text(json.dumps(result, indent=2) + "\n")
print("Totals:", dict(totals), flush=True)
print("Wrote", output.name, "seconds", round(monotonic() - started, 2), flush=True)
