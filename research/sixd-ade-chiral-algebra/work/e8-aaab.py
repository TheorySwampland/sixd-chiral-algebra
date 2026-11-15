# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact E8 AAAB crossing with A of weight eight and B of weight twelve."""

import importlib.util
from functools import lru_cache
from pathlib import Path
import time

import sympy as sp


source = Path(__file__).with_name("rank-four-mixed.py")
spec = importlib.util.spec_from_file_location("virasoro_block_e8_aaab", source)
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
C = 29768
z = sp.Symbol("z")


def block(h, level, left, right):
    return blocks.block(h, level, left, right, C)


@lru_cache(None)
def build_correlator(verbose=False):
    started = time.monotonic()
    ax, p12, p14, p16, p18 = sp.symbols("ax p12 p14 p16 p18")
    products = {8: ax, 12: p12, 14: p14, 16: p16, 18: p18}
    zero, one = {}, {}
    for weight in range(8, 20):
        zero[weight] = sum(
            coupling * block(h, weight - h, (8, 8), (8, 12))
            for h, coupling in products.items() if h <= weight
        )
    for weight in range(8, 16):
        one[weight] = sum(
            coupling * block(h, weight - h, (12, 8), (8, 8))
            for h, coupling in products.items() if h <= weight
        )
    # The lowest infinity AA family has weight eight, so G(z)=O(z^-8).
    equations = []
    for power in range(1, 8):
        coefficient = zero.get(20 - power, 0)
        coefficient += sum(
            (-1)**(16 - weight) * sp.binomial(power - 1, 15 - weight) * value
            for weight, value in one.items() if 16 - weight <= power
        )
        equations.append(sp.factor(coefficient))
    matrix, rhs = sp.linear_eq_to_matrix(equations, (p12, p14, p16, p18))
    solutions = sp.solve(equations, (p12, p14, p16, p18), dict=True)
    if verbose:
        print("AAAB infinity rank:", matrix.rank(), flush=True)
        print("AAAB solution:", solutions, flush=True)
    assert len(solutions) == 1
    solution = solutions[0]
    function = sum(value * z**(weight - 20) for weight, value in zero.items())
    function += sum(value * (1-z)**(weight - 16) for weight, value in one.items())
    function = sp.factor(function.subs(solution))
    inversion = sp.cancel(function - z**(-20) * function.subs(z, 1/z))
    permutation = sp.cancel(function - (z-1)**(-16) * function.subs(z, z/(z-1)))
    assert inversion == 0
    assert permutation == 0
    if verbose:
        print("AAAB full inversion residual: 0", flush=True)
        print("AAAB identical-A permutation residual: 0", flush=True)
        print("Elapsed seconds:", round(time.monotonic()-started, 3), flush=True)
    return function, solution, ax


def normalized_products(rho=None):
    """Return C_AA^h C_AB^h/(a*x), including the free weight-18 product."""
    if rho is None:
        rho = sp.Symbol("rho")
    return {
        12: -sp.Rational(15994796569250333010241903429126778471305916570646601266847,
                         66109825398604020334177325366162399883139044208131989250)
        + sp.Rational(2117216621361089425624941887645,
                      123328537509244776679310021688)*rho,
        14: -sp.Rational(71188053211782286262729599971462915409602875456582683213947,
                         468822460191030314371212226359200030814531245930731251290)
        + sp.Rational(2117216621361089425624941887645,
                      195240538441943855408189948136)*rho,
        16: -sp.Rational(662472834188427995261812715197359981084583573404707386729070873677312,
                         14802849703405492855784804457346354857161861510063957614092229528125)
        + sp.Rational(3871670941082285673963643727842147096685,
                      1007541169099523321749030952285517424188)*rho,
        18: rho,
    }


def normalized_correlator(rho=None):
    """Return <A∞ A1 A(z) B0>/(a*x) with p18/(a*x)=rho."""
    if rho is None:
        rho = sp.Symbol("rho")
    function, _, ax = build_correlator()
    return sp.factor(function.subs(sp.Symbol("p18"), ax*rho)/ax)


def products_in_u(u=None):
    """The same products in the simpler coordinate u=C_ABB/a=r12."""
    if u is None:
        u = sp.Symbol("u")
    rho = sp.Symbol("rho")
    products = normalized_products(rho)
    intercept = products[12].subs(rho, 0)
    slope = sp.diff(products[12], rho)
    replacement = (u-intercept)/slope
    return {h: sp.factor(value.subs(rho, replacement))
            for h, value in products.items()}


def correlator_in_u(u=None):
    """Compact exact G(z)/(a*x), without Ward-block recomputation."""
    if u is None:
        u = sp.Symbol("u")
    sigma = z*z-z+1
    delta = z*z*(1-z)**2
    return (
        sigma**6-sp.Rational(134066, 21125)*sigma**3*delta
        +(u+sp.Rational(2455807963031807, 594132325790250))*delta**2
    )/(z**12*(1-z)**8)


def self_squares(y2=None):
    """Existing direct self-crossing result, indexed by primary weight."""
    if y2 is None:
        y2 = sp.Symbol("Y")
    return {
        8: sp.Rational(9125335568638315327665, 45892767615177380853862)*y2
        + sp.Rational(9013716003678524943212349072768095411875,
                      95198906004945056990154156890704553910790144),
        12: sp.Rational(32318446838356921109182, 117402492156251233580127)*y2
        + sp.Rational(193660513366175588994066799342576379603145382801953125,
                      1706552815600779881650072546642903874760875551863291985008),
        14: y2,
    }


@lru_cache(None)
def aa_composite_norms(y2=None):
    """Squared AA couplings to its unique composite directions at 16 and 18."""
    if y2 is None:
        y2 = sp.Symbol("Y")
    squares = self_squares(y2)
    poles = {0: sp.Integer(1), 1: sp.Integer(0)}
    for weight in range(2, 16):
        poles[weight] = block(0, weight, (8, 8), (8, 8))
        poles[weight] += sum(
            coupling*block(h, weight-h, (8, 8), (8, 8))
            for h, coupling in squares.items() if h <= weight
        )
    norms = {}
    for weight in (16, 18):
        value = sp.Integer(weight == 16)
        value += sum(coefficient*sp.binomial(weight-h-1, weight-16)
                     for h, coefficient in poles.items())
        value -= block(0, weight, (8, 8), (8, 8))
        for h, coupling in {**squares, **norms}.items():
            value -= coupling*block(h, weight-h, (8, 8), (8, 8))
        norms[weight] = sp.factor(value)
    return norms


def composite_norms(y2=None):
    """Instant importable form of the independently reconstructed norms."""
    if y2 is None:
        y2 = sp.Symbol("Y")
    return {
        16: (sp.Integer(479514704195475472859174327973019757003351050021466224194581056)*y2
             + 1038437806730343395272325295735789637519847355193579556986429875)
        / sp.Integer(507477834768774818575103051272635781648480994258243800494256896),
        18: (sp.Integer(633480234122933025864359059585690098594800714307049486972512012234759567382377273536)*y2
             + 82025292683865241499099224656648586315722191070555607118096658924896307814428332240625)
        / sp.Integer(1236504453502133080492669074742878215547815318448653878680505516266355824930415316928),
    }


if __name__ == "__main__":
    _, solution, ax = build_correlator(verbose=True)
    rho = sp.Symbol("rho")
    products = normalized_products(rho)
    for h in (12, 14, 16):
        assert sp.cancel(solution[sp.Symbol(f"p{h}")].subs(sp.Symbol("p18"), ax*rho)/ax-products[h]) == 0
    print("Normalized mixed products:", products, flush=True)
    assert sp.cancel(normalized_correlator(rho)-correlator_in_u(products[12])) == 0
    print("Compact correlator residual: 0", flush=True)
    computed = aa_composite_norms()
    for h, value in computed.items():
        assert sp.cancel(value-composite_norms()[h]) == 0
    print("AA composite norms:", computed, flush=True)
