"""Replay the extra E8 primitive-gradient certificates from their exact points."""

import importlib.util
import json
from pathlib import Path

root = Path(__file__).parent
spec = importlib.util.spec_from_file_location("e8_extra_gradient_base", root / "exceptional-seed.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
form, metric = base.linear_form(8)
degree = base.DEGREE[8]
records = json.loads((root / "e8-extra-gradient.json").read_text())

for record in records:
    left, right, target = record["edge"]
    lower = tuple(d for d in degree if d < target)
    monomial = base.monomial(lower, target)
    assert record["prime"] == base.PRIME
    assert record["degree"] == list(lower)
    assert record["monomial"] == [list(value) for value in monomial]
    matrix = []
    for point in record["point"]:
        values, derivative = base.invariant(point, form, degree)
        gradient = sum(a*b*k for a,b,k in zip(derivative[left],derivative[right],metric)) % base.PRIME
        matrix.append([base.monomial_value(e,lower,values) for e in monomial]+[gradient])
    assert matrix == record["matrix"]
    determinant = base.determinant(matrix)
    assert determinant != 0 and determinant == record["determinant"]
    print(f"E8 {left},{right}->{target}: determinant={determinant} mod {base.PRIME}")
