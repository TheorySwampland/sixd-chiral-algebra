"""Reusable modular PVA operations; importing this module runs no calculation.

Construct ModularPVA(path_or_decoded_table, maxjet=24, reduce_after_ops=True).
Jet orders run from zero through maxjet inclusive. Bracket dictionaries use
(left_degree, right_degree) keys and expressions in the instance's z symbol.
Explicit zero brackets must be stored as zero; missing brackets are errors.
"""

from collections.abc import Mapping
from functools import lru_cache
import json
from pathlib import Path

import sympy as s


class ModularPVA:
    """A normalized hydrodynamic base and differential-polynomial PVA tools."""

    def __init__(self, table_json, maxjet=24, reduce_after_ops=True):
        if not isinstance(maxjet, int) or maxjet < 1:
            raise ValueError("maxjet must be a positive integer.")
        self.table_data = dict(table_json) if isinstance(table_json, Mapping) else json.loads(Path(table_json).read_text())
        self.prime = int(self.table_data["modulus"])
        if self.prime < 2:
            raise ValueError("The coefficient modulus must be at least two.")
        self.degrees = tuple(int(entry["degree"]) for entry in self.table_data["generator_order"])
        if len(set(self.degrees)) != len(self.degrees):
            raise ValueError("Generator degrees must be distinct for degree-keyed brackets.")
        self.maxjet = maxjet
        self.reduce_after_ops = bool(reduce_after_ops)
        self.jets = {degree: s.symbols(f"u{degree}_0:{maxjet + 1}") for degree in self.degrees}
        self.index = {
            variable: (degree, order)
            for degree, row in self.jets.items()
            for order, variable in enumerate(row)
        }
        self.all_jets = tuple(self.index)
        self.lam, self.mu, self.z = s.symbols("lam mu z")
        self.base = {}
        for left in self.degrees:
            for target in self.degrees:
                metric_key = f"{min(left, target)},{max(left, target)}"
                metric = self._scalar_polynomial(self.table_data["metric"][metric_key])
                entries = self.table_data["connection"][f"{left},{target}"]
                if len(entries) != len(self.degrees):
                    raise ValueError(f"Wrong connection length for pair {(left, target)}.")
                connection = sum(
                    self._scalar_polynomial(entry) * self.jets[degree][1]
                    for degree, entry in zip(self.degrees, entries)
                )
                self.base[left, target] = self._finish(self.z * metric + connection)

    def centered(self, value):
        """Return the centered integer representative of an integer residue."""
        residue = int(value) % self.prime
        return residue - self.prime if residue > self.prime // 2 else residue

    def _scalar_polynomial(self, entry):
        exponents = self.table_data["monomial_basis"].get(str(entry["weight"]), [])
        if len(exponents) != len(entry["coefficients"]):
            raise ValueError("Monomial basis and coefficient list have different lengths.")
        if any(len(powers) != len(self.degrees) for powers in exponents):
            raise ValueError("A monomial exponent vector has the wrong length.")
        return s.expand(sum(
            self.centered(coefficient)
            * s.prod(self.jets[degree][0] ** exponent for degree, exponent in zip(self.degrees, powers))
            for coefficient, powers in zip(entry["coefficients"], exponents)
        ))

    def reduce_rational(self, expression):
        """Reduce numeric rational coefficients of a polynomial modulo prime.

        All free symbols, including deformation parameters, remain polynomial
        indeterminates. Rational dependence on those symbols is not supported.
        A numeric denominator divisible by the modulus raises ZeroDivisionError.
        """
        expression = s.expand(s.sympify(expression))
        active = sorted(expression.free_symbols, key=s.default_sort_key)

        def residue(coefficient):
            numerator, denominator = coefficient.as_numer_denom()
            if not (numerator.is_Integer and denominator.is_Integer):
                raise ValueError(f"Expected a rational polynomial coefficient, got {coefficient}.")
            denominator = int(denominator) % self.prime
            if denominator == 0:
                raise ZeroDivisionError("A rational coefficient denominator vanishes modulo the prime.")
            return self.centered(int(numerator) * pow(denominator, -1, self.prime))

        if not active:
            return s.Integer(residue(expression))
        polynomial = s.Poly(expression, *active, domain=s.QQ)
        return s.Add(*(
            residue(coefficient) * s.prod(variable**power for variable, power in zip(active, powers))
            for powers, coefficient in polynomial.terms()
        ))

    def _finish(self, expression):
        expression = s.expand(expression)
        return self.reduce_rational(expression) if self.reduce_after_ops else expression

    def _jet_variables(self, expression):
        return sorted(
            (variable for variable in expression.free_symbols if variable in self.index),
            key=self.index.__getitem__,
        )

    def bracket(self, left, target, table=None):
        """Look up a bracket, using reverse-pair skew symmetry if necessary."""
        table = self.base if table is None else table
        if (left, target) in table:
            return s.sympify(table[left, target])
        if (target, left) in table:
            return self.skew(s.sympify(table[target, left]), self.z)
        raise KeyError(
            f"No bracket for {(left, target)} or {(target, left)}; "
            "store an explicit zero if that bracket is known to vanish."
        )

    @lru_cache(maxsize=256)
    def D(self, expression):
        """Apply the total derivative, with an error on jet-bound overflow."""
        expression = s.sympify(expression)
        terms = []
        for variable in self._jet_variables(expression):
            degree, order = self.index[variable]
            coefficient = s.diff(expression, variable)
            if coefficient == 0:
                continue
            if order == self.maxjet:
                raise ValueError(f"D requires u{degree}_{order + 1}; increase maxjet={self.maxjet}.")
            terms.append(coefficient * self.jets[degree][order + 1])
        return self._finish(s.Add(*terms))

    @lru_cache(maxsize=256)
    def shifted(self, expression, spectral, order, sign=1):
        """Apply (sign*(spectral+D))**order to an expression."""
        if not isinstance(order, (int, s.Integer)) or order < 0:
            raise ValueError("The shift order must be a nonnegative integer.")
        expression = s.sympify(expression)
        spectral = s.sympify(spectral)
        for _ in range(int(order)):
            expression = self._finish(sign * (spectral * expression + self.D(expression)))
        return self._finish(expression)

    def skew(self, expression, spectral=None):
        """Apply -H(-spectral-D), with H expressed in the canonical z."""
        spectral = self.z if spectral is None else s.sympify(spectral)
        return self._finish(-sum(
            self.shifted(coefficient, spectral, powers[0], -1)
            for powers, coefficient in s.Poly(s.expand(expression), self.z).terms()
        ))

    def gen(self, left, expression, spectral=None, table=None):
        """Return {u_left spectral expression}, using a supplied bracket table."""
        expression = s.sympify(expression)
        spectral = self.z if spectral is None else s.sympify(spectral)
        return self._finish(sum(
            s.diff(expression, variable)
            * self.shifted(self.bracket(left, target, table).subs(self.z, spectral), spectral, order)
            for variable in self._jet_variables(expression)
            for target, order in (self.index[variable],)
        ))

    def right(self, expression, spectral, target, table=None):
        """Return {expression spectral u_target} by skew symmetry."""
        return self.skew(self.gen(target, expression, self.z, table), spectral)

    def linear_jacobi(self, left, middle, target, base, correction):
        """Return the linearized Jacobi expression for explicit base/correction tables."""
        return self._finish(
            self.gen(left, self.bracket(middle, target, correction).subs(self.z, self.mu), self.lam, base)
            + self.gen(left, self.bracket(middle, target, base).subs(self.z, self.mu), self.lam, correction)
            - self.gen(middle, self.bracket(left, target, correction).subs(self.z, self.lam), self.mu, base)
            - self.gen(middle, self.bracket(left, target, base).subs(self.z, self.lam), self.mu, correction)
            - self.right(self.bracket(left, middle, correction).subs(self.z, self.lam), self.lam + self.mu, target, base)
            - self.right(self.bracket(left, middle, base).subs(self.z, self.lam), self.lam + self.mu, target, correction)
        )

    @lru_cache(maxsize=256)
    def _low_coefficients(self, expression):
        polynomial = s.Poly(s.expand(expression), self.z)
        return polynomial.nth(0), polynomial.nth(1)

    def op0(self, left, expression, table=None):
        """Return the lambda-zero coefficient of a generator action.

        Only H_left,j,0 and its total derivatives are evaluated.
        """
        expression = s.sympify(expression)
        terms = []
        for variable in self._jet_variables(expression):
            target, order = self.index[variable]
            h0, _ = self._low_coefficients(self.bracket(left, target, table))
            terms.append(s.diff(expression, variable) * self.shifted(h0, 0, order))
        return self._finish(s.Add(*terms))

    def op1(self, left, expression, table=None):
        """Return the lambda-one coefficient of a generator action.

        For a jet of order n, use D^n H1+n D^(n-1) H0; higher
        lambda coefficients of the supplied bracket do not contribute.
        """
        expression = s.sympify(expression)
        terms = []
        for variable in self._jet_variables(expression):
            target, order = self.index[variable]
            h0, h1 = self._low_coefficients(self.bracket(left, target, table))
            value = self.shifted(h1, 0, order)
            if order:
                value += order * self.shifted(h0, 0, order - 1)
            terms.append(s.diff(expression, variable) * value)
        return self._finish(s.Add(*terms))
