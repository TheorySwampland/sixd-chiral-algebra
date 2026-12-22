# 91. ADE chiral-algebra identification in six-dimensional (2,0) theories

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/hep-th-open-problems-significance-2026-09-28.md#problem-91) · [Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/sixd-q-cohomology-admission-audit-2026-10-22.md) · [Initial survey](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/sixd-q-cohomology-research-2026-10-19.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/evaluation-criteria-v2-2026-09-28.md)

Stable problem ID: 91. Formulated 2026-10-19; clarified, audited and admitted 2026-10-22. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance assessed 2026-10-22. Scope: the original ADE bulk chiral-algebra conjecture with its physical strong-generation claim made explicit. The underlying interacting theories are the standard ADE (2,0) theories; their complete nonperturbative construction is not part of this target.

## Fixed theory and cohomology

For every simple ADE algebra \(\mathfrak g\), namely \(A_n\) with \(n\ge1\), \(D_n\) with \(n\ge4\), and \(E_6,E_7,E_8\), use the interacting theory \(T_{\mathfrak g}\) at the conformal origin. Work on flat \(\mathbb R^6\) in the vacuum local-operator sector. No surface defects, background fluxes or extra free center-of-mass tensor are included.

Fix \(z=x_1+ix_2\) and the supercharge

\[
\mathbb Q_\chi=\widetilde Q_{\mathbf1}-S_{\mathbf3}
\]

with the embedding, twisted translations and conventions of [Beem–Rastelli–van Rees, 1404.1079v2, Section 2, equation 2.5](https://arxiv.org/html/1404.1079v2). Let \(V_{\mathfrak g}=\chi[T_{\mathfrak g}]\) be the resulting exact physical chiral cohomology, with null operators removed and holomorphic derivatives retained. Its product is the meromorphic cohomological OPE.

Use the standard ADE assignment of primitive half-BPS Casimir operators in the same source, Section 4. Their degrees \(d_i\) are the degrees of the Weyl-invariant polynomials of \(\mathfrak g\); their six-dimensional dimensions are \(2d_i\). Denote their chiral images by \(w_i\). A choice of homogeneous generators is allowed; degree-preserving changes and additions of products of lower-degree generators do not change the target. In particular, repeated degrees do not select a preferred basis. The standard half-BPS assignment is input, not a new classification of the full half-BPS ring.

## Specified conjecture

For every such \(\mathfrak g\), both of the following hold.

1. There is an isomorphism of conformal vertex algebras

\[
V_{\mathfrak g}\cong
\mathcal W_{k_{\mathfrak g}}(\mathfrak g,f_{\mathrm{prin}}),
\qquad k_{\mathfrak g}=-h^\vee_{\mathfrak g}-1.
\]

The right side is the **simple principal quantum Drinfeld–Sokolov W algebra**, over \(\mathbb C\), with long roots of squared length two. The isomorphism preserves the vacuum, translation and conformal vector. The physical stress-tensor multiplet maps to the conformal vector, whose charge is

\[
c=r_{\mathfrak g}+4h^\vee_{\mathfrak g}\dim\mathfrak g.
\]

2. The actual physical images \(w_i\) strongly generate \(V_{\mathfrak g}\): the vacuum and finite normally ordered products of their holomorphic derivatives span it. All actual null relations are imposed. This is a conclusion, not an assumption used to identify the algebra.

The first clause includes all OPE coefficients and relations; the second identifies physical generators. Equality of central charges, characters, or a bounded set of correlators is not a complete resolution. The statement does not depend on a chosen normalization of the higher-spin generating fields. For \(A_{N-1}\), the charge is \(4N^3-3N-1\); \(A_1\) gives the Virasoro algebra at \(c=25\).

## Audit conclusions

**Precision A.** The theory family, local sector, supercharge, vertex-algebra version, level, equivalence and physical completeness condition are fixed. This is a protected-sector identification within the standard theory, not an assertion that a conjectural CE model defines the exact theory.

**Open-status verdict: Supported open.** The original source states the bulk identification as Conjecture 1. [Woolley, 2506.08094v2, Section 4 and conclusions](https://arxiv.org/html/2506.08094v2) still treats the correspondence conjecturally while extracting finite-rank protected data and holographic checks. The October 22 review found no general proof or refutation of the complete ADE statement. Low-rank OPE uniqueness and tests conditional on completeness do not establish the universal assertion. The [admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/sixd-q-cohomology-admission-audit-2026-10-22.md) records the scope exclusions.

## Current significance

**Pure theoretical physics: Tier 2, lower.** The additional result would give a controlled identification of the exact protected spectrum and interactions across the ADE family, including the absence of extra chiral generators. Much predicted W-algebra data is already usable, so this does not receive the significance of discovering the correspondence anew or constructing the full six-dimensional QFT. It does not count the larger minimal-supercharge cohomology or black-hole states.

**Mathematics: Tier 2, lower.** A complete result identifies an intrinsic physical cohomology and its products with a specified family of quantum W algebras, including the physical strong generators and null relations. It is more than a character identity but does not classify all six-dimensional protected structures or prove a general quantization theorem.

**Ranges and confidence:** physics Tier 2 lower–Tier 2 upper, medium; mathematics Tier 2 lower–Tier 2 upper, medium. Ratings assess the complete affirmative proposition. A counterexample must identify which clause fails; its importance depends on whether it changes the predicted protected sector or only the chosen physical generator assignment.

The relation to [#88](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/problems/88-schur-graviton-completeness.md) is methodological, not a logical implication. [#92](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/problems/92-sixd-exceptional-cohomology-symmetry.md) concerns a different supercharge and a larger cohomology. A bare representation extension in #92 does not establish either clause here.
