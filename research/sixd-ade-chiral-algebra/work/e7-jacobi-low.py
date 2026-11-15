# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""E7 ABB Jacobi projected onto the weight-ten primary.

The fixed low point and existing weight-twelve Gram data determine the
missing BB/AC contraction at weight fourteen and AB/BC contraction at
weight twelve. No principal-W OPE data are used.
"""

import importlib.util
import json
from pathlib import Path

import sympy as s


root = Path(__file__).parent
spec = importlib.util.spec_from_file_location("e7_jacobi_block", root / "virasoro-block-fast.py")
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)


def block(h, level, left, right):
    if level < 0:
        return s.Integer(0)
    return blocks.block(h, level, left, right, 9583)


def projection(m, n, first, second):
    assert m+n == 10
    lhs = sum(
        coefficient*block(h, 15-n-h, (6,10), (8,8))
        for h,coefficient in first.items()
    )-sum(
        coefficient*block(h, 13-m-h, (8,10), (6,8))
        for h,coefficient in second.items()
    )
    rhs = sum(
        s.binomial(m,j)*(-1)**(m+n-j+1)*sum(
            coefficient*block(h, 13-j-h, (8,10), (6,8))
            for h,coefficient in second.items()
        )
        for j in range(m+1)
    )
    return s.factor(lhs-rhs)


def main():
    X,V=s.symbols("x2 v2")
    point={X:s.Rational(1148224931277841751104,647549372363784217593175),
           V:s.Rational(3060772705878526454936576,3362204552513037092723885625)}
    gram_record=json.loads((root/"e7-gram-constraint.json").read_text())
    ac_record=json.loads((root/"e7-ac-gram.json").read_text())
    data={name:s.factor(s.sympify(value).subs(point))
          for name,value in gram_record["physical"].items()}
    x2=point[X]
    U,P,Y,S,B,p10=[data[name] for name in ("U","P","Y","S","B","p10")]
    E=-s.Rational(63943397,160621980)*P+s.Rational(76680,32771)*x2*S/Y
    R=(s.Rational(862294198619,740887751130)*S*E/U
       -s.Rational(57842931431315163836175259,231578204494066058386044450)*Y
       +s.Rational(13825074614827838439,19514416144103496304)*S)
    G=s.Matrix([[s.factor(s.sympify(value).subs(point)) for value in row]
                for row in gram_record["gram"]])
    H=s.Matrix([s.factor(s.sympify(value).subs(point)) for value in ac_record["column"]])
    p12=s.factor((G[2,:2]*G[:2,:2].inv()*H[:2,0])[0]/U)
    p14,q12=s.symbols("p14 q12")
    # Divide all trilinear products by the nonzero common factor u*y.
    first={6:s.Integer(1),8:B*S/(U*Y),10:p10*E/(U*Y),12:p12,14:p14}
    second={6:x2*S/(U*Y),8:p10/Y,10:x2*S*R/(U*Y**2),12:q12}
    equations=[projection(m,10-m,first,second) for m in range(11)]
    matrix,rhs=s.linear_eq_to_matrix(equations,(p14,q12))
    assert matrix.rank()==2
    solution=s.solve(equations,(p14,q12),dict=True)
    assert len(solution)==1
    solution=solution[0]
    assert all(s.factor(eq.subs(solution))==0 for eq in equations)
    pivot_rows=[]
    for i in range(11):
        if len(pivot_rows)==2:
            break
        if matrix[pivot_rows+[i],:].rank()>len(pivot_rows):
            pivot_rows.append(i)
    determinant=s.factor(matrix[pivot_rows,:].det())

    # Existing CAAA and AABC functions give the other two weight-14
    # contractions of the scaled AC vector with the composite plane.
    caaa_primaries={6:P,8:x2*S/Y,10:E}
    caaa_poles={
        h:sum(coefficient*block(p,h-p,(6,10),(6,6))
              for p,coefficient in caaa_primaries.items() if h>=p)
        for h in range(6,12)
    }
    h14_1=sum(coefficient*s.binomial(13-h,2) for h,coefficient in caaa_poles.items())
    h14_1-=sum(coefficient*block(p,14-p,(6,10),(6,6))
               for p,coefficient in caaa_primaries.items())
    h14_1-=H[0]*block(12,2,(6,10),(6,6))
    origin_primaries={6:P*S/Y,8:U*p10/Y,10:U*R/Y}
    crossed_primaries={6:U,8:U*S/Y,10:S*E/Y,12:H[1]}
    h14_2=sum(coefficient*block(p,h-p,(8,10),(6,6))
               for h in range(6,12) for p,coefficient in origin_primaries.items() if h>=p)
    h14_2-=sum(coefficient*block(p,14-p,(6,10),(6,8))
                for p,coefficient in crossed_primaries.items())
    h14=s.Matrix([h14_1,h14_2,U*solution[p14]]).applyfunc(s.factor)
    grams=json.loads((root/"e7-positive-gram.json").read_text())
    selected=next(item for item in grams if s.sympify(item["X"])==x2)
    G14=s.Matrix([[s.sympify(value) for value in row] for row in selected["gram14"]])
    coordinate14=(G14.inv()*h14).applyfunc(s.factor)
    norm14=s.factor((h14.T*coordinate14)[0])
    primitive_bb14=s.factor(G14[2,2]-(G14[2,:2]*G14[:2,:2].inv()*G14[:2,2])[0])
    primitive_cross14=s.factor(h14[2]-(G14[2,:2]*G14[:2,:2].inv()*h14[:2,0])[0])
    raw_ace=s.factor(Y*primitive_cross14/(x2*primitive_bb14))
    decuplet=json.loads((root/"e7-decuplet-data.json").read_text())
    expected_norm=s.factor(U/Y*s.sympify(decuplet["ACCA"]["q14"]).subs({
        s.Symbol("Y"):Y,s.Symbol("V"):point[V],
        s.Symbol("E2"):E**2/U,s.Symbol("AE"):P*E/U}))
    assert s.factor(norm14-expected_norm)==0
    result={
        "normalization":"All contractions divided by u*y; A6,B8,C10 are unit primaries",
        "point":{"X":str(point[X]),"V":str(point[V])},
        "known_BB12_AC12_over_uy":str(p12),
        "BB14_AC14_over_uy":str(solution[p14]),
        "AB12_BC12_over_uy":str(solution[q12]),
        "AC_scaled_BB14_pairing":str(s.factor(U*solution[p14])),
        "AB_scaled_BC_scaled_pairing":str(s.factor(U*solution[q12])),
        "pivot_m":pivot_rows,
        "pivot_determinant":str(determinant),
        "residual_count":len(equations),
        "AC_scaled_weight14_column":[str(value) for value in h14],
        "AC_scaled_weight14_coordinate":[str(value) for value in coordinate14],
        "AC_scaled_weight14_norm":str(norm14),
        "BB_primitive14_norm":str(primitive_bb14),
        "BB_AC_scaled_primitive14_cross":str(primitive_cross14),
        "rational_primary_basis":"A'=A/u, B'=x B/u^2; C'=primitive(A'_(1)A'), E'=primitive(B'_(1)B')",
        "A_C_to_E_rational_basis":str(raw_ace),
    }
    (root/"e7-jacobi-low.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    print("All eleven projected Jacobi residuals vanish exactly.")


if __name__=="__main__":
    main()
