# E7 elimination at the highest generator

For an E7-type freely generated algebra, agreement of all generating singular pairs with total input weight at most twenty-two forces every higher pair. The two remaining base rows, involving the weight-eighteen generator, are fixed by nonresonant mode systems. This is an algebraic comparison lemma; it assumes the indicated lower rows are already known and does not replace their reconstruction.

This deduction is dated 2026-11-15 and awaits independent review. It uses the exact iterate and skew-symmetry identities, together with the triangular remainder control in [the propagation note](e6-seed-propagation.md). No principal E7 OPE coefficient is an input.

## Primary convention and lower input

Use primary strong generators

\[
T,A,B,C,D,E,F,
\qquad \operatorname{wt}(A,B,C,D,E,F)=(6,8,10,12,14,18).
\]

Choose each new primitive field orthogonal to its lower composite primary space and normalize its displayed primitive coefficient to one:

\[
A_{(1)}A=C+P_{10},\qquad
A_{(1)}B=D+P_{12},\qquad
B_{(1)}B=E+P_{14},\qquad
A_{(1)}E=F+P_{18}.
\tag{1}
\]

The nonzero primitive couplings are premises of this normalization. All \(P_j\) are derivatives or normally ordered polynomials in smaller generators. At total weight at most twenty-two the required pairs are precisely

\[
AA,\ AB,\ AC,\ BB,\ AD,\ BC,\ AE,\ BD,\ CC,\ BE,\ CD.
\tag{2}
\]

Assume their complete singular products agree under a common PBW identification, including their composite terms. Virasoro Ward identities then give

\[
\begin{aligned}
A_{(0)}B&=\frac5{12}\partial D+R_{13},&
B_{(0)}A&=\frac7{12}\partial D+\widetilde R_{13},\\
A_{(0)}E&=\frac5{18}\partial F+R_{19}.&&
\end{aligned}
\tag{3}
\]

The remainders exclude the explicitly displayed primitive family. In particular, at their respective weights they involve only lower generators and their derivatives or normal products.

## Alternative production of F

Write the primitive part of \([B_\lambda D]\) as

\[
[B_\lambda D]\big|_F
=v\left(\lambda F+\frac7{18}\partial F\right).
\]

The primitive \(F\) projection of the \((A,B,B)\) Jacobi identity fixes \(v\). Using (1), its \(\lambda^2 F\) coefficients are

\[
\frac12=\frac7{12}v,
\qquad\text{so}\qquad v=\frac67.
\tag{4}
\]

For clarity, the derivative-free polynomial part of that projected identity is

\[
\lambda\mu+\frac12\lambda^2
-v\left(\lambda\mu+\frac5{12}\mu^2\right)
=v\left(\frac7{12}\lambda-\frac5{12}\mu\right)(\lambda+\mu).
\]

Lower primary families cannot reach weight eighteen in the required singular channel. A lower composite contributes only a decomposable symbol there; its nested Wick contraction has strictly smaller output weight. Thus projecting onto the primitive quotient removes these terms without assuming their numerical coefficients. Consequently

\[
B_{(1)}D=\frac67F+Q_{18},\qquad
B_{(0)}D=\frac13\partial F+Q_{19}.
\tag{5}
\]

The alternate primitive channel is therefore nonzero automatically once (1) holds. As a consistency relation, if \(A_{(1)}C=uE+\cdots\), the primitive \((A,A,C)\) Jacobi identity gives \(C_{(1)}C=(5u/7)F+\cdots\); this second alternate channel is not needed below.

## The AF and DD pair

Let

\[
X_n=A_{(n)}F,\qquad Z_n=D_{(n)}D,\qquad
\epsilon_n=(-1)^{n+1}.
\]

Work by descending pole number, treating derivatives of already solved higher poles as known. The exact iterate formula is

\[
(a_{(1)}b)_{(n)}z
=a_{(1)}(b_{(n)}z)-a_{(0)}(b_{(n+1)}z)
+b_{(n+1)}(a_{(0)}z)-b_{(n)}(a_{(1)}z).
\tag{6}
\]

Apply it to \(D=A_{(1)}B-P_{12}\), with \(z=D\). The \(AD\) row has no \(F\) family: its largest singular output weight is seventeen. The only exposed unknown terms arise from the \(F\) family of \(BD\) in the first two terms of (6). Thus

\[
\begin{aligned}
Z_n&=\text{known},&&n\geq2,\\
Z_1&=vX_1+\text{known},\\
Z_0&=v\left(\frac7{18}-1\right)X_0+\text{known}
=-\frac{11v}{18}X_0+\text{known}.
\end{aligned}
\tag{7}
\]

Next apply (6) to \(vF=B_{(1)}D-Q_{18}\), with \(z=A\), and use skew symmetry on the left. The first two terms use only \(AD\) and its action by \(B\). The last two expose the \(D\) family of \(BA\), giving

\[
v\epsilon_nX_n
=\left(\frac{7(n+1)}{12}-1\right)Z_n+\text{known}.
\tag{8}
\]

For \(n\geq2\), (7)–(8) solve \(X_n\) with coefficient \(v\epsilon_n\ne0\). The two boundary elimination coefficients, after dividing by \(v\), are

\[
d_1^{AF}=\frac56,\qquad d_0^{AF}=-\frac{271}{216}.
\tag{9}
\]

They are nonzero. Hence the full \(AF\) and \(DD\) rows agree. The \(CE\) row at the same total weight twenty-four then follows from \(C=A_{(1)}A-P_{10}\), because the entire \(A\) row is now known.

## The BF and DE pair

Set

\[
U_n=B_{(n)}F,\qquad V_n=D_{(n)}E.
\]

Applying (6) to \(E=B_{(1)}B-P_{14}\), with \(z=D\), and skewing its left side gives

\[
\epsilon_nV_n=vk_nU_n+\text{known},
\tag{10}
\]

where

\[
k_n=\frac{7n-11}{18}\quad(n\geq2),
\qquad k_1=\frac79,\qquad k_0=-\frac{11}{9}.
\]

The boundary values include the additional first and second terms of (6). Applying (6) to \(F=A_{(1)}E-P_{18}\), with \(z=B\), gives

\[
U_n=\frac{5n-7}{12}V_n+\text{known}.
\tag{11}
\]

Thus for \(n\geq2\), the scalar determinant is

\[
d_n^{BF}=1-\epsilon_n\frac{(5n-7)(7n-11)}{252},
\tag{12}
\]

while

\[
d_1^{BF}=\frac{10}{9},\qquad d_0^{BF}=\frac{29}{18}.
\]

For even \(n\geq2\), (12) is strictly positive. For odd \(n\geq3\), a zero would require

\[
35n^2-104n-175=0.
\]

Its discriminant is \(35316=324\cdot109\), not a square. Hence no nonnegative integer mode is resonant, and both rows are fixed.

## Remainder control and completion

At the first elimination stage, every lower generator in an \(AD\) or \(BD\) coefficient has weight at most fourteen, unless it is the explicitly extracted \(F\). Composite corrections of weight eighteen can involve \(:AD:\), \(:BC:\), \(:AAA:\), or smaller generators with stress factors. Their singular action by \(A\) uses elementary pairs of total weight at most twenty-two. For example, the nested contractions of \(:AD:\) with \(A\) require \(CC\), \(CD\), or \(AE\), all in (2). Therefore the terms called known in (7)–(8) do not conceal an \(AF\), \(CE\), or \(DD\) coefficient.

At the second stage, the weight-fourteen correction to \(B_{(1)}B\) can contain \(:AB:\). Its action on \(D\) can require \(AF\), which has just been solved. Similarly the weight-eighteen correction to \(A_{(1)}E\), acting on \(B\), can require \(DD\) or \(CE\), now known. No \(BF\) or \(DE\) pair is hidden in these corrections. The general triangular Wick lemma cited at the start also covers derivatives, longer products, and simple-pole boundary terms.

After (2), (7)–(12), and the \(CE\) propagation, all pairs involving \(T,A,B\) agree. The recursive definitions (1) then propagate to \(CF,EE,DF,EF,FF\). This yields the whole twenty-one-pair non-Virasoro generating table. The result is a sufficient finite comparison criterion from the eleven lower pairs in (2), with no additional high-generator interaction parameter.

The [symbolic check](e7-high-row.py) verifies the projected primitive ratio and the scalar determinants. The all-mode conclusion follows from the exact formulas and the nonresonance proof, not from sampling pole numbers.
