# /// script
# dependencies = ["sympy"]
# ///
"""Exact low-degree test of a proposed scalar Dunkl/Fischer pairing."""

import sympy as s


def calculate(rank_parameter: int):
    count = s.Integer(rank_parameter)
    x = s.symbols(f"x0:{rank_parameter}")
    coupling = s.symbols("k")
    mean = sum(x) / count
    y = [v - mean for v in x]
    quadratic = s.expand(sum(v**2 for v in y))
    cubic = s.expand(sum(v**3 for v in y))

    def dunkl(polynomial, index):
        value = s.diff(polynomial, x[index])
        for other in range(rank_parameter):
            if other == index:
                continue
            reflected = polynomial.xreplace(
                {x[index]: x[other], x[other]: x[index]}
            )
            value += coupling * s.cancel(
                (polynomial - reflected) / (x[index] - x[other])
            )
        return s.expand(value)

    stress_norm = sum(
        dunkl(dunkl(quadratic, i), i) for i in range(rank_parameter)
    ) / 4
    cubic_norm = sum(
        dunkl(dunkl(dunkl(cubic, i), i), i)
        for i in range(rank_parameter)
    )
    expected_stress = (count - 1) * (1 + count * coupling) / 2
    expected_cubic = (
        3 * (count - 1) * (count - 2) / count
        * (1 + count * coupling) * (2 + count * coupling)
    )
    assert s.expand(stress_norm - expected_stress) == 0
    assert s.expand(cubic_norm - expected_cubic) == 0
    charge = 4 * count**3 - 3 * count - 1
    calibrated = s.factor(cubic_norm.subs(coupling, 4 * (count + 1)))
    principal = 6 * charge * (count - 2) * (count + 1)**2 / count
    assert s.factor(calibrated - principal) == 6 * charge * count * (count - 2)
    print(
        f"N={count}: stress={charge / 2}, "
        f"Dunkl cubic={calibrated}, required cubic={principal}"
    )


for rank_parameter in (3, 4, 5):
    calculate(rank_parameter)

print("Both polynomial norm formulas and their mismatch passed exactly.")
