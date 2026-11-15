# ADE chiral algebra research status

The universal proposition in [Physics Atlas 91](../input/91-sixd-ade-chiral-algebra.md) remains unresolved in this exploration. No physical counterexample has been found. The first research batch, dated 2026-11-15, gives conditional complete deductions for \(A_1\) and \(A_2\), a stronger index-to-character argument, and three precise routes to the missing general completeness theorem. The deductions below await independent review; no claim of novelty is made.

## Scope

The target is the exact vacuum local-operator cohomology of the specified \(\mathbb Q_\chi\) in the interacting ADE theory at the conformal origin, with actual nulls removed. Both the conformal vertex-algebra isomorphism to the simple principal algebra at \(k=-h^\vee-1\) and strong generation by the actual primitive half-BPS images must be established. Defect observables, center-of-mass tensors, transversely integrated operators, and auxiliary cochain models do not replace this target.

[ENTRY.md](../ENTRY.md) was read in full. Its research objective is still active: the results here do not establish or refute the assertion for every simple ADE algebra.

## Strongest deduction

| Result | Evidence and qualification |
| --- | --- |
| An exact integer-power Schur index is an ordinary character | For every harmonic Schur state, \(F\equiv2h\pmod2\). Thus opposite statistics cannot cancel at fixed \(h\), even after setting the transverse fugacity to one. This follows from the representation theory in the supplied BRvR source. |
| Both target clauses for \(A_1\) | Conditional on the exact physical localization index: the stress tensor embeds the simple Virasoro vacuum algebra at \(c=25\), and character equality forces surjectivity. |
| Both target clauses for \(A_2\) | Conditional on the exact physical localization index and the supplied standard W3 no-null result: dimensions through weight five force the singular spin-three OPE to be the \(c=98\) W3 OPE. Simplicity and the full character then establish the conformal isomorphism and physical strong generation. |
| Independence of all Casimir jets | A block-triangular Jacobian proves that \(\{\partial^m f_i\}\) is algebraically independent in the polynomial Cartan jet algebra for every ADE type. This is an algebraic theorem; a corresponding map from actual physical cohomology remains unconstructed. |
| A naive tensor-branch replacement overcounts | Weyl-invariant Cartan jets contain an extra quadratic weight-four direction beyond the Casimir differential algebra, for every simple ADE type. This disproves that proposed shortcut, not the physical conjecture. |

The parity argument and physical index qualifications are proved or documented in [physical completeness](../work/physical-completeness.md). The full low-rank derivations, including explicit Gram matrices and the W3 OPE, are in [algebraic rigidity](../work/algebraic-rigidity.md). The jet independence proof and its physical hypothesis are in [Casimir jet independence](../work/jet-symbol.md).

The \(A_2\) deduction goes beyond a finite correlator check. Low-weight information constructs an actual homomorphism from the universal W3 algebra; the no-null theorem makes it injective; the exact all-weight character makes it surjective. Consequently every higher product and relation follows. Strong generation is obtained at the end of this argument, rather than inserted as an assumption.

## Spectral input

For A-series, the supplied [BRvR Section 4.1](../input/arxiv-1404.1079v2/source/sections/S41_index.tex) imports the localized index and obtains

\[
\operatorname{ch}V_{A_{N-1}}=\prod_{d=2}^{N}\prod_{m\geq0}(1-q^{d+m})^{-1},
\]

conditional on that calculation being the exact physical index. The same section supplies the relevant no-additional-null statement for the proposed A-series algebra. These are accepted reference inputs to the conditional low-rank deductions, rather than new derivations of the six-dimensional path integral.

For D-series, [Hwang–Kim–Kim, Section 4.3](https://arxiv.org/html/1607.08557) computes the expected one-variable product after removing the Casimir-energy prefactor. The parity lemma permits an exact physical version of this specialized index to control ordinary dimensions; an extra transverse-fugacity calculation is unnecessary for that purpose.

For exceptional type, [Duan–Nahmgoong, Section 4.2](https://arxiv.org/html/2009.03626v2) obtains the expected product using special elliptic-genus identities extrapolated beyond the computed string charges. The authors describe the exceptional result as a partial check. It therefore does not supply an unconditional all-degree physical character theorem. This spectral issue is additional to the OPE and strong-generation issue.

## General proof route

Three conditional criteria isolate meaningful next tasks.

1. **Physical symbol map and character bound.** Construct a good filtration of the actual physical cohomology and a differential algebra map from its associated graded algebra to Cartan jets, sending the physical Casimir symbols to the basic invariant polynomials. The proved jet independence then supplies a PBW lower bound. A matching ordinary dimension upper bound proves physical strong generation. Singular OPE identification remains a further task.

2. **All Casimir correlators and character bound.** Establish equality of every vacuum meromorphic correlation function of the physical generators with the proposed simple W algebra, and an independent ordinary dimension upper bound. Invertible Gram matrices then force the normally ordered physical expressions to form a basis. The same correlators determine every mode product and relation. This proves both target clauses without assuming a general W-algebra uniqueness theorem.

3. **Physical Miura map and screening kernel.** Construct an injective conformal map from the full physical local cohomology to the appropriate Heisenberg space, show every image lies in the common screening kernel at the exact target parameter, and match the physical Casimirs to the Miura generators. Equality of the kernel with the specified W algebra then sandwiches the physical image between the same two algebras. This proves both clauses without an index.

The first criterion is proved in [the jet note](../work/jet-symbol.md); the second and third are proved in [the construction note](../work/twisted-construction.md). These are sufficient conditions, not established physical constructions.

## Physical obstacle

Tensor-branch restriction is not automatically a map on the chosen cohomology: \(\mathbb Q_\chi\) contains a special conformal supercharge broken by the tensor expectation value. The ultraviolet and free-tensor conformal charges also differ. Positivity identifies harmonic representatives but does not by itself make restriction multiplication-compatible or force exact classes to map to zero.

The closest inspected route to all Casimir correlators is [Córdova–Jafferis, Section 6](https://arxiv.org/abs/1605.03997v1). Its argument explicitly assumes a proposed level-one complex-Toda/real-Toda duality from Section 5, formulated there for type A. Establishing only the vacuum chiral part of that duality, with the exact local insertion map, would be sufficient and narrower than proving the full nonchiral duality.

Earlier DS arguments allow observables integrated over transverse directions, while the Ω-deformation analysis identifies the supercharge without computing the interacting local algebra. The inspected [2026 revision by Haouzi–Jeong](https://arxiv.org/html/2407.15990v2) gives a mechanism for q-deformed screening operators but does not supply the required physical injection or undeformed finite-ADE identification. Detailed source boundaries are recorded in [the construction note](../work/twisted-construction.md).

## Reproducible calculation

[character.py](../work/character.py) computes exact coefficients of the candidate PBW product, retains repeated degrees, and compares \(A_1\) with the naive reflection-invariant jet algebra. It computes candidate algebraic dimensions, not the physical spectrum. From the repository root, use:

```sh
uv run research/sixd-ade-chiral-algebra/work/character.py <family> <rank> [--cutoff <weight>]
```

The first batch ran \(A_1,A_2,D_4,E_8\) through weight eight. The computed \(A_2\) dimensions at weights zero through five are \((1,0,1,2,3,4)\), as used in the OPE proof. At weight four the \(A_1\) candidate has dimension two, while the naive invariant jet algebra has dimension three. The \(D_4\) run preserves the two independent degree-four primitives. The \(E_8\) run gives central charge \(29768\); this is a check of the formula, not evidence for physical completeness.

## Continuation

Prioritize the exact vacuum chiral part of the Toda reduction and its local insertion map. In parallel, seek a cohomology-preserving filtration or deformation that realizes the symbol map; the algebraic independence step is already complete. For exceptional type, an all-degree proof of the special elliptic-genus identity is a separate useful target. Higher-rank finite OPE calculations should be undertaken only when they can constrain a specific missing coupling or expose a counterexample; repeated central-charge checks cannot resolve the remaining issue.
