# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.6"]
# ///
"""Exact elimination of necessary E7 primary-Gram and decuplet constraints."""

import json
from pathlib import Path

import sympy as s


root = Path(__file__).parent
record = json.loads((root / "e7-gram-constraint.json").read_text())
X, V = s.symbols("x2 v2")
f = s.Poly(s.sympify(record["curve"]), V, X).as_expr()
g = s.Poly(s.sympify(record["determinant_numerator"]), V, X).as_expr()
resultant = s.Poly(s.resultant(f, g, V), X).primitive()[1]
factors = s.factor_list(resultant.as_expr())[1]
print("Gram resultant degree and factor degrees:", resultant.degree(),
      [(int(s.degree(h, X)), int(m)) for h, m in factors], flush=True)
output = {"variable": str(X), "resultant": str(resultant.as_expr()),
          "factor": [[str(h), int(m)] for h, m in factors]}

physical = {name: s.sympify(value) for name, value in record["physical"].items()}
U, P, Y, S = (physical[name] for name in ("U", "P", "Y", "S"))
p10 = physical["p10"]
E = -s.Rational(63943397, 160621980) * P + s.Rational(76680, 32771) * X * S / Y
first = (P*S/U + s.Rational(3195,28172)*S*E/U
         - s.Rational(1474208921956511,2756081683275444)*Y
         - s.Rational(71884872128475,144695637768032)*S)
second = (p10 - s.Rational(323113094,881044085)*S*E/U
          - s.Rational(105740679002348785486,1292895143135031251925)*Y
          - s.Rational(246941644728381201,565646900205998845)*S)
R = (s.Rational(862294198619,740887751130)*S*E/U
     - s.Rational(57842931431315163836175259,231578204494066058386044450)*Y
     + s.Rational(13825074614827838439,19514416144103496304)*S)
third = (-s.Rational(42075,100076)*P*E/U+s.Rational(13473,28172)*E**2/U
         +s.Rational(5730589016593,9043477360502)*V
         -s.Rational(11363572911061,136102799174096)*Y
         -s.Rational(913955245232234805,9590961789157553784967)
         -X*R/Y)
decuplet = [s.Poly(s.cancel(value).as_numer_denom()[0],V,X).primitive()[1].as_expr()
            for value in (first,second,third)]
print("Decuplet equation degrees:", [s.Poly(p,X,V).total_degree() for p in decuplet], flush=True)
output["decuplet"] = [str(p) for p in decuplet]
constraints = [f,g] + decuplet
first_basis = s.groebner([f]+decuplet,V,X,order="lex")
gram_remainder = first_basis.reduce(g)[1]
groebner = (first_basis if gram_remainder == 0 else
            s.groebner(list(first_basis)+[gram_remainder],V,X,order="lex"))
print("Groebner basis degrees:", [(s.degree(p,V),s.degree(p,X)) for p in groebner], flush=True)
output["groebner"] = [str(p) for p in groebner]
output["nonlinear_factor_test"] = []
for factor, multiplicity in factors:
    degree = s.degree(factor,X)
    if degree == 2:
        discriminant = s.discriminant(factor,X)
        assert discriminant < 0
        output["nonlinear_factor_test"].append({"degree":2,"discriminant":str(discriminant)})
    elif degree == 3:
        coefficient_sign = [int(s.sign(value)) for value in s.Poly(factor,X).all_coeffs()]
        assert len(set(coefficient_sign)) == 1 and coefficient_sign[0] != 0
        output["nonlinear_factor_test"].append({"degree":3,"coefficient_sign":coefficient_sign})

candidates = []
for h, multiplicity in factors:
    if s.degree(h,X) != 1:
        continue
    x_value = s.solve(h,X)[0]
    one_variable = s.Poly(f.subs(X,x_value),V)
    for constraint in constraints[1:]:
        one_variable = s.gcd(one_variable,s.Poly(constraint.subs(X,x_value),V))
    fiber = s.factor_list(one_variable.as_expr())[1]
    if x_value > 0:
        assert all(s.degree(v_factor,V)==1 for v_factor,exponent in fiber)
        assert len(fiber)==1
    for v_factor, exponent in fiber:
        if s.degree(v_factor,V) != 1:
            continue
        v_value = s.solve(v_factor,V)[0]
        point = {X:x_value,V:v_value}
        values = {"X":x_value,"V":v_value,
                  "U":s.cancel(U.subs(point)),"Y":s.cancel(Y.subs(point))}
        admissible = all(value.is_positive is True for value in values.values())
        matrix = s.Matrix([[s.sympify(value).subs(point) for value in row]
                           for row in record["gram"]])
        minor = s.cancel(matrix[:2,:2].det())
        print("Rational candidate:", values, "positive:",admissible,flush=True)
        candidates.append({"value":{name:str(value) for name,value in values.items()},
                           "positive":admissible,"first_minor":str(minor)})
output["rational_candidate"] = candidates
(root / "e7-gram-resultant.json").write_text(json.dumps(output,indent=2)+"\n")
