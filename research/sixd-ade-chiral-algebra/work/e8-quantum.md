# E8 parameter selection from mixed correlators

The subsequent [complete E8 identification](e8-identification.md) extends this initial parameter calculation to every generating OPE. This note retains the finite reconstruction and its original scope.

The complete \(AAAB\) and \(AABB\) meromorphic correlators fix the remaining weight-eight self-OPE parameter:

\[
\boxed{
(C_{88}^{14})^2
=\frac{1880356059029934077380976948485134659535}
{1257216856700929843575811328673956793682112}.
}
\]

Together with the earlier self correlator, they determine the complete singular \(AA\) and \(AB\) OPEs, where \(A\) and \(B\) are the primitive fields of weights eight and twelve. They also determine the projections of \(BB\) onto every primary direction visible to \(AA\) below weight twenty-four. They do not yet determine every strong-generator interaction, so the full E8 algebra identification is not claimed.

This new derivation, dated 2026-11-15, awaits independent review. It uses the established physical PBW spectrum, \(c=29768\), the real positive-norm primitive normalization, and the nonzero gradient coupling. No principal E8 structure constant is supplied to the calculation.

## Input from the first two correlators

Let \(A,B,C,D\) be primitive Virasoro-primary fields of weights \(8,12,14,18\), and write

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},\qquad Y=y^2.
\]

The [direct self correlator](e8-direct-self.md) gives positive affine functions

\[
a^2=A_2(Y),\qquad x^2=X_2(Y).
\]

The gradient argument gives \(Y>0\), and the self equations give \(a,x\ne0\).

Let \(P,Q\) be the unique double-\(A\) primary directions at weights sixteen and eighteen, with unit normalization. Choose \(D\) orthogonal to lower-generator normal products and descendants. Its \(AA\) coefficient is then zero, since the regular weight-eighteen \(AA\) coefficient is such a normal product.

The [mixed \(AAAB\) reconstruction](e8-aaab.md) gives

\[
r_h(\rho)=\frac{C_{AA}^{h}C_{AB}^{h}}{ax},
\qquad h=12,14,16,18,
\qquad r_{18}=\rho.
\]

The other three \(r_h\) are explicit affine functions of \(\rho\). Both full identical-\(A\) crossing identities hold for this one-parameter family. The same note calculates

\[
n_{16}(Y)=(C_{AAP})^2,\qquad
n_{18}(Y)=(C_{AAQ})^2.
\]

Each is a positive affine function on \(Y\geq0\). Thus the following divisions by \(Y,n_{16},n_{18}\), and \(ax\) lose no physical branch.

## Complete mixed channel

Consider

\[
H(z)=\langle A(\infty)B(1)B(z)A(0)\rangle.
\]

Below weight twenty, the complete nonvacuum primary list is

\[
A_8,\quad B_{12},\quad C_{14},\quad P_{16},
\quad Q_{18},\quad D_{18}.
\]

It follows from the physical PBW character; the double-\(A\) contribution to the primary-counting series is \(q^{16}/(1-q^2)\) in this range. At zero, the \(AB\) spectral coefficients are therefore

\[
\begin{aligned}
s_8&=X_2,\\
s_{12}&=A_2r_{12}^2,\\
s_{14}&=\frac{A_2X_2r_{14}^2}{Y},\\
s_{16}&=\frac{A_2X_2r_{16}^2}{n_{16}},\\
s_{18}&=\frac{A_2X_2\rho^2}{n_{18}}+(C_{AB}^{D})^2.
\end{aligned}
\]

The two weight-eighteen families have identical Virasoro blocks and can initially be represented by the single unknown \(s_{18}\).

At one, the crossed \(AA\)-\(BB\) channel has the vacuum and primary weights

\[
8,\ 12,\ 14,\ 16,\ 18,\ 20,\ 22.
\]

For each such weight define

\[
t_h=\sum_{\text{orthonormal primary }E\text{ of weight }h}
C_{AAE}C_{BBE}.
\]

This notation allows multiplicities at higher weights and does not replace them by a presumed one-dimensional primary space. Odd weights do not contribute because the identical \(AA\) pair has zero coupling to odd-weight primaries. The lower gaps follow from the PBW spectrum. The first crossed coefficient is already known by cyclicity:

\[
t_8=a\,C_{ABB}=A_2r_{12}.
\]

The other six \(t_h\) remain linear unknowns at this stage.

## Rational reconstruction and elimination

Virasoro Ward blocks determine all descendants. The exact principal-part ansatz is

\[
H(z)
=\sum_{w=8}^{19}p_w z^{w-20}
+\sum_{w=0}^{23}q_w(1-z)^{w-24},
\]

with

\[
p_w=\sum_{h\leq w}s_h\,
\mathcal B_{h,w-h}\bigl((12,8),(12,8)\bigr),
\]

\[
q_w=\mathcal B_{0,w}\bigl((8,8),(12,12)\bigr)
+\sum_{h\leq w}t_h\,
\mathcal B_{h,w-h}\bigl((8,8),(12,12)\bigr).
\]

The vacuum level-one block is zero. The \(s_h\) and \(t_h\) sums run over their respective lists above.

The lowest \(AB\) weight is eight, so conformal covariance gives \(H(z)=O(z^{-12})\) at infinity. There is no polynomial ambiguity. Cancelling the eleven powers \(z^{-1},\ldots,z^{-11}\) gives a linear system of rank eleven in the twelve spectral coefficients \(s_h,t_h\).

After inserting the known \(s_8,s_{12},s_{14},s_{16},t_8\), the seven remaining linear unknowns are

\[
s_{18},\quad t_{12},t_{14},t_{16},t_{18},t_{20},t_{22}.
\]

Their coefficient matrix has rank seven. Its left kernel yields four rational equations in \(Y,\rho\). Clearing the nonzero physical denominators gives four polynomials of bidegree at most \((2,3)\) in \((\rho,Y)\).

Exact Gröbner elimination contains, up to nonzero rational factors,

\[
Y\,n_{16}(Y)(Y-Y_*)=0,
\qquad
Y\,n_{16}(Y)(\rho-\rho_*)=0,
\]

where

\[
Y_*=
\frac{1880356059029934077380976948485134659535}
{1257216856700929843575811328673956793682112},
\]

\[
\rho_*=
\frac{20682825813961892672547624066545764678462531403639426193408}
{1466721726702308521415970486964305514480784457943518509375}.
\]

The physical conditions \(Y>0\) and \(n_{16}(Y)>0\) therefore force this unique point. Substitution satisfies the remaining Gröbner equation and all four original rational constraints. It also makes all eleven infinity equations vanish after the seven eliminated products are recovered.

The reconstructed full function satisfies

\[
H(z)=z^{-24}H(1/z)
\]

identically as a rational function. This exact check is separate from the finite infinity coefficients used in the solve.

## Fixed quantum coefficient

The three weight-eight self couplings are

| Coupling square | Exact value |
| --- | --- |
| \(a^2\) | \(\displaystyle\frac{29539314980352372883401025}{75340298922270661774489974784}\) |
| \(x^2\) | \(\displaystyle\frac{953509771192143209350557215336823177155}{1815512035862549525547147187341569316154656}\) |
| \(y^2\) | \(\displaystyle\frac{1880356059029934077380976948485134659535}{1257216856700929843575811328673956793682112}\) |

Their approximate values are \(0.000392078547642\), \(0.000525201569781\), and \(0.001495649735372\).

In the simpler mixed coordinate \(u=r_{12}=C_{ABB}/a\), the solution is

\[
u_*=
\frac{318224728775955352501142261}
{2273754905020941077393726250}.
\]

Subtracting the now-known \(Q\) exchange from \(s_{18}\) gives

\[
\boxed{
(C_{8,12}^{18})^2
=\frac{3806981022881574789257575995175641909921234725951311214889}
{2290516342185890594131245978401449391038744255753240573437500}
>0.
}
\]

Its value is approximately \(0.001662062371163215\), independently confirming nonvanishing of this gradient edge at the level of exact quantum coefficients.

Choose \(a,x,y>0\) by field signs, and choose the signs of \(P,Q,D\) to make their \(AA\), \(AA\), and \(AB\) coefficients positive respectively. The signed mixed products in the \(AAAB\) solution then fix the signs of every other singular \(AB\) coefficient. Together with Ward descendants, this determines all singular coefficients in \(AA\) and \(AB\).

The exact remaining coefficients are stored in [e8-aabb-result.json](e8-aabb-result.json). In that file the weight-eighteen \(AB\) spectral entry is the aggregate of \(Q,D\); their separate squared values are recorded explicitly. The \(AA\)-\(BB\) entries at each weight are projected products \(t_h\), not a claim that all \(BB\) primary coefficients at that weight have been determined.

## Reproduction and remaining scope

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aabb.py
~~~

The [script](e8-aabb.py) constructs the complete rational ansatz, performs the two exact linear eliminations and Gröbner solve, selects the sole physical point, recovers the seven spectral products, checks every infinity equation and the full inversion identity, and separates the positive primitive weight-eighteen square. The recorded full execution completed in about 1.3 seconds.

It uses [virasoro-block-fast.py](virasoro-block-fast.py), which replaces dense symbolic inverses by cached exact FLINT solves. The new helper passed five exact comparisons with the established Ward routine, including the odd-central-charge E7 convention, and its largest E8 vacuum Gram matrix here has dimension 253 at level twenty-three. Its exact solve residual was zero.

The algebra is already weakly generated by \(T,A\), but these fixed correlators do not constitute a proved universal presentation for that generating set. The [two-row propagation criterion](e6-seed-propagation.md#other-exceptional-application) still requires comparison of the remaining \(A,B\) rows against a principal candidate, or complete seed correlators through the stated thirteen-insertion bound. In particular, the projected \(BB\) data above do not determine its components orthogonal to every \(AA\) channel.
