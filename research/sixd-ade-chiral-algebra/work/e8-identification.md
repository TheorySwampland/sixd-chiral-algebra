# E8 identification from finite reconstruction and propagation

Under the physical PBW/index and protected-gradient framework established in this unit, the E8 chiral algebra is conformally isomorphic to the simple principal algebra at the specified level:

\[
\boxed{
V_{E_8}\cong\mathcal W_{-31}(E_8,f_{\mathrm{prin}}),
\qquad c=8+4\cdot30\cdot248=29768.
}
\]

The actual Casimir images freely strongly generate in weights \(2,8,12,14,18,20,24,30\). The quantum comparison is completed by exact seed correlators, finite primary pairings, and mode propagation covering every generating singular product. This is a conditional identification on the explicitly retained physical framework, dated 2026-11-15; the new deductions and their synthesis await independent review.

## Physical input and exact comparison object

The [physical PBW theorem](physical-pbw-theorem.md) proves independence of the ordered derivative monomials in the actual Casimir images, using the stated supersymmetry-descent, regular free-tensor infrared, and Casimir vacuum-function inputs. The [exceptional character argument](exceptional-global-index.md), within global factorization whose blocks are physical six-dimensional BPS indices, supplies the matching ordinary-character bound. Thus

\[
\operatorname{ch}V_{E_8}
=\prod_{d\in\{2,8,12,14,18,20,24,30\}}
\prod_{m\geq0}(1-q^{d+m})^{-1},
\]

and the actual Casimir images form a PBW strong-generating set. The physical local cohomology and null removal supply its nondegenerate invariant pairing. The [reflection-phase result](schur-reflection-phase.md) supplies the real positive-norm conventions used for even-weight primitive coupling squares and the primary-frame comparisons. Odd-channel BPZ exchange signs are retained in the ordered correlators; they are not converted into positivity assumptions.

The [secondary OPE comparison](secondary-ope-comparison.md) identifies the highest-R second-pole component with the Cartan gradient contraction. Together with [the exceptional invariant certificates](exceptional-seed.md), it gives the nonzero primitive edges

\[
(8,8)\to14,\quad (8,12)\to18,\quad
(8,14)\to20,\quad (12,14)\to24,\quad (14,18)\to30.
\]

The additional exact certificates in [e8-extra-gradient.json](e8-extra-gradient.json) also give \((8,24)\to30\) and \((12,20)\to30\). These facts concern primitive coefficients modulo lower invariant products. They justify every recursive change of strong generator used below.

For the comparison object take the universal principal algebra

\[
U=\mathcal W^{-31}(E_8,f_{\mathrm{prin}}).
\]

Its shifted level is \(k+h^\vee=-1\), and

\[
(\rho,\rho)=\frac{30\cdot248}{12}=620,\qquad
c=8+48\cdot620=29768.
\]

The [negative-level nondegeneracy proof](principal-negative-level-nondegeneracy.md) applies to every principal algebra at real negative shifted level. It gives a positive definite invariant Hermitian form and simplicity at this exact point, not merely at generic nearby levels. The universal principal PBW degrees are the same eight degrees displayed above. Primitive primary representatives obtained by orthogonal projection away from lower-generator composites and derivatives remain nonzero.

The principal comparison also has the same nonzero gradient edges. Its noncritical Miura map modulo \(C_2\) is Chevalley restriction, and the [Heisenberg pole-two lemma](principal-d-miura.md#pole-two-lemma-in-the-heisenberg-algebra) gives the Cartan gradient pairing independently of Lie type. The invariant certificates therefore apply to its primitive symbols as well. No physical Miura realization is assumed.

Both algebras consequently lie in the same finite, nondegenerate PBW regime in which the following reconstruction is unique.

## Selection of the seed

Let \(A,B,C\) be unit primary fields of weights \(8,12,14\), and write

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},
\qquad Y=y^2.
\]

The [complete \(AAAA\) reconstruction](e8-direct-self.md) gives two independent linear relations among \(a^2,x^2,Y\), expressing the first two as positive affine functions of \(Y\). The gradient edge gives \(Y>0\), so \(a,x\ne0\). In particular \(B\) occurs in the fourth pole of \(AA\), and \(T,A\) weakly generate the full algebra.

The [\(AAAB\) correlator](e8-aaab.md) leaves one normalized mixed parameter

\[
\rho=\frac{C_{AAQ_{18}}C_{ABQ_{18}}}{ax}.
\]

Its other channel products are affine in \(\rho\). The same calculation determines positive composite norms \(n_{16}(Y),n_{18}(Y)\), so their subsequent inversions lose no physical branch.

The [\(AABB\) reconstruction](e8-quantum.md) has eleven infinity constraints. Eliminating seven linear spectral products leaves four equations in \(Y,\rho\). Their exact elimination contains, up to nonzero constants,

\[
Y\,n_{16}(Y)(Y-Y_*)=0,\qquad
Y\,n_{16}(Y)(\rho-\rho_*)=0.
\]

The nonzero physical factors select a unique point, with

\[
\boxed{
Y_*=
\frac{1880356059029934077380976948485134659535}
{1257216856700929843575811328673956793682112}.
}
\]

The remaining squared self couplings are

\[
a^2=\frac{29539314980352372883401025}{75340298922270661774489974784},
\qquad
x^2=\frac{953509771192143209350557215336823177155}
{1815512035862549525547147187341569316154656}.
\]

The original rational equations and the full crossing identity vanish at this point. These are derived Ward/crossing data, rather than imported principal structure constants. The same equations apply to the positive principal candidate; its nonzero gradient and primary norms exclude the same vanishing factors. Field signs can therefore be aligned so that \(a,x,y>0\).

## Complete initial four rows

The parameter selection fixes more than a few scalar couplings. The following exact calculations resolve all primitive and composite coefficients in the initial rows.

| Calculation | Coefficient or primary direction resolved |
| --- | --- |
| \(AABB\), after subtracting the known composite at weight eighteen | The nonzero primitive \(AB\to D_{18}\) coefficient |
| [\(ABBB,BBBB\)](e8-abbb.md) and [the weight-twenty Gram matrix](e8-weight20-gram.md) | The signed \(BB\to D_{18}\) coefficient, the nonzero \(BB\to E_{20}\) coefficient, and all lower \(BB\) spectral data |
| [\(AAAC\)](e8-aaac.md) | \(C_{ACC}\) and the \(AC\) projections visible to the \(AA\) composite directions |
| [\(AAAD,AABD\)](e8-aabd.md) | The primitive \(AC\to D_{18}\) coefficient and signed \(ADD,BCD\) products |
| [\(AAAE,AABE\)](e8-aabe.md) | The primitive \(AC\to E_{20}\) coefficient and signed \(ADE,BCE\) products |
| [\(AABC\)](e8-aabc.md) | \(C_{BCC}\), the second weight-twenty \(AC\) composite coordinate, and the oriented odd weight-twenty-one channel |
| [\(ACCA\)](e8-acca.md), [\(ABBC\)](e8-abbc.md), and [the weight-twenty-two Gram inversion](e8-ac-composite-gram.md) | The full remaining \(AC\) and \(BB\) composite vectors, including their orientation |

At weight twenty, the \(AA,AB\) primary projections form the two-dimensional composite basis; the primitive \(E_{20}\) is kept separate. At weight twenty-two, the \(AA,AB,AC\) projections form the full three-dimensional composite basis. The \(ABBC\) function supplies the third pairing of the \(BB\) vector with that basis. The computed coordinates satisfy both the exact linear system and an independent norm equality with \(BBBB\).

The singular \(AA\) channel ends below sixteen, \(AB\) below twenty, \(AC\) below twenty-two, and \(BB\) below twenty-four. The PBW primary counts in these ranges and the retained odd channel make the listed reconstruction exhaustive. Virasoro Ward identities supply every descendant coefficient. Hence the complete rows

\[
AA,\qquad AB,\qquad AC,\qquad BB
\]

agree with the principal comparison object after the same primary and composite normalizations. No claim that these four rows alone constitute a universal presentation is needed.

## The total-weight-twenty-six step

Use the legitimate triangular choices

\[
C=A_{(1)}A+\text{lower},\quad
D=A_{(1)}B+\text{lower},\quad
E=A_{(1)}C+\text{lower},\quad
F=B_{(1)}C+\text{lower}.
\]

The [\(AD,BC\) completion](e8-ad-bc-row.md) solves every pole \(n\geq2\) by the coupled Jacobi determinant

\[
-\frac{(n+1)(7n-25)}{36},
\]

which has no integer zero in that range. The double-pole output introduces \(F_{24}\). Identifying this raw generator fixes \(BC\) at that pole and then \(AD\), with primitive coefficient \(9/7\).

The remaining simple-pole difference is a primary of weight twenty-five. Its complete composite basis consists of the five-derivative \(AB\) and three-derivative \(AC\) sectors. The [computed two-dimensional Gram matrix](e8-boundary25-gram.md) is nondegenerate, with all odd and multiplicity-space subtractions retained.

The \(AABD\) function and [the additional \(DAAC\) reconstruction](e8-daac.md) give both pairings of the \(AD\) boundary vector. The latter has only one unknown low coefficient, \(C_{CCD}\), fixed by its infinity bound; its full \(z^{-12}\) covariance also holds. Exact Gram inversion resolves the boundary vector. The homogeneous relation

\[
\Delta(B_{(0)}C)=\frac{11}{9}\Delta(A_{(0)}D)
\]

then fixes the other simple pole. The new primitive \(F_{24}\) has zero coefficient in the regular \(AB,AC\) products by the chosen orthogonal primitive convention, so its unknown self-norm does not enter this finite comparison.

Thus all six pairs through total input weight twenty-six agree.

## The seven-dimensional boundary at weight twenty-six

The [first middle-row calculation](e8-middle-row.md) fixes the high \(AE,CC\) poles. Their only remaining difference is a primary

\[
K=\Delta(A_{(1)}E)\in\mathcal P_{26},
\qquad
\Delta(A_{(0)}E)=\frac7{26}\partial K.
\]

There is no primitive strong generator at this weight. The complete seven-dimensional primary frame is

\[
[AA]^{(10)},\ [AB]^{(6)},\ [AC]^{(4)},\ [AD]^{(0)},\
[BB]^{(2)},\ [BC]^{(0)},\ [AAA]^{(2)}.
\]

The final triple-\(A\) direction is essential. Its occurrence follows from the symmetric-sector series \(q^{24}/((1-q^2)(1-q^3))\), and the full PBW primary count is seven.

Before comparing this Gram matrix, the boundary proof determines the early \(BD\) modes \(q\geq4\), \(BE,CD,AF\) modes \(q\geq6\), and \(BF,DD\) modes \(q\geq21\), without using \(K\). The last system has output weight at most fourteen and avoids its fifth-mode resonance. Invariance then gives the common raw norm

\[
\langle B_{(1)}C,B_{(1)}C\rangle
=\langle C,B_{(21)}(B_{(1)}C)\rangle.
\]

The already matched lower-primary and descendant corrections give a common norm for the chosen \(F_{24}\). This supplies the \(F\)-family normalization required in the \(ADAD\) and \(BCBC\) principal parts of the Gram reconstruction.

The [boundary reconstruction](e8-s28-boundary.md) proves equality of the complete Gram matrix. Pair-product entries follow from four-point functions with known finite principal parts; the entries involving the triple product follow from fixed \(IAAAA\) functions, \(BBAAA,BCAAA\), and the six-\(A\) function. Their infinity bounds fix the possible constants or exclude polynomial ambiguities. Primary projection is triangular in the independent PBW sectors, and the common descendant projection is nondegenerate, so this is a full invertible frame.

Five pairings of \(K\) with the frame come from the complete \(EAAA,EABA,EACA,EADA,EAAAA\) functions. For the other two, invariant adjunction gives

\[
\langle A_{(1)}E,Q\rangle=\langle E,A_{(13)}Q\rangle.
\]

The full noncommutative Wick formula reduces the \(BB\) and \(BC\) representatives to the early products \(B_{(9)}D\) and \(C_{(11)}D\), together with known lower terms. These early modes are established before the boundary by nonresonant \(BD\) and \(BE/CD\) systems; they do not assume \(K=0\).

All seven pairings of \(K\) therefore vanish, so \(K=0\). This fixes both \(AE\) and \(CC\), including the simple pole. The subsequent \(BD\) iterate has coefficient

\[
(-1)^{n+1}+1-\frac{7(n+1)}{18},
\]

which is nonzero for every nonnegative integer mode. Thus every pair through total input weight thirty agrees.

This boundary step is an exact rational-function and invariant-pairing uniqueness proof. It does not claim that the full seven-by-seven rational matrix was printed numerically.

## Remaining middle row

The [middle elimination](e8-middle-high.md) treats \(AF,BE,CD\) at total input weight thirty-two. Its high-pole determinant is

\[
\frac{7(n+1)(31-7n)}{360},
\]

with no integer root for \(n\geq2\). At the double pole the remaining direction is exactly the allowed primary-coordinate choice of the new weight-thirty generator:

\[
(\Delta AF,\Delta BE,\Delta CD)
=\left(1,\frac56,\frac34\right)H_{30}.
\]

An allowed triangular primary shift of \(G\) removes \(H_{30}\), leaving all previously matched rows unchanged. The independent expression \(F=(7/9)A_{(1)}D+\text{lower}\) then removes the simple-pole null direction. The \(CE\) row follows by ordinary propagation.

For \(BF,DD\), the coupled determinant has one integer resonance, at mode five. The additional iterate from \(F=B_{(1)}C+\text{lower}\) has coefficient one there and fixes it. Both boundary modes have separately nonzero coefficients. Consequently all fifteen pairs of total input weight at most thirty-six agree:

\[
AA,AB,AC,BB,AD,BC,AE,CC,BD,AF,BE,CD,CE,BF,DD.
\]

The weight and Wick remainder checks in the middle notes keep all composite terms; the scalar determinant statements are not being substituted for those checks.

## Highest row and exhaustion

Choose the highest generator by the certified nonzero production \(G=A_{(1)}F+\text{lower}\). The primitive \((A,B,C)\) Jacobi identity fixes the alternative coefficients

\[
B_{(1)}E=\frac56G+\text{lower},\qquad
C_{(1)}D=\frac34G+\text{lower}.
\]

The [highest-row proof](e8-high-row.md) uses these two alternatives to determine \(AG,DE\). Its double- and simple-pole elimination coefficients are \(7/9\) and \(407/540\), both nonzero. The ordinary propagation step then gives the intervening \(CF,EE\) pairs.

A second system determines \(BG,DF\), with boundary coefficients \(7/6\) and \(-907/720\). Every pair in the \(A,B\) base rows is now fixed. The [general pole-two propagation lemma](e6-seed-propagation.md#other-exceptional-application) applied in construction order gives the remaining \(CG,EF,DG,FF,EG,FG,GG\) pairs.

This exhausts all twenty-eight unordered pairs among the seven non-Virasoro strong generators. The stress row is already fixed by the central charge, primarity, and the chosen triangular changes. At each simple-pole boundary the odd output weight places the result in \(C_1\), so the exact Wick integral reduction applies rather than an assumed commutative normal-ordering rule.

## Conformal and simple identification

Apply the whole reconstruction and propagation to \(U=\mathcal W^{-31}(E_8,f_{\mathrm{prin}})\) and to the physical algebra. Their complete singular generating tables agree. Nonlinear Lie-conformal reconstruction gives a vacuum-, translation-, and conformal-vector-preserving homomorphism from \(U\) to \(V_{E_8}\). It is surjective because the displayed fields strongly generate. Equal all-weight PBW characters make its kernel zero.

The universal principal algebra \(U\) is already simple by the exact negative-level nondegeneracy result. Hence the isomorphism is to the required simple quotient \(\mathcal W_{-31}(E_8,f_{\mathrm{prin}})\), at \(k=-h^\vee-1=-31\).

The actual physical Casimir images strongly generate by the original PBW/index argument. Every primary projection, rescaling, and lower-composite shift used for the quantum comparison is triangular and preserves their indecomposable classes. Both clauses of the E8 target therefore hold within the stated physical framework.

No E8 generating-OPE comparison gap remains in this assembled conditional argument. The protected physical linking construction, the finite primary-frame reasoning, and the newly derived mode-boundary eliminations remain points for eventual independent review.
