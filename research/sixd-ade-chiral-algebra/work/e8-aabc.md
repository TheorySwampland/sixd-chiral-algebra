# E8 AABC correlator and composite closure

The \(AABC\) correlator fixes the remaining shared \(AB\)-\(AC\) products at weights twenty and twenty-one and the signed ratio \(C_{BCC}/x\). Its weight-twenty product, combined with the existing Gram matrix, determines the entire two-dimensional composite projection of the \(AC\) OPE. Its odd weight-twenty-one product determines the corresponding \(AC\) squared coupling.

This is a new exact derivation dated 2026-11-15, pending independent review. It retains the physical PBW spectrum, Virasoro Ward identities, and the fixed correlator data in [AAAB](e8-aaab.md), [AABB](e8-aabb-result.json), [AAAC](e8-aaac.md), and [AABD](e8-aabd.md). No principal E8 coefficient is used.

## Fixed input and channel

Let \(A,B,C,D\) be the unit-normalized primaries of weights \(8,12,14,18\), at \(c=29768\), and set

\[
a=C_{AAA},\quad x=C_{AAB},\quad y=C_{AAC},\quad e=C_{ABD},
\qquad A_2=a^2,\ X_2=x^2,\ Y=y^2.
\]

Use the fixed products

\[
r_h=\frac{C_{AA}^{h}C_{AB}^{h}}{ax},
\qquad
u_h=\frac{C_{AA}^{h}C_{AC}^{h}}{ay},
\qquad
t=\frac{yC_{ACD}}{xe}
=\frac{78746633}{112517388},
\]

with \(r_{18}=\rho\). Composite multiplicities are resolved in the same \(AA\)-first basis as the earlier calculations. Let \(n_{16},n_{18}\) be the squared \(AA\) couplings to those composite directions.

Consider

\[
F(z)=\frac{\langle B(\infty)A(1)A(z)C(0)\rangle}{xy}.
\]

The singular \(AC\) channel at zero has the following normalized shared spectral products:

\[
\begin{aligned}
S_8&=1,\\
S_{12}&=\frac{A_2r_{12}r_{14}}Y,\\
S_{14}&=\frac{A_2r_{14}u_{14}}Y,\\
S_{16}&=\frac{A_2r_{16}u_{16}}{n_{16}},\\
S_{18}&=\frac{A_2\rho u_{18}}{n_{18}}+\frac{e^2t}{Y},\\
S_{20}&=s_{20},\qquad S_{21}=s_{21}.
\end{aligned}
\]

The weight-eighteen line includes both the composite and primitive \(D\) contributions. The weight-twenty-one primary is the unique odd-spin composite formed from the distinct fields \(A,B\). It is retained here because the left pair is \(AB\), unlike the identical \(AA\) pair in the previous correlator.

At one, the singular \(AA\) channel has only the shared primary weights \(8,12,14\), with products

\[
T_8=\frac{A_2r_{14}}Y,\qquad
T_{12}=\frac{t_{14}^{AA,BB}}Y,\qquad
T_{14}=v_{BC}:=\frac{C_{BCC}}x.
\]

Here \(t_{14}^{AA,BB}=yC_{BBC}\) is fixed by AABB. Thus only \(s_{20},s_{21},v_{BC}\) remain unknown, and all constraints are linear.

## Exact rational reconstruction

The zero-channel blocks use external pairs \((8,12),(8,14)\) and pole bound twenty-two. The one-channel blocks use pairs \((14,12),(8,8)\) and pole bound sixteen.

The infinity \(BA\) channel starts at \(A\), of weight eight, giving \(F(z)=O(z^{-4})\). Canceling its three possible terms \(z^{-1},z^{-2},z^{-3}\), together with the complete identical-middle-\(A\) covariance identity,

\[
F(z)=z^{12-(8+8+14)}F(1/z)
=z^{-18}F(1/z),
\]

produces a rank-three system in the three unknowns. The solution is unique:

\[
\begin{aligned}
s_{20}
&=
\frac{
142628454252339365708671869848576287714159372770117713563912342328414204167099731345663466066
}{
14982547114194365791030465481083385729498198533434572720337178153692376813690036063232421875
},\\
s_{21}
&=
-\frac{
10707814231420303123909619757313734630836250367391152
}{
1212238877193423255900905958494126185956134033203125
},\\
v_{BC}
&=
\frac{
17740602090186777118207835632633578698920913
}{
214159812590599570304207614926784777427525000
}.
\end{aligned}
\]

All three infinity residuals and the full rational covariance residual vanish exactly. The complete normalized meromorphic function is retained in [e8-aabc-result.json](e8-aabc-result.json).

The negative \(s_{21}\) is the oriented mixed product in this correlator. It is retained with that sign in every descendant subtraction; it is not a negative squared norm.

## Odd weight-twenty-one coefficient

The prior \(AB\) calculation supplies the positive squared coefficient \(b_{21}^{AB}\) for its unique weight-twenty-one primary. The \(AC\) square follows from the mixed product:

\[
\boxed{
b_{21}^{AC}
=\frac{X_2Y\,s_{21}^2}{b_{21}^{AB}}
=
\frac{
647524946442714517103719918293224532016841468909
}{
103325117131776536712646802620228367893208232421875000
}.
}
\]

It is approximately \(6.266868738381281\times10^{-6}\). The signed primitive ratio also gives

\[
C_{BCC}=xv_{BC},
\qquad
C_{BCC}^2\approx3.604016489627313\times10^{-6}.
\]

The exact square is recorded in the result JSON. With \(x>0\), the fixed \(v_{BC}>0\) determines its positive sign.

## Weight-twenty composite projection

Let \(P_{AA}\) and \(P_{AB}\) be the primary projections of the regular \(AA\) and \(AB\) coefficients at weight twenty. The established [Gram result](e8-weight20-gram-result.json) uses the composite basis

\[
\left(P_{AA},\frac{P_{AB}}{ax}\right)
\]

and gives a nonsingular matrix

\[
M=
\begin{pmatrix}
g_{11}&g_{12}\\
g_{12}&g_{22}
\end{pmatrix}.
\]

The pairings with \(P_{AC}/(ay)\) are now both fixed:

\[
b=
\begin{pmatrix}
u_{20}\\
s_{20}/A_2
\end{pmatrix}.
\]

Therefore the total composite contribution to the \(AC\) weight-twenty spectral coefficient is

\[
\boxed{
b_{20,\mathrm{comp}}^{AC}=A_2Y\,b^{\mathsf T}M^{-1}b
\approx6.869325038493207\times10^{-5}.
}
\]

It splits into the \(AA\) direction and its orthogonal \(AB\) direction:

\[
\begin{aligned}
b_{20,AA}^{AC}
&=A_2Y\frac{u_{20}^2}{g_{11}}
\approx7.342050963158369\times10^{-7},\\
b_{20,AB^\perp}^{AC}
&=A_2Y
\frac{\left(s_{20}/A_2-g_{12}u_{20}/g_{11}\right)^2}
{g_{22}-g_{12}^2/g_{11}}
\approx6.795904528861624\times10^{-5}.
\end{aligned}
\]

Their sum agrees exactly with the matrix-inverse expression. The full exact fractions and pairing vector are in the JSON. This fixes the complete composite projection, rather than only its component along the \(AA\) vector. The primitive degree-twenty coefficient is a separate direction.

## Regular weight-twenty-two projection

For the next Gram calculation, the script also extracts the first regular zero-channel primary coefficient at weight twenty-two. Its raw coefficient is the sum of the one-channel principal-part coefficients at \(z=0\). Subtracting all lower zero-channel Virasoro families gives

\[
\frac{\langle P_{AB,22},P_{AC,22}\rangle}{xy}
\approx25.21064811165401.
\]

This subtraction includes the level-one descendant of the odd weight-twenty-one product \(s_{21}\), with its actual negative sign. Applying the same extraction to the already fixed AAAC function gives

\[
\frac{\langle P_{AA,22},P_{AC,22}\rangle}{ay}
\approx16.34522088375426.
\]

Both exact rational values are recorded under the result keys

* **regular22_AB_AC_normalized_product**, with normalization \(xy\).
* **regular22_AA_AC_normalized_product**, with normalization \(ay\).

Consequently the new off-diagonal entries in the basis
\((P_{AA,22},P_{AB,22}/(ax),P_{AC,22}/(ay))\)
are the second displayed product and the first displayed product divided by \(A_2\), respectively. This supplies data for the next Gram completion without assuming its diagonal entry.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aabc.py
~~~

The [script](e8-aabc.py) reads the fixed signed data, reconstructs all singular Ward coefficients with [the fast exact solver](virasoro-block-fast.py), solves the rank-three system, and verifies full covariance. It then extracts the odd coefficient, performs the weight-twenty Gram projection, checks its exact orthogonal decomposition, and computes the two regular weight-twenty-two pairings. The recorded complete run took approximately \(0.30\) seconds. No process remains running.
