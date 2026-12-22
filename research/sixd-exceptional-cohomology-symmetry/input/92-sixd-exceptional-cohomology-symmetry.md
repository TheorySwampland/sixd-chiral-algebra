# 92. Exceptional symmetry on exact six-dimensional holomorphic cohomology

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/hep-th-open-problems-significance-2026-09-28.md#problem-92) · [Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/sixd-q-cohomology-admission-audit-2026-10-22.md) · [Initial survey](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/sixd-q-cohomology-research-2026-10-19.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/evaluation-criteria-v2-2026-09-28.md)

Stable problem ID: 92. Formulated 2026-10-19; clarified, audited and admitted 2026-10-22. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

Current significance assessed 2026-10-22. Scope: a **candidate formalization of a representation-level consequence** of the exceptional-symmetry proposal. It is weaker than a quantum current or factorization-algebra action, and is not claimed equivalent to that broader conjecture.

## Exact cohomology and residual action

For every simple ADE algebra \(\mathfrak g\), use its interacting (2,0) SCFT at the conformal origin, on flat \(\mathbb R^6\) with unit-sphere radial quantization. Take vacuum local operators, retain descendants, remove physical null states, and include neither defects nor an extra free tensor.

Fix a minimal holomorphic Poincare supercharge \(Q_{\mathrm{hol}}\) and the residual algebra conventions of [Raghavendran–Williams, 2210.07910v1, Section 3.2](https://arxiv.org/html/2210.07910v1). An equivalent choice has charges \((\tfrac12;-\tfrac12,-\tfrac12,-\tfrac12;\tfrac12,\tfrac12)\) under \((H;J_1,J_2,J_3;R_1,R_2)\), with

\[
\{Q_{\mathrm{hol}},Q_{\mathrm{hol}}^\dagger\}
=H-J_1-J_2-J_3-2(R_1+R_2).
\]

These charge conventions are fixed by [2601.17114v1, equations 24–26](https://arxiv.org/html/2601.17114v1). Set

\[
H_{\mathfrak g}=H_{Q_{\mathrm{hol}}}(\mathcal O_{\mathfrak g}).
\]

Use the algebraic direct sum of finite-energy eigenspaces, with its physical parity. No Hilbert completion or formal product of infinitely many energy sectors is substituted. The canonical residual \(\mathfrak{osp}(6|2)\) action is denoted \(\rho_{\mathrm{res}}\).

## Formal algebra and specified conjecture

Let \(E=E(3|6)\) be the standard formal linearly compact exceptional Lie superalgebra on the formal three-disk. Use its Taylor-jet topology and the fixed embedding

\[
\iota:\mathfrak{osp}(6|2)\hookrightarrow E
\]

of 2210.07910v1, Section 3.2.1: the projective \(\mathfrak{sl}_4\) vector fields, constant \(\mathfrak{sl}_2\), and the specified constant and linear odd forms. This is the algebra of regular formal modes at the origin; punctured-disk modes and their extensions are not included. Let \(F^mE\) consist of elements whose coefficient functions in these formal coordinates vanish to order at least \(m\); these subspaces define a cofinal filtration for the Taylor topology.

For every simple ADE \(\mathfrak g\), there exists a parity-preserving Lie-superalgebra representation

\[
\rho_{\mathfrak g}:E\longrightarrow
\operatorname{End}_{\mathbb C}(H_{\mathfrak g})
\]

such that:

- \(\rho_{\mathfrak g}\circ\iota=\rho_{\mathrm{res}}\) on the same physical state space;
- every element annihilates the vacuum vector;
- for each \(v\in H_{\mathfrak g}\), there exists a Taylor order \(m(v)\) such that \(\rho_{\mathfrak g}(F^{m(v)}E)v=0\).

The last condition is the smooth-module convention: \(H_{\mathfrak g}\) has the discrete topology and its endomorphisms have pointwise convergence. It specifies how infinite formal Taylor series act on finite-energy vectors. The conclusion is existence, not uniqueness. Restriction to the physical residual action prevents replacing the representation by a trivial action.

The result does not require an OPE-compatible current realization, a specified central charge, anomaly cancellation, or a factorization-algebra equivalence. It also does not specify cohomology multiplicities. Such conclusions require additional propositions.

## Audit conclusions

**Precision A.** The exact physical vector space, supercharge, Lie algebra, embedding, topology, vacuum and existence quantifier are fixed. The finite-energy direct sum and smoothness condition fix which completion and continuity property the proposition requires; existence of a smooth extension remains a conclusion to prove. This statement does not identify the physical cohomology with a proposed classical complex.

**Open-status verdict: Status uncertain.** [2410.08176, Section 6.4.2](https://arxiv.org/html/2410.08176) identifies the twisted local symmetry algebra, rather than constructing this action on every interacting theory. [Saberi–Williams, September 2, 2026, pp. 1–2](https://brianrwilliams.github.io/papers-for-website/e36.pdf) explicitly leaves the general action unproved and constructs the abelian realization. Its discussion of regular versus punctured modes explains why a central-extension prescription is not required for this representation-only target.

The sources support the broader exceptional-symmetry proposal. The October 22 audit did not find a theorem settling this particular weakened statement, but source-supported openness of a stronger current construction is not transferred automatically to it. The uncertain verdict is the outcome of the completed open audit, not an omitted audit or a precision downgrade.

## Current significance

**Pure theoretical physics: Tier 2, lower.** An extension on exact interacting cohomology would organize protected operators into representations of an exceptional infinite-dimensional symmetry, beyond the known residual superconformal action. The limited conclusion neither supplies Ward identities for all products nor computes the protected spectrum. The abelian realization and the background-symmetry calculation are already known and receive no new credit.

**Mathematics: Tier 2, lower.** The contribution is an extension theorem for the exact ADE cohomology modules with a specified topology and physical restriction. It does not classify these modules or construct the full quantum factorization algebra. Its reach is therefore smaller than that of the original full-current conjecture.

**Ranges and confidence:** physics Tier 3 upper–Tier 2 upper, low; mathematics Tier 3 upper–Tier 2 upper, low. The range reflects uncertainty about the strength of the representation-only consequence, not ambiguity in the statement. A concrete extension obstruction would be assessed by its scope and would not automatically refute every quantum-current formulation.

[#91](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/problems/91-sixd-ade-chiral-algebra.md) is a separate chiral-plane identification. Neither the representation proposed here nor the W-algebra identification there is asserted to imply the other. The unnumbered unsigned-entropy candidate concerns dimensions and cancellations, which this representation alone does not determine.
