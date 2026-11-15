# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact scalar identities for the first two E8 middle-row stages."""

import sympy as s

n=s.symbols("n",integer=True)
delta=s.Rational(7,20)
beta=s.Rational(7,18)
odd=s.factor(1-(n-1)*(delta*(n+1)-1)/2)
even=s.factor(-1-(n-1)*(delta*(n+1)-1)/2)
assert s.factor(odd+(n+1)*(7*n-27)/40)==0
assert s.discriminant(s.together(even*40),n)==-1084
K,J,dK=s.symbols("K J dK")
cc1=2*delta*K
cc0=2*(delta-1)*J+2*delta*dK
solution=s.solve(cc0-s.Rational(1,2)*cc1.subs(K,dK),J)
assert solution==[s.Rational(7,26)*dK]
bd_even=s.factor(-beta*(n+1))
bd_odd=s.factor(2-beta*(n+1))
assert s.factor(bd_odd-(29-7*n)/18)==0
print("AE/CC determinant for odd n:",odd)
print("AE/CC determinant for even n:",even)
print("Simple-pole difference:",solution[0])
print("BD determinant for even/odd n:",bd_even,bd_odd)
print("All exact middle-row scalar identities passed.")
