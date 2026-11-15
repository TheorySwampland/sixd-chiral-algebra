# E8 BB orientation from ABBC

The exact \(ABBC\) correlator fixes the last weight-twenty-two pairing needed to resolve the \(BB\) OPE in the canonical composite basis. Together with the preceding calculations it determines the complete singular \(AA,AB,AC,BB\) rows. This is quantum OPE data; it does not yet identify all higher-generator interactions.

The calculation is dated 2026-11-15 and awaits independent review. It retains the existing physical PBW, central-charge, reality, and nonzero-gradient inputs. No principal E8 coefficient enters it.

## Normalization and known data

Let \(A,B,C,D,E\) be the unit primitive fields of weights \(8,12,14,18,20\), with

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},
\qquad e=C_{ABD},\qquad g=C_{BBE}.
\]

Choose \(a,x,y,e,g>0\), consistently with the nonzero squared values already found. The [\(AABD\) calculation](e8-aabd.md) fixes \(C_{ACD},C_{ADD},C_{BCD}\), and [\(AABE\)](e8-aabe.md) fixes \(C_{ACE},C_{ADE},C_{BCE}\), including their relative signs in this convention.

The [\(AABC\) calculation](e8-aabc.md) fixes \(C_{BCC}\), the full weight-twenty composite projection of \(AC\), and the oriented odd-weight-twenty-one channel. Together with [\(AAAC\)](e8-aaac.md), these data determine the complete singular \(AC\) spectral coefficients. The weight-twenty composite subspace uses the nondegenerate \(AA,AB\) Gram matrix; its primitive \(E\) direction is kept separate.

## Rational ansatz

Consider

\[
F(z)=\frac{\langle A(\infty)B(1)B(z)C(0)\rangle}{ay}.
\]

Its zero channel is \(BC\) paired with \(AB\), with pole bound twenty-six. Its one channel is \(BB\) paired with \(AC\), with pole bound twenty-four. Write

\[
F(z)=\sum_{w=8}^{25}p_wz^{w-26}
+\sum_{w=8}^{23}q_w(1-z)^{w-24}.
\]

Each coefficient is the full Virasoro Ward sum over the corresponding primary spectral products. The zero-channel products at weights \(8,12,14,16,18\) are already fixed. At weight eighteen this includes both the \(Q_{18}\) composite and the primitive \(D\). The zero-channel products at \(20,21,22,23,24,25\) are six unknown aggregates; this includes all possible multiplicities and odd channels.

The one-channel products at weights \(8,12,14,16,18,20\) are fixed. At twenty, the composite contribution is calculated by the full two-dimensional Gram inverse, and the primitive contribution is

\[
\frac{C_{BBE}C_{ACE}}{ay}
=\frac{t_E g^2}{a^2},
\qquad t_E=\frac{aC_{ACE}}{yg},
\]

with its sign fixed by \(AABE\). The one-channel weight-twenty-two product is the seventh unknown:

\[
t_{22}^{AC,BB}
=\frac{\langle\Pi_{22}(A_{(-1)}C),\Pi_{22}(B_{(1)}B)\rangle}{ay}.
\]

The normalized \(AA\)-\(BC\) composite pairings at weights sixteen and eighteen used in the zero channel are obtained from the regular one-channel coefficients of the already fixed \(AABC\) function. This avoids assuming any undetermined \(BC\) row.

## Exact solve

At infinity the lowest \(AB\) primary is \(A\), so

\[
F(z)=O(z^{-12}).
\]

There is no polynomial ambiguity. Cancelling eleven inverse powers gives a rank-seven linear system for the seven unknowns. It has a unique exact rational solution. The solution satisfies every infinity equation and the full identical-\(B\) covariance identity

\[
F(z)=z^{-30}F(1/z).
\]

The exponent follows from the dilation exchanging the two middle \(B\) insertions: \(8-2\cdot12-14=-30\).

In particular,

\[
t_{22}^{AC,BB}
=\frac{
39484698099293858034725472914097647649158387522280150507657291535012563706293174652688787724556717188334359792007873
}{
3028632217750115324221880871596635613003315653114087201351953755035586265173630216390828521990975910491431195312500
}.
\]

The six other exact products and the full rational function are recorded in [e8-abbc-result.json](e8-abbc-result.json).

## Complete composite coordinate

At weight twenty-two the primary space has dimension three and is entirely composite. The [\(AC\) Gram calculation](e8-ac-composite-gram.md) proves that

\[
P_{22}=\Pi_{22}(A_{(-7)}A),\quad
Q_{22}=\frac{\Pi_{22}(A_{(-3)}B)}{ax},\quad
R_{22}=\frac{\Pi_{22}(A_{(-1)}C)}{ay}
\]

form a nondegenerate basis. The first two pairings of \(W_{22}=\Pi_{22}(B_{(1)}B)\) with this basis come from \(AABB,ABBB\); the third is the value just calculated.

The exact Gram inversion therefore fixes all three coordinates of \(W_{22}\). Both \(Gq=\text{pairings}\) and \(q^TGq=\|W_{22}\|^2\) hold exactly; the norm on the right was independently computed from \(BBBB\). The coordinates are displayed in the linked Gram note and stored in its JSON result. There is no remaining norm or orientation branch.

Together with the previously separated primitive and composite directions at eighteen and twenty, this resolves every singular \(BB\) coefficient. The odd-primary channels in an identical \(BB\) OPE vanish by Bose symmetry; their descendants are already accounted for in the even-primary Ward blocks.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-abbc.py
uv run research/sixd-ade-chiral-algebra/work/e8-ac-composite-gram.py
~~~

The first script completed in about \(0.8\) seconds, with rank seven, all eleven infinity residuals zero, and full inversion residual zero. The second verifies the composite Gram inversion and independent norm. The next comparison rows are \(AD,BC\); the [fourth-pole loop](e8-bb-jacobi.md) records which of their coefficients follow algebraically and which boundary terms require separate treatment.
