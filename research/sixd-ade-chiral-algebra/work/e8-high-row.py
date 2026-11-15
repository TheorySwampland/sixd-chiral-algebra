# /// script
# dependencies = ["sympy"]
# ///
"""Primitive E8 Jacobi ratios and highest-row elimination coefficients."""

import sympy as s

la,mu,der=s.symbols("la mu der")
v,w=s.symbols("v w")
theta_ab=s.Rational(7,18)
theta_ac=s.Rational(7,20)
theta_bc=s.Rational(11,24)
theta_af=s.Rational(7,30)
theta_be=s.Rational(11,30)
theta_dc=s.Rational(17,30)
jacobi=((mu+theta_bc*(la+der))*(la+theta_af*der)
        -v*(la+theta_ac*(mu+der))*(mu+theta_be*der)
        -w*(la-theta_ab*(la+mu))*(la+mu+theta_dc*der))
solution=s.solve(s.Poly(jacobi,la,mu,der).coeffs(),(v,w),dict=True)
assert solution==[{v:s.Rational(5,6),w:s.Rational(3,4)}]
assert s.expand(jacobi.subs(solution[0]))==0

theta_ba=s.Rational(11,18)
theta_cd=s.Rational(13,30)
ag1=1-(2*theta_ba-1)
ag0=1-((theta_ba-1)*(theta_be-1))
bg1=1-(2*theta_ab-1)*solution[0][w]
bg0=-1-(theta_ab-1)*(theta_cd-1)*solution[0][w]
assert (ag1,ag0,bg1,bg0)==(s.Rational(7,9),s.Rational(407,540),
                           s.Rational(7,6),-s.Rational(907,720))
print("Primitive ratios B E -> G, C D -> G:",solution[0])
print("AG boundary coefficients:",ag1,ag0)
print("BG boundary coefficients:",bg1,bg0)
print("All primitive and boundary identities passed exactly.")
