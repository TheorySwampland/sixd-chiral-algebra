# E6 Jacobi elimination beyond the seed row

The six initial singular pairs \(AA,AB,BB,AC,AD,BC\) determine every other generating OPE of a freely generated E6-type algebra at the physical point, provided the nonzero primitive couplings have the normalizations below. The remaining pairs do not introduce new continuous parameters: exact mode identities give nonresonant linear elimination for \(BD\), \(AE,CD\), and \(BE,DD\). The earlier [two-row propagation lemma](e6-seed-propagation.md) then supplies \(CE,DE,EE\).

This is a new algebraic deduction dated 2026-11-15, pending independent review. Its input is actual equality of the six initial pairs, including composite channels, not just equality of selected three-point constants. The direct physical reconstruction of those pairs is recorded separately by the exceptional-correlator route. No principal-W structure constant is used in the mode elimination below.

## Primary normalization

Start with the unit primary notation of [the seed calculation](e6-quantum.md). Keep \(A\) unit normalized, and replace the other low primaries by

\[
B\leftarrow g B,\qquad C\leftarrow j C,\qquad D\leftarrow ge D.
\]

Here the quantities on the right are the earlier unit fields and \(g=C_{AAB}\), \(j=C_{AAC}\), \(e=C_{ABD}\) are nonzero. Thus the coefficients of \(B,C\) in \(AA\), and of \(D\) in \(AB\), are one. Choose a weight-twelve primary \(E\), orthogonal to the two composite primary directions, and scale it so that the coefficient of \(E\) in \(BC\) is one. The exact nonzero primitive norm in [the BC row](e6-bc-row.md) guarantees this last scaling is possible. Its norm is part of the already reconstructed \(BC\) data.

The relevant primary terms are then

\[
\begin{aligned}
A_{(1)}A&=C+P_8,& A_{(1)}B&=D+P_9,\\
B_{(1)}C&=E+P_{12},& A_{(1)}D&=uE+Q_{12},
\end{aligned}
\tag{1}
\]

where all displayed correction states are derivatives or composites of lower strong generators. Conformal Ward identities give

\[
\begin{aligned}
A_{(0)}B&=\frac49\partial D+R_{10},&
B_{(0)}A&=\frac59\partial D+\widetilde R_{10},\\
A_{(0)}D&=\frac u3\partial E+Q_{13}.&&
\end{aligned}
\tag{2}
\]

After the six initial pairs are fixed, every correction state in (1)–(2) is fixed as a PBW polynomial. It contains no undifferentiated \(E\), or derivative of \(E\), beyond the explicitly displayed terms. The internal involution sends \(A,D\) to their negatives and fixes \(T,B,C,E\).

## The primitive ratio

Project the \((A,A,B)\) Jacobi identity onto the orthogonal primitive \(E\). No vacuum, \(A\), or \(B\) family can contribute an independent \(E\) term. The relevant expressions are

\[
[A_\mu B]\big|_D=\mu D+\frac49\partial D,
\quad
[A_\lambda A]\big|_C=\lambda C+\frac12\partial C,
\quad
[A_\lambda D]\big|_E=u\left(\lambda E+\frac13\partial E\right).
\]

The coefficient of \((\lambda^2-\mu^2)E\) on the two sides is respectively \(4u/9\) and \(1/2\). Therefore

\[
u=\frac98.
\tag{3}
\]

This relative coupling is fixed before the normalization of \(E\) is evaluated. It is not a choice of a new interaction parameter.

## Primary projections already give additional coefficients

The same mode identity can be projected onto any primary \(K\). Write \(h_K=k\), take \(m+n=14-k\), and pair

\[
[A_{(m)},A_{(n)}]B
=\sum_{j\geq0}\binom mj(A_{(j)}A)_{(m+n-j)}B
\tag{4}
\]

with \(K\). Each intermediate Virasoro family is evaluated by its descendant Gram matrix and Ward vectors. In the rational normalization above this is a finite linear system: the \(AB\) intermediate families are \(A,D\), and the \(AA\) families are the vacuum, \(B,C\).

Let \(S\) be the primary projection of \(:AA:\), without unit normalization. The [exact script](e6-jacobi-projection.py) obtains

| Coefficient | Exact value |
| --- | --- |
| \(C_{AD}^{C}\) | \(600091957248/102995158995625\) |
| \(C_{BC}^{C}\) | \(-256712552556416/232297521196576875\) |
| \(C_{AD}^{S}\) | \(3183162752/30106277244875\) |
| \(C_{BC}^{S}\) | \(2847443/26836333875\) |

For the first two entries use \((m,n)=(4,2),(5,1),(6,0)\). For the last two use \((3,1),(4,0)\). Each system has a unique solution. Projection onto the already fixed primary \(B\) supplies exact zero residuals with the vacuum contribution retained. These are evaluations of Jacobi identities, not assumptions about a principal comparison object.

## Triangular remainder control

For clarity, every occurrence of “known” below means a polynomial determined by smaller-total-weight generating pairs and already solved higher poles at the current total weight. The [propagation lemma](e6-seed-propagation.md) supplies the needed Wick bookkeeping: a singular product of a derivative or composite reduces to smaller elementary input weights, with a single boundary term controlled by the fact that zero products of strong generators lie in \(C_1\).

At total weight fifteen, \(BD\) is the only unknown generating pair. Once it is fixed, the \(CC\) row at total weight sixteen follows from \(C=A_{(1)}A-P_8\): the \(AC\) coefficients contain only the \(A,D\) families and the composite \(:AB:\) family, so the needed outer actions use \(AA,AB,AC,AD\).

At total weight seventeen, the only unknown generating pairs are \(AE,CD\). At total weight eighteen, the only new pairs are \(BE,DD\). This finite list makes the leading unknown terms in the following identities exhaustive. In particular, the odd \(BD\) coefficients have weight at most fourteen and contain no primitive \(E\); an \(E\) times an odd positive-weight factor would have weight at least seventeen. Thus acting with \(A\) on the known \(BD\) row introduces no hidden \(BE\) or \(DD\) term.

The common exact iterate formula is

\[
\begin{aligned}
(a_{(1)}b)_{(n)}z={}&a_{(1)}(b_{(n)}z)-a_{(0)}(b_{(n+1)}z)\\
&+b_{(n+1)}(a_{(0)}z)-b_{(n)}(a_{(1)}z).
\end{aligned}
\tag{5}
\]

All fields are even in vertex-superalgebra parity. The internal involution does not change the signs in (5). Skew symmetry gives

\[
x_{(n)}y=(-1)^{n+1}y_{(n)}x
+\text{derivatives of }y_{(r)}x\text{ with }r>n.
\tag{6}
\]

Locality provides a finite starting pole. Thus a nonzero coefficient at every step permits descending induction all the way to the simple pole.

## The BD row

Use \(D=A_{(1)}B-P_9\) in (5), with \(z=B\). The only new term in \(A_{(0)}B\) is \((4/9)\partial D\). Combining (5), (6), and (2), the coefficient multiplying \(B_{(n)}D\), after moving all known terms to the other side, is

\[
d_n^{BD}=(-1)^{n+1}+1-\frac{4(n+1)}9.
\]

For even \(n\), it is \(-4(n+1)/9\). For odd \(n\), it is \(2-4(n+1)/9\), whose zero would require \(n+1=9/2\). Therefore it never vanishes at an integer \(n\geq0\). The entire \(BD\) row is fixed by the initial rows, without a separate high-point calculation.

## The AE and CD pair

Set

\[
F_n=A_{(n)}E,\qquad G_n=C_{(n)}D.
\]

Use \(C=A_{(1)}A-P_8\) and the \(E\) parts of \(AD\) in (5). For \(n\geq2\), the result is

\[
G_n=\frac{u(n-2)}3F_n+\text{known higher-pole and lower-weight terms}.
\tag{7}
\]

The two boundary modes have additional contributions from the first two terms of (5):

\[
G_1=\frac{2u}{3}F_1+\text{known},
\qquad
G_0=-\frac{4u}{3}F_0+\text{known}.
\tag{8}
\]

Here derivatives of \(F_{r>n}\) have already been solved. For example, the first and fourth terms cancel at \(n=1\), leaving the contribution \(2uF_1/3\) from \(A_{(2)}(u\partial E/3)\). At \(n=0\), the first equals the third and the second equals the fourth, producing \(-4uF_0/3\).

Next apply (5) to \(E=B_{(1)}C-P_{12}\), with \(z=A\). The \(D\) part of \(B_{(0)}A\) is \((5/9)\partial D\), giving

\[
(-1)^{n+1}F_n
=\frac{5n-4}{9}G_n+\text{known}.
\tag{9}
\]

Using \(u=9/8\), the resulting scalar elimination coefficients are

\[
d_0^{AE}=-\frac53,\qquad d_1^{AE}=\frac{11}{12},
\]

\[
d_n^{AE}=(-1)^{n+1}-\frac{(5n-4)(n-2)}{24},\qquad n\geq2.
\tag{10}
\]

They are all nonzero. For even \(n\geq2\), the second term is nonnegative and the first is \(-1\). For odd \(n\geq3\), a zero would solve \(5n^2-14n-16=0\), whose discriminant is \(516\), not a square. This proves that the full \(AE\) and \(CD\) rows are uniquely fixed, including every composite channel and both boundary poles.

## The BE and DD pair

Put

\[
H_n=B_{(n)}E,\qquad K_n=D_{(n)}D.
\]

Use \(D=A_{(1)}B-P_9\) with \(z=D\). Equations (1)–(2) give, now for every \(n\geq0\),

\[
K_n=u\left(\frac{n+1}{3}-1\right)H_n+\text{known}.
\tag{11}
\]

There are no special boundary additions here: the known \(BD\) row has no \(E\) family. Use the alternative expression \(uE=A_{(1)}D-Q_{12}\), now with \(z=B\), to obtain

\[
u(-1)^{n+1}H_n
=\left(\frac{4(n+1)}9-1\right)K_n+\text{known}.
\tag{12}
\]

The determinant after canceling nonzero \(u\) is, with \(m=n+1\geq1\),

\[
d_n^{BE}=(-1)^m-
\left(\frac{4m}{9}-1\right)\left(\frac m3-1\right).
\tag{13}
\]

For even \(m\), this is \(m(21-4m)/27\), with no positive integer zero. For odd \(m\), it is \((-4m^2+21m-54)/27\), whose discriminant is \(-423\). Hence the last two rows are also uniquely fixed at every pole.

The homogeneous \((B,B,C)\) Jacobi identity gives a shorter alternative for the \(BE\) row, as recorded separately in [e6-be-jacobi.md](e6-be-jacobi.md). The coupled calculation above additionally fixes \(DD\) and exhibits all of its nonresonance factors explicitly.

## Complete generating table

The initial six pairs and the three elimination steps now fix

\[
AA,AB,BB,AC,AD,BC,BD,CC,AE,CD,BE,DD.
\]

The remaining \(CE,DE,EE\) follow from the already proved pole-two propagation lemma. All fifteen non-Virasoro generating pairs are therefore fixed. Matching their complete singular products identifies the freely generated vertex algebras by nonlinear Lie-conformal reconstruction; central charge, parity, and PBW character alone were not used as substitutes for those products.

To apply this to the physical/principal comparison, both algebras must have the nonzero primary basis used above and must satisfy the reconstructed six initial rows. A regular principal realization, or matched finite Gram matrices together with its PBW theorem, can supply that comparison-point condition. This note proves the algebraic propagation once those actual finite inputs hold; it does not silently replace them by a generic-level assertion.

## Linearized restriction

The homogeneous elimination also applies to first-order Poisson-vertex bracket deformations preserving the same internal involution. Fix the differential product, the stress-tensor row, and the recursive coordinate gauge in (1), and work over \(\mathbb C[\varepsilon]/(\varepsilon^2)\). Suppose a conformally homogeneous bracket cocycle \(\delta\) vanishes on the six pairs

\[
(5,5),\ (5,6),\ (6,6),\ (5,8),\ (5,9),\ (6,8).
\]

Then it vanishes on every generating pair. The \(BD\), \(AE/CD\), and \(BE/DD\) identities become the same homogeneous linear systems, with exactly the nonzero coefficients above; \(CC,CE,DE,EE\) follow by propagation. Formula (5) itself follows from the \(\lambda\)-Jacobi identity and its zero-mode coefficient, so it holds in a Poisson vertex algebra as well. The normal-product argument simplifies because its Wick integral is absent. The classical primitive ratio \(u=9/8\) is again fixed by the projected \((A,A,B)\) Jacobi identity in the same recursive normalization.

Thus restriction to these six pairs, together with the specified stress row, is injective on the space of cocycles in that gauge. This is a reduction for a global cohomology calculation. It is not an assertion that restriction is injective on un-gauged cohomology classes, or that the residual seed cocycles are exact; coordinate changes and the remaining six-pair equations still have to be handled.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/e6-jacobi-projection.py`. It evaluates the finite primary projections, checks the seed projection with its vacuum family, and verifies the polynomial nonresonance factors and discriminants. It was executed successfully. The all-mode conclusion uses the exact induction above; it is not inferred from checking finitely many numerical pole indices.
