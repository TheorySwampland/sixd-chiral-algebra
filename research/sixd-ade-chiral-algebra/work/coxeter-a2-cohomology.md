# Global A2 deformation cohomology

For the global polynomial Coxeter PVA of type A2, the conformally homogeneous negative-\(R\) variational deformation group is one-dimensional. Its unique class changes the Virasoro central term and has additional \(R\)-decrease two. This is a complete finite enumeration in the stated grading, including the possible nonprimary cubic deformation and every polynomial coboundary; it is not a calculation only on the regular Cartan locus. The resulting class restricts nontrivially to the normal Virasoro direction at a generic reflection stratum.

This supplies the A2 pilot requested by [the global quantization target](a-cubic-normalization.md#alternative-cohomological-target). It does not prove the corresponding statement in arbitrary rank. New results dated 2026-11-15 await separate review.

## PVA and grading

Use the differential polynomial algebra

\[
A=\mathbb C[T,D T,D^2T,\ldots,W,DW,D^2W,\ldots]
\]

with

\[
\begin{aligned}
\{T_\lambda T\}_0&=DT+2\lambda T,\\
\{T_\lambda W\}_0&=DW+3\lambda W,\\
\{W_\lambda W\}_0&=6T\,DT+6\lambda T^2.
\end{aligned}
\]

The conformal weights are \(\operatorname{wt}T=2\), \(\operatorname{wt}W=3\), and \(\operatorname{wt}D=\operatorname{wt}\lambda=1\). The \(R\)-degrees are \(R(T)=2\), \(R(W)=3\), \(R(D)=R(\lambda)=0\). The bracket has conformal degree minus one and \(R\)-degree minus two.

We compute first-order bracket corrections \(Q\) that preserve the conformal degree and lower \(R\) further, modulo differential-polynomial changes of generator that preserve conformal weights and lower \(R\). The associative product and translation are fixed. This is the variational PVA deformation complex, whose second cohomology classifies these first-order deformations; see [Bakalov–De Sole–Kac, Theorem 3.12](https://arxiv.org/html/1903.12059v2#S3.SS4).

The calculation initially allows both odd and even additional \(R\)-decreases. Imposing the physical \(R\)-parity afterward gives the same nontrivial cohomology.

## Exhaustive generator ansatz

A two-cochain is determined by its values on \(T,W\), using sesquilinearity and the Leibniz rules. Negative \(R\)-degree and conformal homogeneity leave exactly thirteen scalar coefficients:

\[
Q(T,T)=c\lambda^3,
\]

\[
Q(T,W)=a_0\lambda^2T+a_1\lambda DT+a_2D^2T+d\lambda^4,
\]

\[
\begin{aligned}
Q(W,W)={}&b_0\lambda^2W+b_1\lambda DW+b_2D^2W\\
&+q_0\lambda^3T+q_1\lambda^2DT+q_2\lambda D^2T+q_3D^3T
+f\lambda^5.
\end{aligned}
\]

The reverse mixed bracket is fixed by skew symmetry; skew symmetry of the self-brackets is also imposed. In this notation the additional \(R\)-decreases are:

| Coefficient | Additional decrease |
| --- | --- |
| \(a_0,a_1,a_2,b_0,b_1,b_2\) | 1 |
| \(c,q_0,q_1,q_2,q_3\) | 2 |
| \(d\) | 3 |
| \(f\) | 4 |

There are no omitted nonlinear terms: the leading \(WW\) output has \(R=4\), so a lower output can only be \(W\), \(T\), or a scalar; the corresponding statements for \(TW\) and \(TT\) are even more restrictive. Once an output is selected, its total number of derivatives and powers of \(\lambda\) is fixed by conformal weight. No larger additional decrease is possible.

## Cocycle equation

Substitute \(\{\cdot_\lambda\cdot\}=\{\cdot_\lambda\cdot\}_0+\varepsilon Q\) into Jacobi and extract the coefficient of \(\varepsilon\). The four independent generator triples \(TTT,TTW,TWW,WWW\), together with self-skew symmetry, give a linear system of rank eleven on the thirteen coefficients. Its full solution is

\[
\begin{gathered}
d=f=a_1=a_2=b_0=0,\qquad
a_0=b_2,\qquad b_1=2b_2,\\
c=\frac43q_3,\qquad
q_0=5q_3,\qquad q_1=\frac{15}{2}q_3,\qquad
q_2=\frac92q_3.
\end{gathered}
\]

Thus the cocycle space has dimension two. In parameters \(C=c\) and \(G=b_2/2\), it is

\[
Q(T,T)=C\lambda^3,\qquad Q(T,W)=2G\lambda^2T,
\]

\[
\begin{aligned}
Q(W,W)={}&4G\lambda DW+2GD^2W\\
&+\frac{3C}{4}
\left(5\lambda^3T+\frac{15}{2}\lambda^2DT
+\frac92\lambda D^2T+D^3T\right).
\end{aligned}
\]

The [exact script](coxeter-a2-cohomology.py) forms this system from the PVA master rules. After solving, it verifies the linearized identity for all eight ordered generator triples, not only the four used to obtain the system.

## Complete coboundary calculation

Every conformally homogeneous polynomial change of generator that lowers \(R\) has the form

\[
F_T=0,\qquad F_W=GDT.
\]

There is no lower-\(R\) polynomial of weight two for \(F_T\). For \(F_W\), the only lower-\(R\) polynomial of weight three is \(DT\). Consequently this list also exhausts every negative-\(R\) one-cochain in the selected conformal degree.

For the convention

\[
(\delta F)(u_i,u_j)
=\{F_i{}_\lambda u_j\}_0+\{u_i{}_\lambda F_j\}_0
-F\!\left(\{u_i{}_\lambda u_j\}_0\right),
\]

direct computation gives

\[
(\delta F)(T,T)=0,\qquad
(\delta F)(T,W)=2G\lambda^2T,
\]

\[
(\delta F)(W,W)=4G\lambda DW+2GD^2W.
\]

This is precisely the \(G\) direction. It is the infinitesimal replacement \(W\mapsto W+\varepsilon GDT\), which changes whether the chosen cubic lift is primary. The \(C\) direction has additional \(R\)-decrease two, whereas no one-cochain of that decrease exists, so it is nonexact.

Therefore

\[
\boxed{
H^2_{\mathrm{PV}}(A,A)_{\text{conformal},\,R<0}
=\mathbb C[\mathcal C],
\qquad \deg_R\mathcal C=-2
}
\]

where “conformal” means preservation of bracket weight minus one, and the \(R\) degree is measured relative to the leading bracket. All other negative-\(R\) components in this conformal sector vanish. The same conclusion holds after requiring \(R\)-parity, since the discarded \(G\) direction was exact.

## An unobstructed PVA family

The representative integrates within ordinary PVAs. Let

\[
\{T_\lambda T\}_\varepsilon=DT+2\lambda T+\varepsilon C\lambda^3,
\qquad
\{T_\lambda W\}_\varepsilon=DW+3\lambda W,
\]

and

\[
\begin{aligned}
\{W_\lambda W\}_\varepsilon
={}&6TDT+6\lambda T^2\\
&+\varepsilon\frac{3C}{4}
\left(5\lambda^3T+\frac{15}{2}\lambda^2DT
+\frac92\lambda D^2T+D^3T\right)
+\varepsilon^2\frac{3C^2}{8}\lambda^5.
\end{aligned}
\]

All generator Jacobi identities hold exactly. The script derives the quadratic central coefficient \(3C^2/8\) from Jacobi rather than supplying it as an input.

This is a dispersive PVA family with its commutative product. It is not the normally ordered quantum \(W_3\) bracket. Its role here is to exhibit integrability of the computed infinitesimal direction.

For chiral quantization, the differential polynomial algebra is very smooth. The comparison in [Butson–Nair, Corollary 5.45](https://arxiv.org/html/2606.27341v1#S5.SS4) identifies the corresponding variational and coisson difference groups, with the usual shift from variational degree two to deformation degree one. The present calculation gives the single negative graded difference direction required by their Corollary 7.32, within the fixed conformal grading. A known graded principal \(W_3\) quantization supplies existence. Thus the order-by-order conformal graded uniqueness mechanism has one parameter in this pilot, detected by the central coefficient of \(TT\). This statement concerns the graded formal deformation category; it makes no higher-rank cohomology claim.

## Restriction to a reflection stratum

Use orthonormal Cartan coordinates \(x,y\), with the reflection acting by \(x\mapsto-x\), and put

\[
u=\frac{x^2}{2},\qquad v=y.
\]

The A2 invariant coordinates are

\[
T=u+\frac{v^2}{2},
\qquad W=\frac{6uv-v^3}{\sqrt6}.
\]

The hydrodynamic PVA becomes a product,

\[
\{u_\lambda u\}=Du+2\lambda u,\qquad
\{v_\lambda v\}=\lambda,\qquad
\{u_\lambda v\}=0.
\]

The coordinate Jacobian is \((6u-9v^2)/\sqrt6\), so these are regular étale coordinates at a generic reflection point \(u=0,v\neq0\). The Coxeter discriminant is \(4T^3-3W^2\); the reflection divisor is retained, not inverted.

At a constant jet on this divisor, the coefficient of \(\lambda^3\) in the global cocycle matrix is

\[
C\begin{pmatrix}1&0\\0&15T/4\end{pmatrix}.
\]

The normal row of the inverse coordinate Jacobian is

\[
\left(\frac{\partial u}{\partial T},\frac{\partial u}{\partial W}\right)
=\left(\frac13,\frac{\sqrt6}{9v}\right).
\]

It follows that the normal central coefficient of the restricted class is

\[
C\left(\frac19+\frac{15v^2}{8}\frac{6}{81v^2}\right)=\frac C4.
\]

This coefficient cannot be removed by a differential-polynomial primitive regular in the normal coordinate \(u\). The normal undeformed bracket vanishes when every \(u\)-jet is zero; a regular infinitesimal coordinate change contributes at most a \(\lambda\) term to the normal bracket there. Tangential derivatives do not change that conclusion because the undeformed mixed bracket vanishes. Thus a nonzero \(\lambda^3\) coefficient at this point is a genuine normal Virasoro class.

The restriction to a generic reflection stratum is therefore injective on the computed one-dimensional global sector. In contrast, [the rank-one calculation](rank-one-discriminant.md) shows that inverting the normal coordinate makes the class exact through a primitive with a pole. Restriction to the regular Cartan locus would lose the parameter.

## Limit of the rank-two result

The homogeneous A1×A1 computation in [the reflection note](reflection-cohomology.md) has two independent normal central classes and no mixed class. Together with A2, these are the two transverse rank-two root systems occurring in ADE. The same note proves parameter equality along an A2 braid for a specified Miura reflection-lift ansatz.

These facts do not prove a local-to-global theorem for an arbitrary Coxeter PVA. In higher rank, tangential rational coefficients enlarge the localized complexes, and primitives chosen separately near divisors may differ by nontrivial closed one-cochains. Free or reflexive cochain terms do not imply that their cohomology has no component invisible in codimension one: the explicit Koszul example in the reflection note demonstrates the failure.

A sufficient next lemma would give a single finite-jet rational primitive for a global cocycle whose reflection classes vanish, with no poles at any height-one prime. Normality would then extend that already compatible primitive to a polynomial one. Constructing and controlling that primitive, rather than Hartogs extension alone, is the missing global step.

## Reproduction

Run:

~~~sh
uv run research/sixd-ade-chiral-algebra/work/coxeter-a2-cohomology.py
~~~

The script completed successfully: cocycle-kernel dimension two, one exact direction, one remaining class at additional \(R\)-decrease two, all ordered generator Jacobi identities, the integrated PVA family, and the normal restriction coefficient \(C/4\).
