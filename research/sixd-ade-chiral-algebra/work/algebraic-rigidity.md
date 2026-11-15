# Algebraic rigidity

Date: 2026-11-15. Status: exploration result; the universal ADE claim remains unresolved. The low-rank arguments below are conditional on the physical character computed by localization being the exact character of the specified cohomology. They do not assume physical strong generation. The new deductions await independent review.

## Input and distinction

Write \(\mathcal W^k(\mathfrak g)\) for the universal principal W algebra and \(\mathcal W_k(\mathfrak g)\) for its simple quotient. The target specifies the latter. A PBW statement for the universal algebra alone does not prove simplicity or completeness of the physical cohomology.

For ADE, set \(\psi=k+h^\vee\). The principal central charge is

\[
c=r-12(\rho,\rho)(\psi+\psi^{-1}-2).
\]

At \(\psi=-1\), the strange formula \((\rho,\rho)=h^\vee\dim\mathfrak g/12\) gives \(c=r+4h^\vee\dim\mathfrak g\). Conversely this central charge fixes \(\psi=-1\) within the principal ADE family, as a double root. It does not identify an arbitrary physical vertex algebra as belonging to that family.

The supplied [BRvR index section](../input/arxiv-1404.1079v2/source/sections/S41_index.tex) supplies two relevant facts: lines 50–59 give the interacting A-series ordinary character, after removal of the free tensor and use of the statistics argument; line 63 states that the principal A-series vacuum module at the specified central charge has no additional null states. These are reference results, not derived anew here. The localization-to-exact-six-dimensional-index step is an explicitly retained physical input. The separate [physical completeness note](physical-completeness.md) treats the index more carefully.

The universal PBW theorem is independently stated in [Arakawa, math/0506056v4](https://arxiv.org/pdf/math/0506056), Theorem 4.11.1 and Proposition 4.12.1(ii–iii): the principal generators have weights equal to the exponents plus one. No general ADE simplicity claim is inferred here from affine simplicity alone.

## Embedding lemma

Let \(A\) be a simple conformal vertex algebra and \(V\) a conformal vertex algebra with finite-dimensional homogeneous pieces. A vacuum-preserving conformal homomorphism \(\phi:A\to V\) is injective because its kernel is an ideal and does not contain the vacuum. If

\[
\dim A_h=\dim V_h\qquad\text{for every }h,
\]

then \(\phi\) is an isomorphism, grade by grade. If the strong generators of \(A\) map to the physical Casimir images, physical strong generation follows as a conclusion.

Thus exact character equality becomes decisive after constructing a suitable homomorphism. It is not decisive by itself. In this application, the difficult missing datum is generally the physical OPE embedding.

## Rank one

At \(A_1\), the physical stress tensor has central charge 25, so its OPE gives a homomorphism from the universal Virasoro vacuum algebra. This vacuum algebra is simple and has character

\[
P_2(q)=\prod_{m=0}^{\infty}(1-q^{2+m})^{-1}.
\]

With the exact ordinary character \(\operatorname{ch}V_{A_1}=P_2\), the embedding lemma proves \(V_{A_1}\cong\mathrm{Vir}_{25}\). The degree-two physical image is the stress tensor up to normalization, so it strongly generates. No completeness assumption is used in this deduction.

## Rank two

Here is a complete conditional deduction for \(A_2\), extending the rank-one argument. Assume the exact physical ordinary character is

\[
\operatorname{ch}V_{A_2}=P_{2,3}(q)
=\prod_{m\geq0}\frac{1}{(1-q^{2+m})(1-q^{3+m})},
\]

and use the physical stress tensor \(T\), central charge \(c=98\), and the nonzero degree-three half-BPS image \(w\). The physical two-point pairing is nondegenerate after null removal. The actual \(w\) is a Virasoro primary: its half-BPS origin gives global primarity \(L_1w=0\); \(L_2w\) lies in the absent weight-one space; and \(L_3w\) has zero pairing with the vacuum because \(L_{-3}\mathbf1=L_{-1}T\) is orthogonal to a global primary. Higher positive modes have negative output weight. Thus only a scalar normalization is needed: write \(W\) for the rescaled actual image with \(\langle W,W\rangle=c/3\). No addition of \(\partial T\) to the physical Casimir is used.

### Low weight saturation

Expanding the exact character gives the following dimensions and independent states. The symbols in the last column are states acting on the vacuum or on \(W\), with conventional Virasoro modes.

| Weight | Dimension | State basis |
| --- | --- | --- |
| 0 | 1 | \(\mathbf1\) |
| 1 | 0 | — |
| 2 | 1 | \(L_{-2}\mathbf1\) |
| 3 | 2 | \(L_{-3}\mathbf1, W\) |
| 4 | 3 | \(L_{-4}\mathbf1,L_{-2}^2\mathbf1,L_{-1}W\) |
| 5 | 4 | \(L_{-5}\mathbf1,L_{-3}L_{-2}\mathbf1,L_{-2}W,L_{-1}^2W\) |

Independence here does not assume strong generation. The Virasoro vacuum subalgebra is simple at \(c=98\). More explicitly, its Gram determinants at weights four and five, in the displayed bases, are

\[
\frac{c^2(5c+22)}2,\qquad 2c^2(5c+22),
\]

both nonzero. The primary \(W\) and all its descendants are orthogonal to vacuum descendants by invariance of the pairing. Its level-one norm relative to its top norm is \(2h=6\). Its level-two Gram matrix, divided by its top norm, is

\[
\begin{pmatrix}4h+c/2&6h\\6h&4h(2h+1)\end{pmatrix}_{h=3,c=98}
=\begin{pmatrix}61&18\\18&84\end{pmatrix},
\qquad\det=4800.
\]

The listed states therefore exhaust every physical weight space through weight five. This is the finite-dimensional step that would be missing if one merely postulated a W-type generating set.

### OPE closure

Every singular coefficient of \(W(z)W(0)\) has weight at most five, so the table exhausts its possible channels. The primary self-coupling \(C_{WWW}\) vanishes: locality of three identical bosonic fields of odd integer weight reverses the sign of their three-point function under interchange. Hence the entire Virasoro family of \(W\) has zero coefficient in this OPE. The remaining singular terms belong to the vacuum Virasoro family and are fixed by Ward identities.

With \(\Lambda=:TT:-\tfrac3{10}\partial^2T\), the resulting OPE is

\[
\begin{aligned}
W(z)W(0)\sim{}&\frac{98/3}{z^6}+\frac{2T}{z^4}+\frac{\partial T}{z^3}\\
&+\frac{\frac1{16}\Lambda+\frac3{10}\partial^2T}{z^2}
+\frac{\frac1{32}\partial\Lambda+\frac1{15}\partial^3T}{z}.
\end{aligned}
\]

Together with the stress-tensor OPE and primarity of \(W\), these are precisely the universal Zamolodchikov W3 relations at \(c=98\), or \(\mathcal W^{-4}(\mathfrak{sl}_3)\). A primary-source formulation of the universal W3 algebra and its OPE appears in [Fehily–Ridout, *Modularity of Bershadsky–Polyakov minimal models*](https://doi.org/10.1007/s11005-022-01536-z), Section 3.1, Definition 3.1; their \(W\) has an explicitly stated nonstandard rescaling. The standard normalization above is also equations (3.5)–(3.7) of the Bouwknegt–Schoutens reference cited by the supplied paper.

Thus the actual fields define a conformal homomorphism

\[
\mathcal W^{-4}(\mathfrak{sl}_3)\longrightarrow V_{A_2}.
\]

The supplied no-additional-null result makes the source simple, so the map is injective. Its PBW character is \(P_{2,3}\), equal to the exact physical character at every weight; the embedding lemma makes it surjective. Both clauses of the \(A_2\) target follow, conditional on the stated physical character input. The proof does not assume global physical strong generation. All higher OPEs and relations follow from the vertex-algebra isomorphism, not from bounded correlator matching alone.

## Additional simplicity argument

An optional derivation supports the rank-two no-null input without misusing a generic-level Drinfeld–Sokolov theorem. This is a derived lemma, not a direct theorem quoted from the source.

[Carpi–Tanimoto–Weiner, arXiv:1910.08334v2](https://arxiv.org/abs/1910.08334v2), Corollary 3.4 at zero Heisenberg charge and Theorem 3.8, construct a positive invariant form on a shifted W3 vacuum cyclic module for \(c\geq2\). Their Section 3.2 shift changes only negative Heisenberg modes; the zero mode and positive modes are unchanged. On the polynomial Fock space, it is implemented by the invertible translation \(S:P(x)\mapsto P(x+a)\), which fixes the vacuum. Infinitely many shift constants cause no problem because each polynomial involves finitely many variables. Conjugation preserves the locally finite normal-ordered mode formulas.

The shifted cyclic module is consequently isomorphic to the ordinary Miura vacuum image. The latter map is injective: in the filtration by Heisenberg polynomial degree the leading symbols of \(T,W\) are the independent quadratic and cubic \(A_2\) invariants; their jets remain algebraically independent because the Chevalley map has invertible Jacobian on the regular locus. The PBW monomials therefore remain independent. The positive invariant form transfers to the universal W3 algebra. A positive-energy cyclic unitary vacuum module with a one-dimensional ground space is irreducible, proving simplicity in particular at \(c=98\). This argument is not needed for the current conditional physical result and has not undergone separate independent review.

## Higher rank boundary

The rank-two closure argument does not automatically extend to the full A-series. At rank at least three, the \(W_3W_3\) OPE can contain a new weight-four primary; its coupling is not fixed by Virasoro Ward identities. One must identify the relevant universal-W parameter and show the physical Casimir images are the required fields. [Linshaw, arXiv:1710.02275](https://arxiv.org/abs/1710.02275), constructs a two-parameter universal W-infinity algebra; central charge alone is only one parameter. That theorem has generating hypotheses and cannot be used to prove those hypotheses for the physical algebra.

The degree list alone is also not a universal rigidity theorem. The supplied BRvR source, index section footnote at line 65, records an additional \(A_4\)-type crossing solution with singular vectors for arbitrary central charge. This is an obstruction to a simplistic generator-degree-plus-central-charge argument, not a counterexample to the physical conjecture or to a stronger free-generation uniqueness statement.

For \(D_{2m}\), degree \(2m\) occurs twice. Raw coefficients attached to a selected degree-\(2m\) current are basis-dependent: one must allow an invertible change in that primitive degree space and permitted lower-degree composites. Choosing a Pfaffian basis requires additional outer-automorphism structure. No algebraic obstruction to the correctly basis-independent target was found.

For general ADE the useful remaining target is a physical homomorphism from the principal W algebra, together with exact character control. The available deductions establish a precise route and the two lowest-rank conditional cases; they do not determine the universal proposition.

The subsequent [rank-three argument](rank-three-closure.md) controls the needed weight-six composite by its half-BPS symbol and obtains the conditional A3 identification. The [rank-four identification](rank-four-identification.md) then derives closure at every coupling using finite correlators and mode identities, excludes the exotic branch, and obtains the conditional A4 identification. These advances do not assume a universal generator-degree uniqueness theorem.
