# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.6"]
# ///
"""Weight-twelve E7 primary pairings extracted from complete rational functions."""

import importlib.util
from contextlib import redirect_stdout
import io
import json
from pathlib import Path

import sympy as s


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("e7_gram_blocks", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)

charge = 9583


def block(h, level, left=(6, 6), right=(6, 6)):
    return blocks.block(h, level, left, right, charge)


def first_row():
    X, Y, aa = s.symbols("X Y aa")
    r, v, q = s.symbols("r s q")
    k0 = s.Rational(1076044622523216113178984000, 2745805149620258838999485395069)
    k1 = s.Rational(95186726974400, 604692900635729)
    k2 = s.Rational(19006934300, 55356220497)
    alpha = s.Rational(209315479477, 128296806525)
    beta = s.Rational(93595, 65542)

    poles = {}
    cross_poles = {}
    for weight in range(12):
        poles[weight] = block(0, weight) if weight != 1 else s.Integer(0)
        cross_poles[weight] = s.Integer(0)
        for h, square, product in ((6, aa, r), (8, X, v), (10, Y, q)):
            if weight >= h:
                poles[weight] += square * block(h, weight - h)
                cross_poles[weight] += product * block(h, weight - h, (6, 8), (6, 6))

    # The origin regular coefficient comes from the other pole and, for AAAA,
    # the constant at infinity. Subtract all lower primary families at h=12.
    gram_aa = 1 + sum(poles.values()) - block(0, 12)
    gram_ab = sum(cross_poles.values())
    for h, square, product in ((6, aa, r), (8, X, v), (10, Y, q)):
        gram_aa -= square * block(h, 12 - h)
        gram_ab -= product * block(h, 12 - h, (6, 8), (6, 6))
    gram_aa = s.factor(gram_aa.subs(aa, k0 - k1 * X + k2 * Y))
    gram_ab = s.factor(gram_ab.subs(q, alpha * r + beta * v))
    assert s.Poly(gram_aa, X, Y).total_degree() == 1
    assert s.Poly(gram_ab, r, v).total_degree() == 1
    return {
        "AA_AA": gram_aa,
        "AA_AB_r": s.expand(gram_ab).coeff(r),
        "AA_AB_s": s.expand(gram_ab).coeff(v),
    }


def determinant_constraint(first):
    source = Path(__file__).with_name("e7-quantum.py")
    spec = importlib.util.spec_from_file_location("e7_gram_previous", source)
    previous = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(previous)
    previous.blocks = blocks
    with redirect_stdout(io.StringIO()):
        mixed = previous.general_mixed()

    X, V = s.symbols("x2 v2")
    U = mixed[s.Symbol("u2")]
    P = mixed[s.Symbol("p6")]
    B = mixed[s.Symbol("p8")]
    p10 = mixed[s.Symbol("p10")]
    p12 = mixed[s.Symbol("p12")]
    w12 = mixed[s.Symbol("w2")]
    k0 = s.Rational(1076044622523216113178984000, 2745805149620258838999485395069)
    k1 = s.Rational(95186726974400, 604692900635729)
    k2 = s.Rational(19006934300, 55356220497)
    alpha = s.Rational(209315479477, 128296806525)
    beta = s.Rational(93595, 65542)
    ynumerator = s.expand(P**2 + U * (k1 * X - k0))
    Y = ynumerator / (k2 * U)
    curve = s.factor(V * ynumerator - k2 * X * (alpha * P + beta * U)**2)

    g11 = first["AA_AA"].subs({s.Symbol("X"): X, s.Symbol("Y"): Y})
    # Rescale the AB coupling vector by sqrt(U/X), so every entry is rational.
    g12 = first["AA_AB_r"] * P + first["AA_AB_s"] * U
    g22 = U * w12 / X
    g13 = p12
    g23 = (s.Rational(37360, 67581) * (alpha * P + beta * U) * p10 / Y
           + s.Rational(3944835021768685812386798, 3469039968620737862023275) * U
           + s.Rational(31777683075405, 11073774745579) * U * B / X)
    g33 = (s.Rational(1196675830892, 851828826583) * B**2 / X
           + s.Rational(212735, 135162) * p10**2 / Y
           - s.Rational(110762734943806923890121199, 200433420409198187583567000) * U
           - s.Rational(10207603260645952364308974976, 201957506701161024086544870590355))
    determinant = s.cancel(g11 * g22 * g33 + 2 * g12 * g13 * g23
                           - g11 * g23**2 - g22 * g13**2 - g33 * g12**2)
    curve_polynomial = s.Poly(s.together(curve).as_numer_denom()[0], X, V).primitive()[1]
    determinant_polynomial = s.Poly(determinant.as_numer_denom()[0], X, V).primitive()[1]
    common = s.gcd(curve_polynomial, determinant_polynomial)
    print("curve, determinant and gcd degrees:", curve_polynomial.total_degree(),
          determinant_polynomial.total_degree(), common.total_degree(), flush=True)
    return {"variables": [str(X), str(V)],
            "curve": str(curve_polynomial.as_expr()),
            "determinant_numerator": str(determinant_polynomial.as_expr()),
            "common_factor": str(common.as_expr()),
            "physical": {"U": str(U), "P": str(P), "Y": str(s.factor(Y)),
                         "B": str(B), "p10": str(p10),
                         "S": str(alpha * P + beta * U)},
            "gram": [[str(s.factor(value)) for value in row]
                     for row in ((g11,g12,g13),(g12,g22,g23),(g13,g23,g33))]}


if __name__ == "__main__":
    result = first_row()
    record = {"central_charge": charge, "primary_weight": 12,
              "convention": "r=a*x, s=x*u; AA_AB is linear in r,s",
              "pairing": {name: str(value) for name, value in result.items()}}
    destination = Path(__file__).with_name("e7-primary-gram.json")
    destination.write_text(json.dumps(record, indent=2) + "\n")
    for name, value in result.items():
        print(name, "=", value, flush=True)
    constraint = determinant_constraint(result)
    Path(__file__).with_name("e7-gram-constraint.json").write_text(
        json.dumps(constraint, indent=2) + "\n")
