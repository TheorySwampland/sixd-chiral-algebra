# /// script
# dependencies = ["sympy>=1.13", "python-flint>=0.9"]
# ///
"""E7 degree-twelve external-field correlators and boundary projections."""

import importlib.util
import json
from pathlib import Path

import sympy as s


root = Path(__file__).parent
spec = importlib.util.spec_from_file_location("e7_d12_blocks", root / "virasoro-block-fast.py")
blocks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blocks)
z = s.Symbol("z")


def block(h, level, left, right):
    return blocks.block(h, level, left, right, 9583)


def coefficient(function, exponent, degree):
    return s.expand(s.series(z**exponent*function, z, 0, degree+1).removeO()).coeff(z, degree)


def pole_sum(primaries, maximum, left, right, center=0):
    return sum(value*block(h, weight-h, left, right)*(z if center==0 else 1-z)**(weight-maximum)
               for weight in range(maximum) for h,value in primaries.items() if weight>=h)


def load_data():
    X, V = s.symbols("x2 v2")
    point={X:s.Rational(1148224931277841751104,647549372363784217593175),
           V:s.Rational(3060772705878526454936576,3362204552513037092723885625)}
    gram=json.loads((root/"e7-gram-constraint.json").read_text())
    ac=json.loads((root/"e7-ac-gram.json").read_text())
    low=json.loads((root/"e7-jacobi-low.json").read_text())
    dec=json.loads((root/"e7-decuplet-data.json").read_text())
    data={key:s.factor(s.sympify(value).subs(point)) for key,value in gram["physical"].items()}
    U,P,Y,B,p10,S=[data[key] for key in ("U","P","Y","B","p10","S")]
    Xv=point[X]
    E=-s.Rational(63943397,160621980)*P+s.Rational(76680,32771)*Xv*S/Y
    G=s.Matrix([[s.factor(s.sympify(value).subs(point)) for value in row] for row in gram["gram"]])
    H=s.Matrix([s.factor(s.sympify(value).subs(point)) for value in ac["column"]])
    K=s.factor(G[1,1]-G[0,1]**2/G[0,0])
    Lh=s.factor(H[1]-G[0,1]*H[0]/G[0,0])
    Li=s.factor(G[1,2]-G[0,1]*G[0,2]/G[0,0])
    k6,k8,k10=s.symbols("k6 k8 k10")
    subs={k6:Y,k8:S,k10:S*E/U}
    solved={key:s.factor(s.sympify(value).subs(subs)) for key,value in dec["AABC"].items()}
    origin={6:solved["p"],8:solved["q"],10:solved["r"]}
    crossed={6:Y,8:S,10:S*E/U,12:solved["k12"]}
    function=pole_sum(origin,12,(8,10),(6,6))+pole_sum(crossed,14,(6,10),(6,8),1)
    aa_bc=coefficient(function,12,12)-sum(value*block(h,12-h,(8,10),(6,6)) for h,value in origin.items())
    J1=s.factor(Xv/Y*aa_bc)
    J2=s.sympify(low["AB_scaled_BC_scaled_pairing"])
    Lj=s.factor(J2-G[0,1]*J1/G[0,0])
    assert K>0
    data.update({"X":Xv,"V":point[V],"E":s.factor(E),"K":K,"Lh":Lh,"Li":Li,"Lj":Lj,
                 "G11":G[0,0],"G12":G[0,1],"AA_BC_scaled":J1,"AB_BC_scaled":J2,
                 "g2":s.factor(Xv/U*K)})
    return data


def daaa(data):
    ratio=s.Symbol("ratio")
    primaries={8:s.Integer(1),10:ratio}
    function=pole_sum(primaries,12,(6,12),(6,6))+pole_sum(primaries,12,(6,12),(6,6),1)
    numerator=s.together(function-z**-6*function.subs(z,1/z)).as_numer_denom()[0]
    expected=s.factor(data["Y"]*data["Lh"]/(data["X"]*data["K"]))
    assert s.factor(numerator)==0
    ratio_value=expected
    function=s.factor(function.subs(ratio,ratio_value))
    assert s.cancel(function-z**-6*function.subs(z,1/z))==0
    primaries={8:s.Integer(1),10:ratio_value}
    for weight in (12,14,16):
        primaries[weight]=s.factor(coefficient(function,12,weight)-sum(
            value*block(h,weight-h,(6,12),(6,6)) for h,value in primaries.items()))
    print("DAAA normalized by x*g:", primaries, flush=True)
    return function,primaries


def daab(data):
    U,P,Y,X,S,K,Lh,Li,Lj=[data[key] for key in ("U","P","Y","X","S","K","Lh","Li","Lj")]
    unknown=s.Symbol("unknown")
    origin={6:P,8:U*Li/K,10:Y*U*Lj/(X*K)}
    crossed={8:U,10:S*Lh/K,12:unknown}
    function=pole_sum(origin,12,(8,12),(6,6))+pole_sum(crossed,14,(6,12),(6,8),1)
    numerator=s.together(function-(1-z)**-8*function.subs(z,z/(z-1))).as_numer_denom()[0]
    solutions=s.solve(s.Poly(numerator,z).all_coeffs(),unknown,dict=True)
    print("DAAB weight12 solution:", solutions, flush=True)
    assert len(solutions)==1
    crossed[12]=s.factor(solutions[0][unknown])
    function=s.factor(function.subs(unknown,crossed[12]))
    assert s.cancel(function-(1-z)**-8*function.subs(z,z/(z-1)))==0
    at_one=function.subs(z,1-z)
    for weight in (14,15,16,17):
        crossed[weight]=s.factor(coefficient(at_one,14,weight)-sum(
            value*block(h,weight-h,(6,12),(6,8)) for h,value in crossed.items()))
    print("DAAB normalized by g/u:", crossed, flush=True)
    return function,crossed


def main():
    data=load_data()
    print("D12 primitive norm g2:",data["g2"],flush=True)
    f,aa=daaa(data)
    g,ab=daab(data)
    u_add=s.factor(ab[12]-data["G12"]*data["X"]*aa[12]/data["G11"])
    print("u*C_ADD:",u_add,flush=True)
    result={"normalization":"D12 unit primary orthogonal to full AA weight12 primary vector; g=C_ABD>0, u=C_ABB>0",
            "channel_convention":"DAAB primary entries are ordered block coefficients in <D(infinity) A(1) A(w) B(0)>; with two-point OPE-vector Gram they carry (-1)^h, since h_A+h_D is even",
            "data":{key:str(value) for key,value in data.items()},
            "low_coupling":{"g2":str(data["g2"]),
                            "y_h_over_x_g":str(aa[10]),
                            "x_u_i_over_g":str(s.factor(data["U"]*data["Li"]/data["K"])),
                            "y_u_j_over_g":str(s.factor(data["Y"]*data["U"]*data["Lj"]/(data["X"]*data["K"])))},
            "DAAA":{"factor":"x*g","function":str(f),"primary":{str(key):str(value) for key,value in aa.items()}},
            "DAAB":{"factor":"g/u","function":str(g),"primary":{str(key):str(value) for key,value in ab.items()}},
            "u_C_ADD":str(u_add)}
    (root/"e7-degree-twelve.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    main()
