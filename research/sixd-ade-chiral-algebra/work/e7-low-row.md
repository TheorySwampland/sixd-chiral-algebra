# E7 low-row Jacobi and boundary reconstruction

The E7 generating OPE comparison reduces to a finite set of already reconstructed rational functions and nonresonant mode identities. The initial \(AA,AB,BB\) rows determine the \(AC\) row after one additional primary-projected Jacobi calculation. The \(AD,BC\) rows have two genuine mode resonances, but their outputs contain only composites; a common primary Gram matrix and four uniquely reconstructed rational functions determine those boundary coefficients. The remaining rows through total input weight twenty-two then follow algebraically. The [highest-generator elimination](e7-high-row.md) supplies every larger pair.

This deduction is dated 2026-11-15 and awaits independent review. It assumes the selected physical low point, complete \(AA,AB,BB\) data, and the stated nondegenerate PBW/primary spaces. It is a comparison argument: a candidate must lie in that same regular regime. No conclusion is inferred merely from generator degrees and central charge.

## Convention and selected point

Use the primary fields

\[
T,A,B,C,D,E,F,
\qquad \operatorname{wt}(A,B,C,D,E,F)=(6,8,10,12,14,18),
\qquad c=9583.
\]

The finite reconstruction uses the unit-field notation of [the sextic note](e7-quantum.md), with \(X=x^2\), \(V=v^2\), \(U=u^2\), and \(Y=y^2\). The selected point is

\[
X=\frac{1148224931277841751104}{647549372363784217593175},
\qquad
V=\frac{3060772705878526454936576}{3362204552513037092723885625}.
\]

Its weight-twelve and weight-fourteen Gram data are retained in the existing JSON records. The required minors are nonzero. In particular, the primitive \(AB\to D\) and \(BB\to E\) directions are nonzero, so one may rescale primary generators to write

\[
A_{(1)}A=C+P_{10},\quad
A_{(1)}B=D+P_{12},\quad
B_{(1)}B=E+P_{14}.
\tag{1}
\]

The correction fields are fixed derivatives and composites of lower generators. It is also legitimate to use the corresponding raw recursive fields; primary projection merely makes the leading coefficients in the mode calculations transparent.

## New projected Jacobi data

Project \((A,B,B)\) Jacobi onto the unit weight-ten primary \(C\). In VOA mode notation,

\[
[A_{(m)},B_{(n)}]B
=\sum_{j\geq0}\binom mj(A_{(j)}B)_{(m+n-j)}B,
\qquad m+n=10.
\tag{2}
\]

The only unknown primary contractions are

\[
p_{14}=\frac{\langle v_{BB}^{14},v_{AC}^{14}\rangle}{uy},
\qquad
q_{12}=\frac{\langle v_{AB}^{12},v_{BC}^{12}\rangle}{uy}.
\]

The weight-twelve contraction \(\langle v_{BB}^{12},v_{AC}^{12}\rangle\) is already fixed by the common two-dimensional Gram space. All lower primary products follow from the selected low couplings. Virasoro Ward vectors and descendant Gram matrices turn (2) into eleven rational linear equations for these two unknowns. Rows \(m=1,9\) have determinant \(-13/6\); all eleven residuals vanish at the resulting solution:

\[
p_{14}=-\frac{87465768095718474274775622152698970255469532733361497}
{18183348118539634040590694678344228898797055831116800},
\]

\[
q_{12}=-\frac{32468287886217674111907729342652395049}
{46848973661435789970120965109953923200}.
\tag{3}
\]

The [script](e7-jacobi-low.py) and [exact record](e7-jacobi-low.json) retain the conventions and all scaled entries. No principal-W coefficient enters the calculation.

The first two weight-fourteen pairings of \(v_{AC}\), with the composite directions from \(AA\) and \(AB\), follow from the regular coefficients of the already reconstructed \(CAAA\) and \(AABC\) functions. Equation (3) supplies its third pairing, with \(BB\). Thus the nonsingular weight-fourteen Gram matrix fixes the entire \(AC\) vector, including its primitive \(E\) component and sign. The computed norm agrees exactly with the independent \(ACCA\) coefficient \(q_{14}\).

For an explicitly rational primary basis, set \(A'=A/u\), \(B'=xB/u^2\), and define \(C',E'\) by taking the primitive parts in (1). The resulting coefficient is

\[
C_{A'C'}^{E'}=-\frac{86589550281312}{133638320918023}\neq0.
\tag{4}
\]

The weight-twelve \(AC\) vector was already fixed by its two Gram pairings. At weight fifteen there is only the composite primary from the one-derivative \(AB\) product; the regular weight-fifteen coefficient of \(AABC\) fixes its \(AC\) coupling. The lower \(AC\) primitive coefficients are fixed in [the weight-ten reconstruction](e7-decuplet.md). These data exhaust the \(AC\) singular row.

## The high poles of AD and BC

Use primary normalization (1), and put

\[
X_n=A_{(n)}D,\quad Y_n=B_{(n)}C,\quad \epsilon_n=(-1)^{n+1}.
\]

Ward identities give primitive descendant coefficients \(5/12\) in \(A_{(0)}B\), \(7/12\) in \(B_{(0)}A\), and \(1/2\) in \(A_{(0)}A\). The exact iterate identity for \(C=A_{(1)}A-P_{10}\) and \(D=A_{(1)}B-P_{12}\), combined with skew symmetry, yields for \(n\geq2\)

\[
\epsilon_nY_n=\frac{5n-7}{12}X_n+\text{known},
\qquad
\epsilon_nX_n=\frac{n-1}{2}Y_n+\text{known}.
\tag{5}
\]

Derivatives of higher poles are included among the known terms in descending induction. Every remaining term reduces to the already matched initial rows and \(AC\), using the triangular Wick argument of [the propagation lemma](e6-seed-propagation.md). The determinant is

\[
1-\frac{(n-1)(5n-7)}{24}
=-\frac{(n+1)(5n-17)}{24}.
\tag{6}
\]

Its only roots are \(-1,17/5\), so all integer poles \(n\geq2\) are fixed. These give every \(AD\) and \(BC\) primary channel of weight at most fifteen.

The boundary modes are genuinely resonant. Homogeneously, their relations reduce to

\[
\Delta Y_1=\frac56\Delta X_1,
\qquad
\Delta Y_0=\frac76\Delta X_0+
\text{derivatives of }\Delta X_1.
\]

Using the regular products in the alternative relation \(B\sim A_{(3)}A\) gives the same equations after the full Wick integral is retained. It does not remove this resonance. The next step therefore uses the actual finite composite spaces rather than extending (6) to \(n=0,1\).

## The boundary primary space

The possible new coefficients have weights sixteen and seventeen. Their complete primary bases are

\[
\begin{aligned}
\mathcal P_{16}:&\quad [AA]^{(4)},\ [AB]^{(2)},\ [AC]^{(0)},\ [BB]^{(0)},\\
\mathcal P_{17}:&\quad [AB]^{(3)},\ [AC]^{(1)}.
\end{aligned}
\tag{7}
\]

There is no primitive generator at either weight and no triple non-Virasoro product below weight eighteen. PBW and removal of Virasoro descendants give dimensions four and two, respectively. Concretely, the two-field derivative towers contribute one primary at every derivative order for distinct fields, and only at even orders for identical bosonic fields. At sixteen the four towers in (7) are exactly the possibilities; at seventeen only the two mixed odd-derivative towers remain. Their primary projections retain independent leading two-field PBW components. No singular Virasoro module occurs at the stated positive weights and central charge.

The invariant pairing restricted to each full primary space is nondegenerate: the descendant spaces are nondegenerate and orthogonal to primaries, while the full physical pairing has had its null radical removed. Thus the Gram matrices of (7) are invertible. For odd weight one must keep the ordered three-point/BPZ exchange sign; positivity of an unordered scalar block coefficient is unnecessary.

## The common Gram matrix and boundary pairing

All Gram entries in (7) are determined by complete rational functions already fixed at lower weight:

\[
AAAA,\ AAAB,\ AAAC,\ AABB,\ AABC,\ ABBB,\ AACC,\ BBBB,
\]

and the mixed function

\[
\langle C(\infty)A(1)B(z)B(0)\rangle.
\]

For this last function, the origin has the known \(BB\) singular channels, whose partners are \(AC\) channels of weight at most fifteen. At one, the known \(AB\) singular channels have \(BC\) partners of weight at most thirteen, already fixed by (5). Its infinity behavior is at most \(O(z^{-4})\). Hence its two finite principal parts determine the whole function without a polynomial ambiguity. The coefficients (3) are the primary-projected Jacobi version of this same finite reconstruction.

The pairings of the unknown \(AD\) boundary vector with (7) are determined in the same way by

\[
DAAA,\ DAAB,\ DABB,\ DACA.
\tag{8}
\]

In \(DAAA\), the finite \(AA\) channels have \(AD\) partners of weight at most ten. In \(DAAB\), the \(AA\) and \(AB\) channels have \(BD\) and \(AD\) partners of weights at most eleven and thirteen. In \(DABB\), the \(BB\) and \(AB\) channels have \(AD\) and \(BD\) partners of weights at most fifteen and thirteen. Those \(BD\) poles can be calculated before the boundary problem: their mode numbers are at least six, so the iterate for \(D=A_{(1)}B-P_{12}\) only uses the lower \(BB\) output weights and no unknown \(AD\) coefficient at sixteen or seventeen.

Finally, in \(DACA=\langle D(\infty)A(1)C(z)A(0)\rangle\), both finite channels are the known \(AC\) row paired with \(AD\) at weight at most fifteen. The infinity bounds for the first three functions in (8) are at least \(O(z^{-2})\); for \(DACA\) the bound is \(O(z^{-4})\). They remain valid if the lowest allowed channel happens to vanish. There is again no polynomial ambiguity.

Their regular coefficients give the \(AD\) pairings with the four weight-sixteen basis vectors and the two weight-seventeen basis vectors. Subtract every lower Virasoro family using the already fixed coefficients. Solving in the common nonsingular Gram matrices fixes the two boundary primary vectors uniquely. Descendant coefficients and then the \(BC\) boundary follow from Ward identities and (5)'s boundary equations. This completes \(AD\) and \(BC\) without a physical-to-principal Cartan-coordinate identification.

For example, [e7-degree-twelve.json](e7-degree-twelve.json) contains the explicit \(DAAA,DAAB\) projections. The odd-weight entries there are ordered block coefficients; their known exchange phase must be included when they are used as Gram pairings. Equality of the ordered functions gives equality of the pairings in either convention.

## The next three rows

Once \(AD,BC\) agree completely, consider total input weight twenty. Write

\[
X_n=A_{(n)}E,\qquad Y_n=B_{(n)}D.
\]

Using \(D=A_{(1)}B-P_{12}\), for \(n\geq2\) the coefficient determining \(Y_n\) is

\[
\epsilon_n+1-\frac{5(n+1)}{12}.
\]

It has no integer zero: for even \(n\) it is \(-5(n+1)/12\), while for odd \(n\) its only possible zero would have \(n+1=24/5\). Using \(E=B_{(1)}B-P_{14}\) next fixes \(X_n\) from these high poles. At \(n=1\) the relation is \(X_1=7Y_1/6+\text{known}\). Define the new raw generator \(F=A_{(1)}E\), or take its primary triangular replacement, so that \(X_1\) is identified in the two algebras. Its primitive coefficient is nonzero by the established gradient edge.

The simple pole is fixed by the identical-field \(CC\) row. Let \(q=C_{AC}^{E}\neq0\), as established by (4). The Ward coefficient of \(\partial E\) in \(A_{(0)}C\) is \(5q/14\). The iterate for \(C=A_{(1)}A-P_{10}\) gives, for a difference with the higher poles and \(F\) already identified,

\[
\Delta(C_{(0)}C)=-\frac{9q}{7}\Delta(A_{(0)}E).
\]

But the left side vanishes by self-skew symmetry, since every higher \(CC\) pole is already fixed. Thus the \(AE\) simple pole agrees, and the corresponding \(BD\) boundary equation fixes its simple pole as well. This determines \(AE,BD,CC\).

At total weight twenty-two, \(CD\) follows from \(C=A_{(1)}A-P_{10}\): the \(AD\) singular coefficients have weight at most seventeen and therefore contain no \(F\) family, while every needed \(A\) action is now known. The alternative expression \(qE=A_{(1)}C+\text{lower}\) then determines \(BE\) by the iterate identity, with nonzero coefficient \(q\epsilon_n\) at every descending pole. No new parameter remains in either row.

## Consequence

All eleven generating pairs of total input weight at most twenty-two are fixed. The exact nonresonant systems in [e7-high-row.md](e7-high-row.md) then determine \(AF,DD,BF,DE\), and the recursive propagation determines the remaining pairs. Thus the specified finite reconstruction supplies a complete generating-OPE comparison in the regular PBW regime. The principal comparison-point hypotheses remain separate from this algebraic result; they must be checked before claiming the physical principal-W identification.

The [new script](e7-jacobi-low.py) was executed successfully. It checks all eleven projected Jacobi equations, the nonsingular two-variable solve, the complete weight-fourteen \(AC\) vector, and its agreement with the independently reconstructed \(ACCA\) norm. The boundary and all-mode uniqueness steps above use complete rational-function and iterate arguments, not a finite sample of mode values.
