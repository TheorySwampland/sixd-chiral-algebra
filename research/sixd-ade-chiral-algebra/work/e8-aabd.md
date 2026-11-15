# E8 AABD correlator fixes the ACD coupling

The mixed correlator with external weights \(18,8,8,12\) fixes the parameter left by [AAAD crossing](e8-aaad.md):

\[
\boxed{t=\frac{y\,C_{ACD}}{xe}=\frac{78746633}{112517388}.}
\]

It simultaneously determines \(C_{ADD}/a\) and \(yC_{BCD}/(ae)\), including their relative signs. No free parameter remains in this correlator.

This is a new exact derivation dated 2026-11-15, pending independent review. It uses the physical PBW channel list, Virasoro Ward identities, and the fixed signed data from [AAAB](e8-aaab.md), [AABB](e8-aabb-result.json), and [ABBB](e8-abbb-result.json). No principal E8 OPE coefficient is an input.

## Normalization and complete channel

Let \(A,B,C,D\) be unit-normalized real primaries of weights \(8,12,14,18\), at \(c=29768\). Set

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},\qquad e=C_{ABD},
\]

and \(A_2=a^2,X_2=x^2,Y=y^2,E_2=e^2\). These four couplings are already nonzero. The primitive \(D\) is orthogonal to lower normal-product states, so \(C_{AAD}=0\).

Consider the normalized function

\[
F(z)=\frac{\langle D(\infty)A(1)A(z)B(0)\rangle}{ae}.
\]

Its zero channel is the singular \(AB\) OPE, with output weight below twenty. The shared primary weights are \(12,14,16,18\). The weight-eight product vanishes because it contains \(C_{AAD}\). At weight eighteen, retain both the primitive \(D\) and the \(AA\) composite direction.

Use the previously computed products

\[
r_h=\frac{C_{AA}^{h}C_{AB}^{h}}{ax},
\qquad
d_h(t)=\frac{C_{AA}^{h}C_{AD}^{h}}{xe},
\]

where \(r_{18}=\rho\), and \(d_h\) is the affine function from the AAAD reconstruction. Let \(n_{16},n_{18}\) be the squared \(AA\) couplings to its normalized composite directions. The normalized zero-channel spectral products are then

\[
\begin{aligned}
P_{12}&=r_{12},\\
P_{14}&=\frac{X_2r_{14}}Y\,t,\\
P_{16}&=\frac{X_2r_{16}d_{16}(t)}{n_{16}},\\
P_{18}&=v_D+\frac{X_2\rho d_{18}(t)}{n_{18}},
\qquad v_D=\frac{C_{ADD}}a.
\end{aligned}
\]

The term \(v_D\) is the primitive contribution; the second term in \(P_{18}\) is the distinct composite contribution.

At one, the singular \(AA\) OPE has only the shared primary weights \(8,12,14\). Its products are

\[
Q_8=1,\qquad
Q_{12}=\frac{xC_{BBD}}{ae},\qquad
Q_{14}=w_{BC}:=\frac{yC_{BCD}}{ae}.
\]

The signed \(Q_{12}\) is fixed by the ABBB result. More explicitly, that result gives

\[
k_D=\frac{eC_{BBD}}{ax},
\qquad
Q_{12}=\frac{X_2}{E_2}k_D.
\]

Thus every principal-part coefficient is affine in just three unknowns: \(t,v_D,w_{BC}\). No regular weight-twenty or higher aggregate is needed.

## Rational constraints

The zero-channel Ward blocks have external pairs \((8,18),(8,12)\) and pole exponents \(h-20\). The one-channel blocks have pairs \((12,18),(8,8)\) and exponents \(h-16\).

At infinity the shared \(AD\) channel starts with \(B\) at weight twelve, giving \(F(z)=O(z^{-2})\). Its single infinity cancellation equation removes the possible \(z^{-1}\) term. There is no polynomial ambiguity.

Exchanging the two middle \(A\) insertions is implemented by dilation. The field at infinity contributes weight \(+18\), while the three finite fields contribute \(-(8+8+12)\), so the exact covariance relation is

\[
\boxed{F(z)=z^{-10}F(1/z).}
\]

Combining the infinity condition with the complete numerator identity from this equation gives a rank-three linear system in the three unknowns. Its unique solution is

\[
\begin{aligned}
t&=\frac{78746633}{112517388},\\
v_D&=
\frac{424602319087810482090648566794656869329276751853064}
{1661451063854009388366041454296150427993207684245375},\\
w_{BC}&=
\frac{178662038803330835064547793734072652184989891}
{1753911792827846830566488068189644505112769375}.
\end{aligned}
\]

Substitution makes both the infinity coefficient and the full rational covariance residual exactly zero. This is not a finite-point or truncated-series crossing test.

## Fixed quantum coefficient

The new primitive squares follow without an additional sign or branch choice:

\[
C_{ACD}^2=\frac{X_2E_2}{Y}t^2,\qquad
C_{ADD}^2=A_2v_D^2,\qquad
C_{BCD}^2=\frac{A_2E_2}{Y}w_{BC}^2.
\]

In particular,

\[
\boxed{
C_{ACD}^2=
\frac{
4986981736829204171456055802413233781969327392419952623172727
}{
17444946423939528216429141819828442880419000944756395022087500000
}.
}
\]

For scale, the three squares are

| Coupling | Squared value |
| --- | --- |
| \(C_{ACD}\) | \(0.0002858697078017745\) |
| \(C_{ADD}\) | \(0.00002560723553818456\) |
| \(C_{BCD}\) | \(0.000004521052752154533\) |

The exact fractions, complete normalized rational function, and basis-aggregated spectral products are recorded in [e8-aabd-result.json](e8-aabd-result.json). With \(a,x,y,e>0\), all three new couplings have positive sign, since the solved ratios are positive.

The primitive weight-eighteen component of the \(AC\) row is now fixed. It must be added to the separately known weight-eighteen \(AA\)-composite contribution when forming the total \(AC\) spectral coefficient. The higher weight-twenty and weight-twenty-one directions described in [e8-aaac.md](e8-aaac.md) are not determined by this calculation.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aabd.py
~~~

The [script](e8-aabd.py) reads the fixed signed inputs, builds all singular Ward coefficients with [the fast exact solver](virasoro-block-fast.py), solves the rank-three system, and verifies the two residuals. It writes the complete exact result JSON. The recorded execution took approximately \(0.27\) seconds. No calculation remains running.
