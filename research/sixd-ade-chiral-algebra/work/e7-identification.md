# E7 identification from the selected seed and exact propagation

Under the physical PBW/index and protected-gradient inputs established in this unit, the E7 chiral algebra is conformally isomorphic to the simple principal algebra at the specified level:

\[
V_{E_7}\cong\mathcal W_{-19}(E_7,f_{\mathrm{prin}}),
\qquad c=7+4\cdot18\cdot133=9583.
\]

The actual Casimir images strongly generate, by the prior physical PBW and character argument. The quantum comparison is completed by the selected low-coupling point, a finite primary-Gram reconstruction, and exact mode propagation. This is a conditional identification on the explicitly retained physical framework, dated 2026-11-15; the new deductions and their synthesis await independent review.

## Input and comparison object

The [physical PBW result](physical-pbw-theorem.md) gives independent ordered derivative monomials in the actual Casimir images and, with the stated exact index framework, strong generation in weights

\[
2,6,8,10,12,14,18.
\]

It also supplies finite-dimensional graded pieces and a nondegenerate physical invariant pairing after null removal. The [reflection-phase result](schur-reflection-phase.md) gives the real positive-norm conventions used for the even-weight primitive coupling squares in the finite parameter selection. No conjectural principal OPE is used to obtain these inputs.

For the comparison, take the universal principal algebra \(\mathcal W^{-19}(E_7,f_{\mathrm{prin}})\). Its shifted level is \(k+h^\vee=-1\). The [negative-level nondegeneracy proof](principal-negative-level-nondegeneracy.md), which applies to every simple principal algebra at real negative shifted level, gives a positive definite invariant Hermitian form and simplicity at this exact point. Its PBW generators have precisely the displayed weights. Virasoro-primary primitive representatives are obtained by projecting away from derivatives and normally ordered composites of lower strong generators; positivity and PBW ensure they remain nonzero.

The primitive gradient tests used in parameter selection also hold in this mathematical comparison object. Its noncritical Miura map modulo \(C_2\) is the Chevalley restriction embedding. The Heisenberg pole-two lemma proved in [the principal Miura note](principal-d-miura.md#pole-two-lemma-in-the-heisenberg-algebra) is independent of Lie type: its derivative-free coefficient is the Cartan gradient pairing. In particular, the E7 invariant certificates for \((6,6)\to10\), \((8,8)\to14\), and \((6,14)\to18\) imply the same nonzero primitive coefficients in the principal algebra. Adding decomposable invariant terms to the primitive inputs leaves these nonvanishing conclusions unchanged.

Thus the physical algebra and the exact principal candidate lie in the same finite, nondegenerate primary regime. A generic-level continuity assertion is not used for this step.

## Selection of the complete initial row

Write unit primary fields of weights six, eight, and ten as \(A,B,C\), with

\[
X=(C_{AAB})^2,\qquad V=(C_{ABC})^2.
\]

The [sextic reconstruction](e7-quantum.md), [octic reconstruction](e7-octic.md), and [weight-ten reconstruction](e7-decuplet.md) determine the relevant complete rational functions and their finite coupling constraints. The independent \(AA\to C\) gradient is nonzero; the exact mixed zero-branch argument excludes \(AA\to B=0\). Physical reality and the same finite equations exclude the other denominator branches before division.

The [parameter-selection proof](e7-parameter-selection.md) combines the weight-twelve rank condition with the nonzero weight-fourteen Gram determinant. Its exhaustive real candidate analysis leaves

\[
\boxed{
X=\frac{1148224931277841751104}{647549372363784217593175},\qquad
V=\frac{3060772705878526454936576}{3362204552513037092723885625}.
}
\]

The other initial squares are

\[
U=(C_{ABB})^2=\frac{12114719575382542145886976}{71575493212419497931716706375},
\qquad
Y=(C_{AAC})^2=\frac{7630820960271562702848}{1644548502913321621839125}.
\]

The exact signed formulas determine every lower primitive coefficient. At weight twelve, the \(AA,AB\) primary vectors form a nondegenerate basis; projecting the \(AB\) vector away from the \(AA\) composite defines the degree-twelve primitive \(D\). At weight fourteen, the \(AA,AB,BB\) vectors form a nondegenerate basis; the first two are composite and the third has a nonzero primitive component, defining \(E\).

These statements determine the complete singular pairs \(AA,AB,BB\), including all composite coefficients and descendants. The same finite rational calculations and primary-Gram exclusions apply to the positive principal candidate, so its complete initial row agrees after the same normalization choices.

## Completion of AC

The [low-row Jacobi calculation](e7-low-row.md) projects \((A,B,B)\) onto the weight-ten primary. Only two contractions remain unknown, and the two independent equations have determinant \(-13/6\). Their exact solution, with all eleven projected residuals zero, is recorded in [e7-jacobi-low.json](e7-jacobi-low.json).

Together with regular coefficients of the already fixed \(CAAA\) and \(AABC\) functions, this supplies every pairing of the \(AC\) vector with the weight-fourteen basis. Its computed norm agrees with the independent \(ACCA\) result. The weight-twelve vector and the one-dimensional weight-fifteen composite direction are fixed by the corresponding regular coefficients. Thus the entire singular \(AC\) row agrees.

This calculation also proves \(AC\to E\ne0\), including its sign. In the rational primary basis specified in the low-row record, that coefficient is

\[
q=-\frac{86589550281312}{133638320918023}.
\]

The nonzero alternative generation of \(E\) is used later in the exact mode induction.

## The AD and BC boundary

Normalize the primitive parts so that

\[
C=A_{(1)}A+\text{lower},\quad
D=A_{(1)}B+\text{lower},\quad
E=B_{(1)}B+\text{lower}.
\]

The coupled iterate identities determine every \(AD\) and \(BC\) pole \(n\geq2\). Their scalar determinant is

\[
-\frac{(n+1)(5n-17)}{24},
\]

which has no integer zero in that range. The two boundary modes are resonant and are handled separately, rather than being omitted from the induction.

Their primary outputs have the complete composite bases

\[
\begin{aligned}
h=16:&\quad [AA]^{(4)},[AB]^{(2)},[AC]^{(0)},[BB]^{(0)},\\
h=17:&\quad [AB]^{(3)},[AC]^{(1)}.
\end{aligned}
\]

Here the superscript is the number of derivatives in the underlying normal product, followed by Virasoro-primary projection. PBW gives four and two independent primary directions. These are all available two-field towers; no triple non-Virasoro product or new primitive occurs below weight eighteen. Their independence can be seen before primary projection by removing total derivatives in each two-field jet sector. Distinct field multisets give independent PBW monomials, the identical-field odd-derivative sector has no new class, and the nondegenerate Virasoro descendant projection is triangular with respect to the normally ordered stress-tensor factors. Thus the displayed vectors supply full bases, not merely lists of possible channels.

Their common Gram matrices follow from the fixed functions

\[
AAAA,AAAB,AAAC,AABB,AABC,ABBB,AACC,BBBB,ABBC.
\]

The last function has finite \(BB\) and \(AB\) channels whose partners are \(AC\) through weight fifteen and \(BC\) through weight thirteen. Those partners have already been fixed. Its infinity decay excludes a polynomial ambiguity.

The boundary \(AD\) pairings with these bases similarly follow from \(DAAA,DAAB,DABB,DACA\). Their finite principal parts use only \(AD\) through weight fifteen and \(BD\) through weight thirteen. The latter are higher \(BD\) poles that can be calculated before the boundary step; their iterates do not involve the unresolved weight-sixteen or seventeen \(AD\) coefficients. All four functions decay at infinity, so their full meromorphic values, and hence their required regular coefficients, agree.

The [low-row proof](e7-low-row.md#the-common-gram-matrix-and-boundary-pairing) gives the precise channel bounds. [The explicit degree-twelve calculation](e7-degree-twelve.md) supplies the first two functions and their boundary projections as additional concrete data. Odd-weight BPZ exchange phases are kept consistently in the ordered functions; no sign of an odd scalar block is used as a positivity argument.

The primary Gram matrices are nondegenerate. Solving for these pairings therefore fixes both boundary primary vectors. Ward identities fix their descendants, and the boundary iterate equations fix the \(BC\) vector. This completes the full \(AD,BC\) rows without assuming equality of physical and principal tensor-vacuum coordinates.

## Closure at every higher generator

At total input weight twenty, the high \(BD\) poles have nonzero coefficient

\[
(-1)^{n+1}+1-\frac{5(n+1)}{12},\qquad n\geq2.
\]

They determine the high \(AE\) poles. The pole-two output defines the new raw generator \(F=A_{(1)}E\); its primitive degree-eighteen component is nonzero. An invertible triangular primary change is permitted afterwards. Once \(F\) is identified, self-skew symmetry of \(CC\) removes the only remaining simple-pole difference:

\[
\Delta(C_{(0)}C)=-\frac{9q}{7}\Delta(A_{(0)}E)=0,
\qquad q\ne0.
\]

This fixes \(AE,BD,CC\). Next \(CD\) follows from the iterate for \(C=A_{(1)}A+\text{lower}\); the alternative \(qE=A_{(1)}C+\text{lower}\) fixes \(BE\). Thus all eleven generating pairs of total input weight at most twenty-two agree.

The [highest-generator proof](e7-high-row.md) then uses the primitive Jacobi ratio \(B_{(1)}D=(6/7)F+\text{lower}\) to determine \(AF,DD\), and a second nonresonant system to determine \(BF,DE\). Its coefficients are nonzero at every integer mode, including the separately calculated boundary modes. The general pole-two propagation lemma determines \(CE,CF,EE,DF,EF,FF\). This exhausts all twenty-one unordered pairs among the six non-Virasoro strong generators.

## Conformal and simple identification

Apply the whole finite reconstruction to the regular principal comparison object. The selected seed, Gram projections, rational-function arguments, and mode identities force exactly the same singular generating products. Nonlinear Lie-conformal reconstruction therefore gives a vacuum-, translation-, and conformal-vector-preserving homomorphism between the universal principal algebra and the physical algebra. Both have the same free PBW character in every weight, so this homomorphism is an isomorphism.

The principal universal algebra is already simple by the exact negative-level nondegeneracy result; equivalently, the physical nondegenerate pairing and one-dimensional vacuum identify the simple quotient. Consequently the target level is exactly \(k=-h^\vee-1=-19\), not a nearby generic specialization or another realization with only matching character.

The actual physical Casimir images strongly generate by the earlier PBW/index theorem. Triangular changes made for the quantum computation do not alter their indecomposable classes or that conclusion. Thus both clauses of the E7 target hold within the stated physical framework.

No E7 quantum-OPE gap remains in this assembled conditional argument. The primary-frame and boundary-Gram reasoning, the mode-boundary coefficients, and the earlier physical linking construction remain natural points for eventual independent review. No E8 conclusion is inferred from these E7 degrees or determinants.
