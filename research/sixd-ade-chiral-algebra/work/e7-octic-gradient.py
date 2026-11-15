"""Exact extra primitive-gradient certificate used in E7 branch selection."""

import importlib.util
import json
from pathlib import Path
import random

source = Path(__file__).with_name("exceptional-seed.py")
spec = importlib.util.spec_from_file_location("e7_octic_gradient_base", source)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

form, metric = base.linear_form(7)
degree = base.DEGREE[7]
lower = tuple(d for d in degree if d < 14)
exponent = base.monomial(lower, 14)
generator = random.Random(978814)
points, rows = [], []
for _ in range(len(exponent)+1):
    point = tuple(generator.randrange(1, 1000) for _ in range(7))
    points.append(point)
    value, derivative = base.invariant(point, form, degree)
    gradient = sum(a*b*k for a,b,k in zip(derivative[8], derivative[8], metric)) % base.PRIME
    rows.append([base.monomial_value(e, lower, value) for e in exponent]+[gradient])
determinant = base.determinant(rows)
assert determinant == 352888
record = {"prime":base.PRIME,"degree":lower,"monomial":exponent,
          "point":points,"matrix":rows,"determinant":determinant}
Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
print("E7 gradient 8,8 -> 14:",len(exponent),"decomposable columns; determinant",
      determinant,"mod",base.PRIME)
