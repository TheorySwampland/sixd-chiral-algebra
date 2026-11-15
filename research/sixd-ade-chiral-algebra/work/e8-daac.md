# E8 DAAC correlator and the AD simple-pole boundary

The complete \(DAAC\) correlator fixes the signed \(CCD\) coupling. Its regular coefficients, together with those of the already fixed \(AABD\) function, resolve the primary weight-twenty-five component of \(A_{(0)}D\) in the known two-dimensional \(AB/AC\) composite basis.

This is a new exact deduction dated 2026-11-15, pending independent review. It uses the physical PBW spectrum, Virasoro Ward identities, the previously fixed mixed OPE data, and the [weight-twenty-five Gram matrix](e8-boundary25-gram-result.json). No principal E8 structure constant is imported.

## Normalization

Let \(A,B,C,D,E\) be unit-normalized real primitive primaries of weights \(8,12,14,18,20\). Set

\[
a=C_{AAA},\quad x=C_{AAB},\quad y=C_{AAC},\quad
e=C_{ABD},\quad d=C_{ACD},\quad g=C_{BBE}.
\]

Choose the established phase convention \(a,x,y,e,g>0\). The previous [AABD result](e8-aabd.md) fixes

\[
t=\frac{yd}{xe}=\frac{78746633}{112517388}>0,
\]

so \(d>0\). Write \(A_2=a^2,X_2=x^2,Y=y^2,E_2=e^2\).

The new normalized function is

\[
F(z)=\frac{\langle D(\infty)A(1)A(z)C(0)\rangle}{ad}.
\]

All divisions are by already established nonzero quantities.

## Lower composite data

Use the known normalized products

\[
r_h^{AB}=\frac{C_{AA}^{h}C_{AB}^{h}}{ax},\qquad
r_h^{AC}=\frac{C_{AA}^{h}C_{AC}^{h}}{ay},\qquad
r_h^{AD}=\frac{C_{AA}^{h}C_{AD}^{h}}{xe},
\]

from [AAAB](e8-aaab.md), [AAAC](e8-aaac.md), and [AAAD](e8-aaad.md), with its parameter \(t\) now fixed. Let \(n_{16},n_{18}\) be the \(AA\) composite norms.

The regular weight-twenty and weight-twenty-one coefficients of the AABD function are extracted before forming the new correlator. Denote them by

\[
u_h=\frac{\langle AB_h,AD_h\rangle_{\mathrm{oriented}}}{ae}.
\]

At even weight twenty, this is the ordinary primary-space pairing. At odd weight twenty-one, its orientation is kept exactly as it occurs in
\(\langle D(\infty)A(1)A(z)B(0)\rangle/(ae)\).

The composite weight-twenty basis is

\[
\mathcal E_{20}=
\left(AA_{20},\frac{AB_{20}}{ax}\right),
\]

with known nonsingular Gram matrix \(G_{20}\). The pairings with \(AD_{20}/(xe)\) and \(AC_{20}/(ay)\) are

\[
v_{AD}=
\begin{pmatrix}r_{20}^{AD}\\u_{20}/X_2\end{pmatrix},
\qquad
v_{AC}=
\begin{pmatrix}r_{20}^{AC}\\s_{20}^{AABC}/A_2\end{pmatrix}.
\]

Their normalized composite pairing is \(v_{AD}^{T}G_{20}^{-1}v_{AC}\). The primitive degree-twenty pairing is separate and is fixed by the signed \(ADE\) and \(ACE\) data in [AABE](e8-aabe.md).

## Complete singular channel

The zero \(AC\) channel has output weight below twenty-two. The normalized primary products are

\[
\begin{aligned}
S_{12}&=\frac{r_{14}^{AB}}t,\\
S_{14}&=r_{14}^{AC},\\
S_{16}&=\frac{Y\,r_{16}^{AD}r_{16}^{AC}}{t\,n_{16}},\\
S_{18}&=\frac{C_{ADD}}a+
\frac{Y\,r_{18}^{AD}r_{18}^{AC}}{t\,n_{18}},\\
S_{20}&=\frac Yt\,v_{AD}^{T}G_{20}^{-1}v_{AC}
+\frac{C_{ADE}C_{ACE}}{ad},\\
S_{21}&=\frac Yt\,\frac{u_{21}s_{21}^{AABC}}{n_{AB,21}}.
\end{aligned}
\]

The weight-eight product vanishes because \(C_{AAD}=0\). The weight-eighteen and weight-twenty lines explicitly retain both primitive and composite contributions. The odd weight-twenty-one product is obtained from the common one-dimensional \(AB\) composite direction, whose norm \(n_{AB,21}\) is known.

The primitive term at weight twenty is evaluated without square-root ambiguity. In the AABE conventions,

\[
t_E=\frac{aC_{ACE}}{yg},\qquad
v_D^{AABE}=\frac{eC_{ADE}}{xg},
\]

so

\[
\frac{C_{ADE}C_{ACE}}{ad}
=\frac{v_D^{AABE}t_E\,Yg^2}{A_2E_2t}.
\]

At one, the singular \(AA\) channel has just three nonzero shared primary products:

\[
T_8=1,\qquad
T_{12}=\frac{w_{BC}^{AABD}}t,\qquad
T_{14}=w_{CCD}:=\frac{yC_{CCD}}{ad}.
\]

Here \(w_{BC}^{AABD}=yC_{BCD}/(ae)\) is fixed. Thus \(w_{CCD}\) is the only unknown.

## CCD coupling from rational crossing

The zero-channel Ward pairs are \((8,18),(8,14)\), with pole bound twenty-two. The one-channel pairs are \((14,18),(8,8)\), with pole bound sixteen.

The infinity \(AD\) channel starts at the weight-twelve field \(B\), so \(F(z)=O(z^{-2})\). Canceling the possible \(z^{-1}\) coefficient fixes the unknown. Its coefficient in that equation is \(-5\), the nonzero level-one Ward coefficient of the weight-fourteen channel.

The solution is

\[
\boxed{
w_{CCD}
=-\frac{
193467961231801532354907879312602382
}{
2507553533013759471091441261749963625
}.
}
\]

The complete meromorphic function then obeys

\[
F(z)=z^{18-(8+8+14)}F(1/z)
=z^{-12}F(1/z)
\]

identically. This full covariance is an additional check on the already fixed primitive, composite, and odd-channel products used in its reconstruction.

The coupling has negative sign in the selected phase convention, and

\[
\boxed{
C_{CCD}^2
=
\frac{
3909936555615986580673540999270871485628399611593575112761842899240308913
}{
8764773691865449548902336095971626021583811740515226960244613858459687500000000
}
}
\]

is approximately \(4.460966926327810\times10^{-7}\).

## Complete subtraction through weight twenty-five

Extract the regular zero-channel coefficients of the AABD function at weights \(20,\ldots,25\), and of DAAC at weights \(22,\ldots,25\). At each successive weight, subtract every lower primary family and its exact Virasoro descendants, including the odd families at twenty-one and twenty-three and the full aggregate at twenty-four.

There is no missing primitive degree-twenty-four contribution in these pairings: the regular \(AB\) and \(AC\) coefficient states are lower-generator composites and are orthogonal to that new primitive field. The weight-twenty-four terms nevertheless remain as full composite aggregates during the subtraction.

The final oriented products are

\[
\begin{aligned}
u_{25}
&=
\frac{\langle AB_{25},AD_{25}\rangle_{\mathrm{oriented}}}{ae}\\
&=
\frac{
1604806835546085911544073001980654961090996952833667247
}{
45658496678913022737002409290801370311601491647828125
},\\
q_{25}
&=
\frac{\langle AC_{25},AD_{25}\rangle_{\mathrm{oriented}}}{ad}\\
&=
\frac{
38256540336584977888227536048427695071009537726457637
}{
1650401302874700621527235595501475877601252527671875
}.
\end{aligned}
\]

Every intermediate coefficient in these two subtraction sequences is retained in [e8-daac-result.json](e8-daac-result.json), so the weight-twenty-five projection does not rely on omitting uncomputed lower aggregates.

## Simple-pole primary coordinate

The weight-twenty-five primary space is two-dimensional. The [boundary Gram calculation](e8-boundary25-gram-result.json) gives a nonsingular matrix \(G_{25}\) for

\[
\mathcal E_{25}=
\left(\frac{AB_{25}}{ax},\frac{AC_{25}}{ay}\right).
\]

Use the raw primary projections

\[
AB_{25}=\Pi_{\mathrm{prim}}A_{(-6)}B,\qquad
AC_{25}=\Pi_{\mathrm{prim}}A_{(-4)}C,\qquad
AD_{25}=\Pi_{\mathrm{prim}}A_{(0)}D.
\]

The pairings with \(AD_{25}/(xe)\) are

\[
b_{25}=
\begin{pmatrix}
u_{25}/X_2\\
tq_{25}/Y
\end{pmatrix}.
\]

There is no additional minus sign in these entries. As at weight twenty-one, reversing the two even external fields changes the raw odd primary by a minus sign, while its chiral two-point coefficient differs by the opposite sign from the positive descendant Gram convention. The oriented functions above therefore give the displayed Gram pairings.

Solving \(G_{25}c_{25}=b_{25}\) gives

\[
\boxed{
\begin{aligned}
(c_{25})_1&=
\frac{
8096798804112731432912498310198536384360538539563278125
}{
523767952766610441743344765638567508446655394914440212570112
},\\
(c_{25})_2&=
\frac{
9564811202547626252226327427846031893779016365625
}{
290703225771949397513126375041160013825899280499298304
}.
\end{aligned}
}
\]

Consequently the primary part of the actual \(AD\) simple pole is fully determined:

\[
\Pi_{\mathrm{prim}}A_{(0)}D
=xe\left(
(c_{25})_1\frac{AB_{25}}{ax}
+(c_{25})_2\frac{AC_{25}}{ay}
\right).
\]

Both coordinate equations have exact zero residual. The corresponding physical Gram norm is approximately \(1.214602081385557\times10^{-6}\), with its exact value in the result JSON. This establishes the primary boundary component; descendant terms are governed by the lower singular families.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-daac.py
~~~

The [script](e8-daac.py) constructs the complete known \(AD\)-\(AC\) singular products, solves the single infinity equation, verifies full covariance, performs both sequential regular subtractions through weight twenty-five, and solves the two-dimensional boundary Gram system. The recorded run completed in approximately \(0.36\) seconds. All stated residuals vanish, and no process remains running.
