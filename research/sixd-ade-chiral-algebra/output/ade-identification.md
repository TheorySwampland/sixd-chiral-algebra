# ADE chiral algebra identification

The exploration gives an affirmative conditional derivation of the complete proposition in [Physics Atlas 91](../input/91-sixd-ade-chiral-algebra.md). The result is dated 2026-11-15 and remains pending independent review. It is a new assembled argument, not a claim that the conjecture was already proved in the cited literature.

## Result

On the physical framework inputs listed below, for every simple ADE algebra \(\mathfrak g\), the exact vacuum local-operator cohomology of the specified supercharge satisfies

\[
\boxed{
\chi[T_{\mathfrak g}]
\cong\mathcal W_{-h^\vee_{\mathfrak g}-1}(\mathfrak g,f_{\mathrm{prin}}).
}
\]

This is an isomorphism to the **simple principal quantum W algebra**, preserving the vacuum, translation, and conformal vector. Its central charge is

\[
c=r_{\mathfrak g}+4h^\vee_{\mathfrak g}\dim\mathfrak g.
\]

The actual chiral images of the primitive half-BPS Casimirs strongly generate. Their ordered derivative monomials form a PBW basis. Hence both clauses of the problem are covered: the argument fixes the complete OPE and identifies the physical generators. No center-of-mass tensor, defect sector, different supercharge, or larger auxiliary cohomology is substituted for the specified theory.

## Retained physical input

The derivation takes the standard ADE theories and Casimir assignment stipulated by the problem. It also uses the following explicit framework properties:

* The unitary SCFT local-operator framework, supersymmetry descent, separated-point Ward identities, and local factorization.
* A regular tensor-branch vacuum with rank-many free massless tensor multiplets in the infrared, a nondegenerate kinetic pairing, irrelevant higher-derivative interactions, and the standard Cartan-invariant vacuum functions of the primitive Casimirs.
* The physical sphere-factorization relation for the protected index, with UV-completed six-dimensional Coulomb-branch BPS supercharacters as its local blocks. An arbitrary meromorphic regulator is not substituted for those physical blocks.
* The standard D-series Pfaffian-flip symmetry; the separate D4 proof uses triality.

None of these inputs assumes Casimir strong generation or a principal-W OPE. The physical implications drawn from them are proved in the linked research notes. Constructing the full six-dimensional theories is explicitly outside the problem's target. Deriving sphere factorization itself from first principles is not part of the present result, so the conclusion retains that framework qualification.

## Physical generator proof

The [protected source construction](../work/holomorphic-source-construction.md) produces even linking derivations on the actual holomorphic-topological cohomology. A regular tensor vacuum gives a multiplicative evaluation. Supersymmetry descent makes the response radius independent; its free infrared evaluation is the nondegenerate Cartan-gradient matrix at a regular point.

The [formal-character lemma](../work/hamiltonian-jet-independence.md) then excludes every finite polynomial relation among the Casimir jets. The [product comparison](../work/holomorphic-topological-product.md) identifies this differential ring with the associated graded of the physical chiral algebra. Lifting through the bounded R-filtration proves independence of every ordered derivative monomial in the actual Casimir images.

The [physical parity argument](../work/physical-completeness.md), [central-charge pairing](../work/exceptional-goldstino-pairing.md), and [Weyl–Gaussian index calculation](../work/exceptional-global-index.md) give the matching ordinary character on the stated physical-factorization input:

\[
\operatorname{ch}\chi[T_{\mathfrak g}]
=\prod_{i=1}^{r_{\mathfrak g}}\prod_{m\geq0}(1-q^{d_i+m})^{-1}.
\]

The independent monomials therefore exhaust every graded space. This establishes physical strong generation, rather than using it to assume completeness. The [PBW synthesis](../work/physical-pbw-theorem.md) records this part separately from the quantum identification.

## Complete quantum comparison

| Family | Argument fixing the complete algebra |
| --- | --- |
| A | The [uniform Newton/Ward argument](../work/a-principal-parameter.md) selects the physical parameter in the universal algebra from the prescribed first truncation symbol. The resulting principal map and full character identify every rank. The earlier finite-rank reconstructions supply the small cases. |
| D | The [even-subalgebra comparison](../work/d-series-identification.md) gives the same exact universal specialization. The Pfaffian bottom representation, induced module, and invariant pairing determine the whole odd extension. The separate D4 triality calculation agrees with this conclusion. |
| E6 | [Six initial OPE pairs](../work/e6-identification.md) are fixed by rational correlators and composite Gram projections. Exact mode systems propagate every remaining pair. A separate [global deformation certificate](../work/e6-deformation-cohomology.md) gives an independent conditional E6 route. |
| E7 | [Low-parameter selection and boundary reconstruction](../work/e7-identification.md) fix the initial rows. Primary Gram spaces resolve the resonant boundary; the remaining mode systems have no untreated integer resonance. |
| E8 | [Mixed crossing and the initial-row reconstruction](../work/e8-identification.md) fix six rows. The [seven-dimensional weight-twenty-six boundary](../work/e8-s28-boundary.md) then closes AE/CC, and the middle and highest mode arguments determine all twenty-eight non-Virasoro pairs. |

The [negative shifted-level proof](../work/principal-negative-level-nondegeneracy.md) supplies exact-level simplicity and nondegeneracy of the principal comparison objects through an injective Miura realization and a strict oscillator-growth argument. It distinguishes the cited semidefinite form from the additional strictness deduction. Thus the exceptional comparison uses the actual target level, rather than an unsupported generic-level specialization.

For E8, the last finite step includes the triple-A primary at weight twenty-six. Its common Gram matrix is reconstructed from complete rational functions, and all seven boundary pairings are fixed. The degree-twenty-four primitive norm is first determined by an early higher-mode calculation, preventing circular use of that norm in the Gram matrix. The [middle proof](../work/e8-middle-high.md) treats the fifth-mode resonance separately; the [highest proof](../work/e8-high-row.md) treats both boundary modes explicitly. These facts close the full OPE comparison, beyond any bounded agreement of characters or correlators.

Equality of every generating singular product gives a conformal homomorphism by vertex-algebra reconstruction. The full PBW character makes it an isomorphism. Exact-level simplicity identifies the stated simple principal target. The intermediate triangular changes of primary generators preserve the indecomposable Casimir classes and do not change the already established physical strong-generation statement.

## Evidence and review status

The [research status](research-status.md#reproducible-calculation) links the executed exact scripts and certificates. These include rational crossing residuals, primary Gram coordinates, branch elimination, primitive-gradient determinants, and scalar mode identities. The general conclusions also use the explicit all-weight arguments in the notes; a finite script is not presented as a stand-alone verifier of the ADE theorem.

No quantum reconstruction gap remains in the assembled argument under its stated inputs. The main points for an eventual independent review are the protected linking response, the physical factorization interpretation, the uniform A-series Ward obstruction, the D-series extension, the exceptional finite-primary-frame comparison, and strict principal nondegeneracy at negative shifted level. This exploration follows ENTRY's instruction to prioritize discovery and keep independent review minimal. Its affirmative conclusion should therefore be read as a completed research argument pending review, with the physical framework qualification retained.
