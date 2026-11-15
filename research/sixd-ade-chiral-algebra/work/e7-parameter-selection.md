# E7 parameter selection by two primary Gram spaces

The finite E7 coupling curve is reduced to one physical point. A weight-twelve rank condition first leaves finitely many candidates. The weight-fourteen Gram determinant and one additional Cartan-gradient certificate exclude both remaining large-coupling branches. This fixes the complete initial singular OPEs of the weight-six and weight-eight fields, with normalized higher primaries chosen by the displayed Gram projections. It does not, by itself, determine every remaining strong-generator pair.

This is a new calculation dated 2026-11-15, pending independent review. It retains the physical PBW, invariant pairing, gradient comparison, and real primitive normalization inputs of [e7-quantum.md](e7-quantum.md). No principal E7 structure constant is supplied to the elimination.

## Previous variables

Use real unit primary fields \(A_6,B_8,C_{10}\), at \(c=9583\). The previously reconstructed data are

\[
X=(C_{AAB})^2,\quad V=(C_{ABC})^2,\quad
U=(C_{ABB})^2,\quad Y=(C_{AAC})^2,
\]

with \(X,V,U,Y>0\). Write

\[
P=C_{AAA}C_{ABB},\qquad B_*=C_{AAB}C_{BBB},
\qquad p_{10}=C_{AAC}C_{BBC}.
\]

The mixed sextic–octic correlator fixes \(U,P,B_*,p_{10},p_{12},p_{14},w^2\) as the exact affine functions of \(X,V\) in the earlier note. Set

\[
S=\alpha P+\beta U,
\quad \alpha=\frac{209315479477}{128296806525},
\quad \beta=\frac{93595}{65542}.
\]

The same note gives

\[
Y=\frac{P^2+U(\kappa_1X-\kappa_0)}{\kappa_2U},
\qquad F(X,V)=V\bigl[P^2+U(\kappa_1X-\kappa_0)\bigr]-\kappa_2XS^2=0.
\]

All fixed rational constants are carried exactly in the scripts. The [octic reconstruction](e7-octic.md) and [decuplet reconstruction](e7-decuplet.md) give the additional crossed products used below. Their full rational crossing identities were verified before imposing any rank condition.

## Weight-twelve Gram matrix

For two fields \(I,J\), let \(v_{IJ}^{(h)}\) denote their OPE coupling vector projected to the full Virasoro-primary space of weight \(h\). The E7 PBW character gives two primaries at weight twelve. Use the three vectors

\[
v_{AA}^{(12)},\qquad \sqrt{U/X}\,v_{AB}^{(12)},\qquad v_{BB}^{(12)}.
\]

The positive scalar rescaling only removes square roots from their Gram entries. It does not change their span or rank. Their rational Gram matrix has the form

\[
G_{12}=\begin{pmatrix}
g_{11}&g_{12}&p_{12}\\
g_{12}&Uw^2/X&g_{23}\\
p_{12}&g_{23}&g_{33}
\end{pmatrix}.
\]

The entries are extracted from complete rational correlators, subtracting all lower Virasoro families. In particular, \(g_{11}\) is the weight-twelve regular coefficient of \(AAAA\), and \(g_{12}\) is the corresponding \(AAAB\) coefficient. The [primary-Gram script](e7-primary-gram.py) gives their explicit coefficients in [e7-primary-gram.json](e7-primary-gram.json). The octic functions give \(g_{23}\) and \(g_{33}\); the complete rational matrix is stored in [e7-gram-constraint.json](e7-gram-constraint.json).

Since the primary space has dimension two,

\[
\det G_{12}=0.
\]

After clearing denominators, its numerator is an irreducible polynomial \(G(X,V)\) of total degree nine, coprime to the prior cubic \(F\). The resultant with respect to \(V\) has degree twenty-seven in \(X\). Its exact factorization has eight linear factors, one quadratic, and one cubic. All coefficients and factors are preserved in [e7-gram-resultant.json](e7-gram-resultant.json).

For additional necessary equations, the decuplet calculation gives two cubic numerators from \(AABC\) and one degree-five numerator equating its \(BCC\) coefficient with the independent \(ACCA\) result. These are included when computing each fiber in \(V\). No assumption is made that clearing denominators preserves equivalence at their zeros: those fibers are considered separately and discarded only using the previously established physical conditions.

## Exhaustive physical candidate list

The quadratic factor has strictly negative discriminant. All coefficients of the cubic factor have the same nonzero sign, so it has no positive real root. Among the linear factors, two give negative \(X\), one gives \(X=0\), and two give a fiber with \(U=0\) or \(Y=V=0\). All are excluded by the physical inequalities already proved in the earlier calculation.

For each remaining positive \(X\), the exact greatest common divisor of all specialized constraint polynomials is linear in \(V\). Thus no additional nonrational \(V\) branch is omitted. The complete candidate list is:

| Branch | \(X\) | \(V\), approximately |
| --- | --- | --- |
| I | \(1148224931277841751104/647549372363784217593175\) | \(0.000910347\) |
| II | \(13250773821581200046401607337345/340360370370692644129260160967\) | \(1375.37946\) |
| III | \(3274369212587779274624967951232695/2776470100941541799416251676319\) | \(21721.00686\) |

Their approximate \(X\) values are \(0.00177318515\), \(38.93160008\), and \(1179.32810135\). Exact \(V,U,Y\) values for every fiber, including the discarded ones, are stored in the resultant record. The decimals are only labels for the branches; the elimination and exclusions use exact arithmetic.

## A required nonzero determinant at weight fourteen

The primary space at weight fourteen has dimension three. Reconstruct the Gram matrix \(G_{14}\) of the same three OPE vectors, with the same rescaling of the \(AB\) vector. The sextic self and mixed functions give the regular coefficients; \(p_{14}\), the octic three-one coefficient, and the octic self coefficient give its remaining entries. The [exact script](e7-positive-gram.py) subtracts the weight-twelve descendants as well as every lower family. It obtains:

| Branch | Signs of the leading principal minors of \(G_{14}\) |
| --- | --- |
| I | \(+,+,+\) |
| II | \(+,+,0\) |
| III | \(+,-,0\) |

All zeros are exact. More than semipositivity is available: these three physical coupling vectors must be independent.

The first two span the two composite primary directions, represented by the primary projections of the weight-fourteen two-derivative \(AA\) product and \(:AB:\). Their classes are independent by physical PBW. Concretely, in the two-\(A\) derivative sector, \(D^2(:AA:)\) contains both \(:A D^2A:\) and \(:(DA)^2:\); one independent relative-derivative direction remains. A Virasoro \(L_{-2}\) descendant of \(:AA:\) additionally contains the independent \(:TAA:\) monomial, so it cannot remove this direction. The \(:AB:\) direction has a distinct two-generator PBW monomial. Descendants of other lower primaries do not remove either class. Neither projection has a primitive degree-fourteen component, because it is built from lower generators and their derivatives.

The \(BB\) vector does have such a primitive component. The [additional gradient certificate](e7-octic-gradient.py) computes

\[
\nabla f_8\cdot\nabla f_8
\notin\mathbb C[f_2,f_6,f_8,f_{10},f_{12}]_{14,\,\mathrm{decomposable}}.
\]

Using the E7 root invariants from [exceptional-seed.md](exceptional-seed.md), the eight-column evaluation matrix, consisting of all seven decomposable monomials and this gradient, has determinant

\[
352888\pmod{1000003}\ne0.
\]

The points, matrix, and monomials are recorded in [e7-octic-gradient.json](e7-octic-gradient.json). This is an exact characteristic-zero nonvanishing certificate. Adding decomposable terms to the primitive octic cannot change this primitive component: in each cross-gradient term at least one lower invariant factor remains. The physical pole-two comparison therefore proves \(BB\to w_{14}\ne0\).

Thus the three vectors are a basis of the full primary space. The physical invariant pairing is nondegenerate there, since the lower Virasoro descendant blocks are nondegenerate and the full pairing has no nulls. Therefore \(\det G_{14}\ne0\). Branches II and III contradict this necessary condition. This exclusion uses PBW and the Cartan gradient; it does not need a global VOA unitarity assumption. Independently, [the finite reflection-phase lemma](schur-reflection-phase.md) makes the even-weight Gram matrix positive and already excludes branch III at weight twelve.

## Selected quantum data and scope

The unique surviving point is

\[
\boxed{
X=\frac{1148224931277841751104}{647549372363784217593175},\qquad
V=\frac{3060772705878526454936576}{3362204552513037092723885625}.
}
\]

It gives

\[
U=\frac{12114719575382542145886976}{71575493212419497931716706375},\qquad
Y=\frac{7630820960271562702848}{1644548502913321621839125}.
\]

All visible primitive couplings now follow from the signed formulas in the earlier note. The initial \(AA\) OPE is complete. In the \(AB\) OPE, its weight-twelve vector is determined by its norm and its projection onto the \(AA\) composite; the remaining component defines the normalized primitive \(D_{12}\). Its squared coefficient is \((X/U)\det G_{12}^{[2]}/g_{11}\ne0\).

For the \(BB\) OPE, the weight-twelve vector is determined in that two-dimensional basis. At weight fourteen its two composite projections and its norm define the normalized primitive \(E_{14}\); the squared new coefficient is \(\det G_{14}/\det G_{14}^{[2]}\ne0\). Choosing its sign completes the whole singular \(BB\) OPE. Thus every initial \(AA,AB,BB\) singular coefficient, including the composite channels, is fixed in a common primary/PBW basis.

The remaining E7 target is propagation to all other strong-generator pairs, or an equivalent complete presentation. The present calculation selects the low quantum data and supplies the required initial pairs; it does not declare the full E7 vertex algebra identified from those pairs alone.

## Reproduction

Run the following, after the octic and decuplet data scripts linked above:

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e7-primary-gram.py
uv run research/sixd-ade-chiral-algebra/work/e7-gram-elimination.py
uv run research/sixd-ade-chiral-algebra/work/e7-positive-gram.py
uv run research/sixd-ade-chiral-algebra/work/e7-octic-gradient.py
~~~

The first script writes the exact weight-twelve matrix. The second writes the resultant, factorization, specialized fibers, and physical candidate tests. The third writes all three exact weight-fourteen matrices and their minors. The fourth reproduces the nonzero primitive-gradient determinant. The optional four-vector rank test using the \(AC\) vector at weight twelve also vanishes on the three intermediate candidates; it did not distinguish the branches and is retained in [e7-ac-gram.json](e7-ac-gram.json) as a nonselecting check.
