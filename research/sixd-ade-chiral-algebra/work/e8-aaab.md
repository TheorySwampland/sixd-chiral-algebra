# E8 mixed cubic-seed correlator

The exact meromorphic \(AAAB\) correlator fixes three mixed channel products in terms of one remaining mixed parameter. It does not fix the self-correlator parameter \(Y=(C_{88}^{14})^2\). It also gives the normalization data needed to insert its mixed channels into the \(AABB\) calculation. This derivation uses the physical PBW spectrum, the already established self correlator, and Virasoro Ward identities; it uses no principal E8 OPE coefficient.

The result is dated 2026-11-15 and awaits independent review.

## Field and channel

At \(c=29768\), let \(A,B,C\) be unit-normalized real primary fields of weights \(8,12,14\), and write

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},
\qquad Y=y^2.
\]

The [direct self calculation](e8-direct-self.md) proves \(a,x\ne0\) and gives \(a^2=A_2(Y)\), \(x^2=X_2(Y)\) as explicit positive affine functions. The gradient comparison gives \(Y>0\).

Below weight twenty the nonvacuum primary spaces are

| Weight | Primary space |
| --- | --- |
| 8 | \(A\) |
| 12 | \(B\) |
| 14 | \(C\) |
| 16 | one composite \(P\) |
| 18 | one composite \(Q\) and one primitive \(D\) |

This follows directly from the PBW character. In particular, the double-\(A\) contribution to the primary-counting series begins \(q^{16}/(1-q^2)\). There is no other primary in this range.

Choose the primitive direction \(D\) orthogonal to the lower-generator composite and descendant subspace. The weight-eighteen regular \(AA\) coefficient is a normal product of derivatives of \(A\), so its pairing with \(D\) vanishes. The two composite norms calculated below are nonzero in the physical range, making the required primary decomposition nondegenerate there. Thus the relevant channels shared by \(AA\) and \(AB\) are precisely \(8,12,14,16,18\), with the last channel referring only to \(Q\).

Define

\[
p_h=C_{AA}^{h}C_{AB}^{h},\qquad
p_8=ax,\qquad
\rho=\frac{p_{18}}{ax}.
\]

The denominator \(ax\) is nonzero by the direct self calculation. The sign convention of a unit composite field cancels in \(p_h\).

## Rational reconstruction

Consider

\[
G(z)=\langle A(\infty)A(1)A(z)B(0)\rangle.
\]

The zero-channel singular expansion has weights \(h<20\), with block pairs \((8,8)\) and \((8,12)\). The one-channel singular expansion has weights \(h<16\), with block pairs \((12,8)\) and \((8,8)\). Here each pair lists the finite and opposite external weights in the Ward routine [rank-four-mixed.py](rank-four-mixed.py).

The principal parts therefore have the form

\[
G(z)=
\sum_{w=8}^{19}g_w z^{w-20}
+\sum_{w=8}^{15}\widetilde g_w(1-z)^{w-16},
\]

where

\[
g_w=\sum_{\substack{h\in\{8,12,14,16,18\}\\h\leq w}}
p_h\,\mathcal B_{h,w-h}\bigl((8,8),(8,12)\bigr),
\]

\[
\widetilde g_w=\sum_{\substack{h\in\{8,12,14\}\\h\leq w}}
p_h\,\mathcal B_{h,w-h}\bigl((12,8),(8,8)\bigr).
\]

The lowest infinity channel has weight eight, so \(G(z)=O(z^{-8})\). There is no polynomial ambiguity. Cancelling the seven coefficients \(z^{-1},\ldots,z^{-7}\) gives a rank-three system for \(p_{12},p_{14},p_{16},p_{18}\), with \(ax\) fixed.

Write \(r_h=p_h/(ax)\). The exact solution is

\[
\begin{aligned}
r_{12}={}&
-\frac{15994796569250333010241903429126778471305916570646601266847}
{66109825398604020334177325366162399883139044208131989250}\\
&+\frac{2117216621361089425624941887645}
{123328537509244776679310021688}\rho,
\\[3pt]
r_{14}={}&
-\frac{71188053211782286262729599971462915409602875456582683213947}
{468822460191030314371212226359200030814531245930731251290}\\
&+\frac{2117216621361089425624941887645}
{195240538441943855408189948136}\rho,
\\[3pt]
r_{16}={}&
-\frac{662472834188427995261812715197359981084583573404707386729070873677312}
{14802849703405492855784804457346354857161861510063957614092229528125}\\
&+\frac{3871670941082285673963643727842147096685}
{1007541169099523321749030952285517424188}\rho,
\\
r_{18}={}&\rho.
\end{aligned}
\]

Substitution makes both full rational identities vanish exactly:

\[
G(z)=z^{-20}G(1/z),\qquad
G(z)=(z-1)^{-16}G\!\left(\frac z{z-1}\right).
\]

These transformations generate the permutations of the three identical \(A\) insertions. The result therefore checks the complete meromorphic crossing identities, rather than only the seven asymptotic coefficients used to solve the system.

The remaining \(\rho\) is not fixed by this correlator. The normalized function \(G/(ax)\) depends only on \(\rho\); its dependence on \(Y\) is entirely through the overall factor \(ax\).

## Composite norm

The regular terms of the fixed \(AAAA\) rational function determine

\[
n_{16}=(C_{AAP})^2,\qquad
n_{18}=(C_{AAQ})^2.
\]

At weight sixteen subtract the vacuum and primitive \(8,12,14\) Virasoro blocks. At weight eighteen subtract those families and the level-two descendant block of \(P\). The remaining primitive \(D\) has zero \(AA\) coefficient by the chosen orthogonal decomposition.

The exact results are

\[
n_{16}=
\frac{
479514704195475472859174327973019757003351050021466224194581056\,Y
+1038437806730343395272325295735789637519847355193579556986429875
}{
507477834768774818575103051272635781648480994258243800494256896
},
\]

\[
n_{18}=
\frac{
633480234122933025864359059585690098594800714307049486972512012234759567382377273536\,Y
+82025292683865241499099224656648586315722191070555607118096658924896307814428332240625
}{
1236504453502133080492669074742878215547815318448653878680505516266355824930415316928
}.
\]

Both slopes and both intercepts are positive. Neither norm can vanish for \(Y\geq0\), so division by either introduces no physical zero-norm branch.

## Input for the next mixed correlator

The singular \(AB\) channels through weight nineteen have squared coefficients

\[
\begin{array}{c|c}
\text{channel}&(C_{AB}^{h})^2\\ \hline
A&X_2\\
B&A_2r_{12}^2\\
C&A_2X_2r_{14}^2/Y\\
P&A_2X_2r_{16}^2/n_{16}\\
Q&A_2X_2\rho^2/n_{18}\\
D&\text{new squared primitive coupling}
\end{array}
\]

The \(Q,D\) contributions can alternatively be kept as one weight-eighteen aggregate when reconstructing \(AABB\). The crossed weight-eight coefficient is already fixed:

\[
C_{AA}^{A}C_{BB}^{A}
=a\,C_{ABB}=A_2r_{12}.
\]

All other crossed higher-weight products remain to be determined by that calculation.

For a numerically smaller affine coordinate, set \(u=r_{12}=C_{ABB}/a\). Then

\[
r_{14}=
\frac{675488020769131002729348308699625\,u+
1053116660020689125789965987892681}
{1069360324459876884186424449469875},
\]

\[
r_{16}=
\frac{12339251569119909479266169599930968243750\,u+
518344910840781050090263230255762537235277}
{55125798577296298005373195854486434596875}.
\]

The change from \(\rho\) to \(u\) has nonzero constant slope and introduces no exceptional branch.

This coordinate also gives a compact form of the whole correlator. Set \(\sigma=z^2-z+1\), \(\Delta=z^2(1-z)^2\). Then

\[
\boxed{
\frac{G(z)}{ax}
=\frac{
\sigma^6-\dfrac{134066}{21125}\sigma^3\Delta+
\left(u+\dfrac{2455807963031807}{594132325790250}\right)\Delta^2
}{z^{12}(1-z)^8}.
}
\]

The polynomial residual between this expression and the complete Ward reconstruction vanishes exactly.

## Reproduction and interface

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aaab.py
~~~

The [script](e8-aaab.py) derives the rank-three solution, verifies both full rational crossing identities, reconstructs both composite norms from the direct self correlator, and checks the stored interface constants against those independently computed expressions.

Its immediate import interfaces are:

* **normalized_products(rho)**: the dictionary \(\{12:r_{12},14:r_{14},16:r_{16},18:\rho\}\).
* **self_squares(Y)**: \(\{8:A_2(Y),12:X_2(Y),14:Y\}\), imported as explicit constants from the already established direct self reconstruction.
* **composite_norms(Y)**: \(\{16:n_{16}(Y),18:n_{18}(Y)\}\), without repeating the Gram computation.
* **normalized_correlator(rho)**: the exact rational function \(G(z)/(ax)\).
* **products_in_u(u)** and **correlator_in_u(u)**: the same products and the compact rational function in the coordinate \(u=C_{ABB}/a\).
* **aa_composite_norms(Y)**: the explicit Ward-block derivation of the two stored composite norms.

No \(E_8\) parameter-selection or full-algebra identification is claimed by the \(AAAB\) calculation alone.
