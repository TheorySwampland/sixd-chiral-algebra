# E8 AC composite projection

The mixed \(AAAC\) and \(AABC\) correlators determine the coordinates of the weight-twenty \(AC\) composite projection in the already constructed \(AA,AB\) basis. Together with \(ACCA\), they give a nondegenerate full weight-twenty-two primary basis made from \(AA,AB,AC\) projections. The additional oriented \(ABBC\) product fixes all coordinates of the \(BB\) projection in that basis, with an exact independent norm check.

This note uses the fixed physical correlator data and the established PBW primary counts. The new matrix consequences are dated 2026-11-15 and await independent review. They do not assume a principal E8 OPE.

## Normalization

Retain \(A=w_8\), \(B=w_{12}\), \(C=w_{14}\), and

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},
\qquad A_2=a^2,\quad Y=y^2.
\]

The three factors \(a,x,y\) are nonzero. Let \(\Pi_h\) project away from all lower Virasoro families at weight \(h\).

At weight twenty use

\[
P=\Pi_{20}(A_{(-5)}A),\qquad
Q=\frac{\Pi_{20}(A_{(-1)}B)}{ax},\qquad
R=\frac{\Pi_{20}(A_{(1)}C)}{ay}.
\]

The [previous Gram calculation](e8-weight20-gram.md) proves that \(P,Q\) span the two-dimensional lower-generator composite primary space. The remaining direction is the unit primitive \(E_{20}\), chosen orthogonal to it.

These normalizations keep every matrix entry rational. For example,

\[
\langle Q,R\rangle
=\frac{\sum_\alpha C_{AB}^{\alpha_{20}}C_{AC}^{\alpha_{20}}}
{a^2xy}
=\frac{s_{20}}{A_2},
\]

where \(s_{20}\) is the \(AABC\) spectral product normalized by \(xy\).

## Weight-twenty coordinate

Let \(G_{20}^{\mathrm{comp}}\) be the known Gram matrix of \(P,Q\). The mixed pairings are

\[
v=\begin{pmatrix}
r_{20}^{AAAC}\\s_{20}^{AABC}/A_2
\end{pmatrix}.
\]

The exact inputs are in [e8-aaac-result.json](e8-aaac-result.json) and [e8-aabc-result.json](e8-aabc-result.json). The composite projection of \(R\) is

\[
R_{\mathrm{comp}}=q_1P+q_2Q,
\qquad
\begin{pmatrix}q_1\\q_2\end{pmatrix}
=(G_{20}^{\mathrm{comp}})^{-1}v.
\]

Direct rational inversion gives

\[
q_1=
\frac{
7571617422993030242269491961727200948786754049959365040558155594823372198282187512532516328712192
}{
136934335108914048663577692953461953832390507177978070216290008583581465895370057773652040880676355
},
\]

\[
q_2=
\frac{
16815778197335050640625772569465472895906381025977282366128685299098275655452869744
}{
3522971848972786075603671011647888933314832408762798031919662946734378325729666474051
}.
\]

The matrix equation \(G_{20}^{\mathrm{comp}}q=v\) holds exactly. Its normalized composite norm is \(v^Tq\); multiplying by \(A_2Y\) reproduces the independently recorded \(AC\) composite squared projection in the \(AABC\) result.

The full \(AC\) weight-twenty spectral coefficient is therefore

\[
s_{20}^{AC}
=A_2Y\,v^T(G_{20}^{\mathrm{comp}})^{-1}v
+(C_{ACE})^2.
\]

The second term is separately fixed by [the \(AABE\) calculation](e8-aabe-result.json). No primitive component is incorrectly absorbed into the two-dimensional composite projection.

The full coefficient obtained this way agrees exactly with [the \(ACCA\) spectral coefficient](e8-acca-result.json). Numerically the composite and primitive contributions are \(0.00006869325038493207\) and \(0.001302829161714010\), respectively, giving \(0.001371522412098942\) in total.

## Weight-twenty-two basis

The primary space at weight twenty-two has dimension three, all composite. Use

\[
P_{22}=\Pi_{22}(A_{(-7)}A),\qquad
Q_{22}=\frac{\Pi_{22}(A_{(-3)}B)}{ax},\qquad
R_{22}=\frac{\Pi_{22}(A_{(-1)}C)}{ay}.
\]

The resulting Gram matrix is

\[
G_{22}^{AAC}=
\begin{pmatrix}
g_{11}&g_{12}&r_{22}^{AAAC}\\
g_{12}&g_{22}&s_{22}^{AABC}/A_2\\
r_{22}^{AAAC}&s_{22}^{AABC}/A_2&s_{22}^{AC}/(A_2Y)
\end{pmatrix}.
\]

The first two rows and columns come from [the earlier weight-twenty-two Gram record](e8-weight20-gram-result.json). The two new off-diagonal coefficients are the regular primary products in the derived section of [e8-aabc-result.json](e8-aabc-result.json). The final diagonal is the \(ACCA\) spectral coefficient. All exact entries are recorded in [e8-ac-composite-gram-result.json](e8-ac-composite-gram-result.json).

The \(AABC\) off-diagonal extraction includes the odd weight-twenty-one primary. Its oriented spectral coefficient \(s_{21}\) is negative in the stated ordering and must be subtracted with its level-one Ward block when extracting \(s_{22}^{AABC}\). The \(AAAC\) channel has no such odd-primary term because the identical \(AA\) pair has zero odd-primary coefficient. The matrix helper imports these already computed regular products and does not repeat or replace their subtraction.

All three leading principal minors of \(G_{22}^{AAC}\) are positive. In particular, after subtracting the \(P_{22},Q_{22}\) components, the squared norm of the unscaled \(AC\) direction is

\[
\left\|\Pi_{\{P_{22},Q_{22}\}^{\perp}}\Pi_{22}(A_{(-1)}C)\right\|^2
=
\frac{
10118807561311281313751158366343135457169475967467397375854748465063750
}{
9500449709546673183124849215366669403610190920626502270691940608251611
}>0.
\]

Thus \(P_{22},Q_{22},R_{22}\) form a basis of the entire three-dimensional composite primary space. The exact Schur identity \(\det G_{22}^{AAC}=\det G_{22}^{AA,AB}\,\|R_{22,\perp}\|^2\) was checked directly.

## Resolved BB orientation

Let \(W_{22}=\Pi_{22}(B_{(1)}B)\). Its first two pairings in the proposed new basis are known:

\[
\langle P_{22},W_{22}\rangle=t_{22},\qquad
\langle Q_{22},W_{22}\rangle=k_{22}.
\]

The third is the oriented \(AC\)-\(BB\) spectral product divided by \(ay\). It is not supplied by \(AAAC,AABC,ACCA\); a norm alone cannot fix this orientation. The required value is now available from [the \(ABBC\) reconstruction](e8-abbc-result.json).

Writing \(w\) for this complete three-component pairing vector, the coordinates are \((G_{22}^{AAC})^{-1}w\). Explicitly,

\[
\begin{aligned}
W_{22}={}&
\frac{6267946624574447304737016209973289125573925733381239899703}
{223568395849442432841382172169369281765901533336534226182812500}\,P_{22}\\
&+
\frac{629938936690242717203457786709}
{15284515109319038030661718822846771200}\,Q_{22}\\
&+
\frac{1885122205205159069976703776195072900962885541100749}
{262692261036838952066364590026888994578826784433869568000}\,R_{22}.
\end{aligned}
\]

The linear system holds exactly. The norm reconstructed from these coordinates agrees with the independent weight-twenty-two coefficient of the \(BBBB\) correlator. This gives both magnitude and orientation in the specified composite basis.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-ac-composite-gram.py
~~~

The [script](e8-ac-composite-gram.py) writes exact coordinates, norms, and matrix entries to [e8-ac-composite-gram-result.json](e8-ac-composite-gram-result.json). The executed calculation checks the weight-twenty linear system and composite norm, all three leading weight-twenty-two minors, the Schur determinant identity, the full weight-twenty \(ACCA\) coefficient, and the oriented \(BB\) coordinate system with its independent \(BBBB\) norm. The rational matrix computation completed in less than one second.
