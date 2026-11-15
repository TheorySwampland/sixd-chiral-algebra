# ADE chiral algebra research status

The universal proposition in [Physics Atlas 91](../input/91-sixd-ade-chiral-algebra.md) remains unresolved in this exploration. No physical counterexample has been found. The research recorded on 2026-11-15 gives conditional complete deductions for \(A_1,A_2,A_3,A_4\), a direct holomorphic-topological product comparison, and concrete reductions of the general completeness and exceptional-spectrum problems. The deductions below await independent review; no claim of novelty is made.

## Scope

The target is the exact vacuum local-operator cohomology of the specified \(\mathbb Q_\chi\) in the interacting ADE theory at the conformal origin, with actual nulls removed. Both the conformal vertex-algebra isomorphism to the simple principal algebra at \(k=-h^\vee-1\) and strong generation by the actual primitive half-BPS images must be established. Defect observables, center-of-mass tensors, transversely integrated operators, and auxiliary cochain models do not replace this target.

[ENTRY.md](../ENTRY.md) was read in full. Its research objective is still active: the results here do not establish or refute the assertion for every simple ADE algebra.

## Strongest deduction

| Result | Evidence and qualification |
| --- | --- |
| An exact integer-power Schur index is an ordinary character | For every harmonic Schur state, \(F\equiv2h\pmod2\). Thus opposite statistics cannot cancel at fixed \(h\), even after setting the transverse fugacity to one. This follows from the representation theory in the supplied BRvR source. |
| Both target clauses for \(A_1\) | Conditional on the exact physical localization index: the stress tensor embeds the simple Virasoro vacuum algebra at \(c=25\), and character equality forces surjectivity. |
| Both target clauses for \(A_2\) | Conditional on the exact physical localization index and the supplied standard W3 no-null result: dimensions through weight five force the singular spin-three OPE to be the \(c=98\) W3 OPE. Simplicity and the full character then establish the conformal isomorphism and physical strong generation. |
| Both target clauses for \(A_3\) | Conditional on the exact physical localization character, independence of the assigned half-BPS Casimirs, and known W4 uniqueness/simplicity: the highest-R component of \(:W_3W_3:\) saturates the missing weight-six space; skew symmetry controls the remaining self-OPE coefficient; character saturation gives the full \(c=243\) algebra. |
| Both target clauses for \(A_4\) | Conditional on the exact physical character, Casimir independence, and the referenced W(2,3,4,5) classification/simplicity: mixed correlators and a finite mode criterion establish physical OPE closure at every coupling, the exotic branch contradicts the Casimir ring, and all-weight character saturation gives the \(c=484\) identification. |
| Independence of all Casimir jets | A block-triangular Jacobian proves that \(\{\partial^m f_i\}\) is algebraically independent in the polynomial Cartan jet algebra for every ADE type. This is an algebraic theorem; a corresponding map from actual physical cohomology remains unconstructed. |
| A naive tensor-branch replacement overcounts | Weyl-invariant Cartan jets contain an extra quadratic weight-four direction beyond the Casimir differential algebra, for every simple ADE type. This disproves that proposed shortcut, not the physical conjecture. |
| The leading-R chiral product equals the holomorphic-topological product | The preserved Poincaré charge has the same harmonic space; R-selection and transverse Ward identities identify \(\operatorname{gr}_R V\cong A_{\mathrm{HT}}\) as differential algebras under ordinary SCFT OPE assumptions. Tensor-branch matching remains to be constructed. |

The parity argument and physical index qualifications are proved or documented in [physical completeness](../work/physical-completeness.md). The first two low-rank derivations, including explicit Gram matrices and the W3 OPE, are in [algebraic rigidity](../work/algebraic-rigidity.md). The extensions are in [rank three closure](../work/rank-three-closure.md) and [rank four identification](../work/rank-four-identification.md). The jet independence proof and its physical hypothesis are in [Casimir jet independence](../work/jet-symbol.md).

The \(A_2\) deduction goes beyond a finite correlator check. Low-weight information constructs an actual homomorphism from the universal W3 algebra; the no-null theorem makes it injective; the exact all-weight character makes it surjective. Consequently every higher product and relation follows. Strong generation is obtained at the end of this argument, rather than inserted as an assumption.

The \(A_3\) proof uses the same final step after deriving closure of the actual generating OPEs. At weight six, the descendants of the vacuum, spin-three primary, and spin-four primary span nine of the ten physical dimensions. Their highest-R components cannot contain the independent Casimir monomial \(f_3^2\), which occurs in \(:W_3W_3:\). This supplies the tenth dimension. Skew symmetry fixes the spin-four self-OPE's weight-seven simple pole from lower coefficients, so the unsaturated weight-seven space does not obstruct closure. Only independence of the specified Casimir products is needed; exhaustion of the entire half-BPS ring is not required.

The [A4 low-weight argument](../work/rank-four-obstruction.md) saturates all spaces through weight seven and supplies 28 of the 29 weight-eight dimensions. The [mixed calculation](../work/rank-four-mixed.md) gives the last proposed primary projection a pairing proportional to \(143270607168-23382327859(C_{334})^2\). Away from its sole zero, it supplies the 29th dimension and hence generating OPE closure. At the zero, both successive spin-raising couplings are nonzero, and the [finite mode criterion](../work/mixed-relation-route.md) proves closure directly using Wick, commutator, iterate, and skew identities. This second case does not infer that a zero pairing means a zero state. With closure established, the known exotic branch contradicts independent Casimir products modulo stress-tensor multiples; simplicity and the full character then prove the complete principal identification.

## Spectral input

For A-series, the supplied [BRvR Section 4.1](../input/arxiv-1404.1079v2/source/sections/S41_index.tex) imports the localized index and obtains

\[
\operatorname{ch}V_{A_{N-1}}=\prod_{d=2}^{N}\prod_{m\geq0}(1-q^{d+m})^{-1},
\]

conditional on that calculation being the exact physical index. The same section supplies the relevant no-additional-null statement for the proposed A-series algebra. These are accepted reference inputs to the conditional low-rank deductions, rather than new derivations of the six-dimensional path integral.

For D-series, [Hwang–Kim–Kim, Section 4.3](https://arxiv.org/html/1607.08557) computes the expected one-variable product after removing the Casimir-energy prefactor. The parity lemma permits an exact physical version of this specialized index to control ordinary dimensions; an extra transverse-fugacity calculation is unnecessary for that purpose.

For exceptional type, [Duan–Nahmgoong, Section 4.2](https://arxiv.org/html/2009.03626v2) obtains the expected product using special elliptic-genus identities extrapolated beyond the computed string charges. The authors describe the exceptional result as a partial check. It therefore does not supply an unconditional all-degree physical character theorem. This spectral issue is additional to the OPE and strong-generation issue.

The [special-mass index derivation](../work/exceptional-index-identity.md) replaces the need to compute every high-charge genus with a narrower question. Enhanced worldsheet supersymmetry at \(m=\pm\epsilon_-\) would make every sector independent of the momentum fugacity; its known zero-momentum coefficient then fixes the full Weyl denominator at all charges. A universal fermion zero mode at \(m=\pm\epsilon_+\) gives the other required identity. The mechanism is explicit for M-strings; its action on regulated exceptional noncompact and singular sectors remains to be justified. A proved alternative criterion reduces the first identity to cancellation of all equivariant poles at the special mass.

The [regulator analysis](../work/exceptional-index-regulator.md) makes the remaining issue more precise. The global translation factor on singular ADE instanton space proves finite-radius K-theoretic vanishing when the physical adjoint insertion carries the corresponding fermionic exterior factor. No smooth resolution is needed. However, a class supported on the small-instanton boundary can agree with the smooth-locus insertion while evading that factor; its possible contribution is written explicitly. Generic rotation fugacities also leave a neutral ADHM continuum direction. The known D-series continuum correction vanishes at the required mass, while the analogous exceptional boundary insertion remains unidentified.

## General proof route

Three conditional criteria isolate meaningful next tasks.

1. **Physical symbol map and character bound.** The R-filtration and its identification with the holomorphic-topological local product are now established below. Construct a map from this algebra to Cartan jets, sending the physical Casimir symbols to the basic invariant polynomials, or construct the weaker finite-jet probes described below. The proved jet independence then supplies a PBW lower bound. A matching ordinary dimension upper bound proves physical strong generation. Singular OPE identification remains a further task.

2. **All Casimir correlators and character bound.** Establish equality of every vacuum meromorphic correlation function of the physical generators with the proposed simple W algebra, and an independent ordinary dimension upper bound. Invertible Gram matrices then force the normally ordered physical expressions to form a basis. The same correlators determine every mode product and relation. This proves both target clauses without assuming a general W-algebra uniqueness theorem.

3. **Physical Miura map and screening kernel.** Construct an injective conformal map from the full physical local cohomology to the appropriate Heisenberg space, show every image lies in the common screening kernel at the exact target parameter, and match the physical Casimirs to the Miura generators. Equality of the kernel with the specified W algebra then sandwiches the physical image between the same two algebras. This proves both clauses without an index.

The first criterion is proved in [the jet note](../work/jet-symbol.md); the second and third are proved in [the construction note](../work/twisted-construction.md). These are sufficient conditions, not established physical constructions.

## Physical obstacle

Tensor-branch restriction is not automatically a map on the chosen cohomology: \(\mathbb Q_\chi\) contains a special conformal supercharge broken by the tensor expectation value. The ultraviolet and free-tensor conformal charges also differ. Positivity identifies harmonic representatives but does not by itself make restriction multiplication-compatible or force exact classes to map to zero.

The [Poincaré tensor map](../work/poincare-tensor-map.md) advances beyond this obstruction. The preserved Poincaré charge has Hodge operator \(H-\mathcal L_1-2R\), equal to the original one. Lorentz spin forbids holomorphic derivative corrections to a primitive scalar's image in the leading free cohomology, fixing that image from its Casimir expectation values. The [product comparison](../work/holomorphic-topological-product.md) now identifies \(\operatorname{gr}_R V\simeq A_{\mathrm{HT}}\) directly: only the unlowered term of a twisted translate contributes at maximal R charge, and exact transverse translations make that ordinary product regular. This applies to arbitrary derivative composites without assuming strong generation or Omega-deformation flatness.

A supersymmetric matching operation preserving exact local relations remains unconstructed. The [holomorphic profile route](../work/holomorphic-background-probe.md) offers a weaker sufficient target: finite-jet supersymmetric linear probes with controlled leading free expectation values. Free tensors realize them exactly, and Lorentz spin fixes their candidate scalar symbols. Extending these probes to the interacting ultraviolet theory requires invariant source or boundary data and controlled clustering; substituting a complex classical profile alone does not establish a quantum Ward identity.

The closest inspected route to all Casimir correlators is [Córdova–Jafferis, Section 6](https://arxiv.org/abs/1605.03997v1). Its argument explicitly assumes a proposed level-one complex-Toda/real-Toda duality from Section 5, formulated there for type A. Establishing only the vacuum chiral part of that duality, with the exact local insertion map, would be sufficient and narrower than proving the full nonchiral duality.

The [vacuum Toda calculation](../work/toda-vacuum-bridge.md) rules out simply choosing one apparent complex-Toda factor. At the round point its naive ordinary-Toda parameter would be \(b^2=2\), giving charge \(r+\tfrac92h^\vee\dim\mathfrak g\), rather than the target \(r+4h^\vee\dim\mathfrak g\). A conformal quotient cannot change this central charge. The exact boundary BRST reduction with its inherited integration cycle is therefore a substantive missing operation, even for the vacuum sector.

Earlier DS arguments allow observables integrated over transverse directions, while the Ω-deformation analysis identifies the supercharge without computing the interacting local algebra. The inspected [2026 revision by Haouzi–Jeong](https://arxiv.org/html/2407.15990v2) gives a mechanism for q-deformed screening operators but does not supply the required physical injection or undeformed finite-ADE identification. Detailed source boundaries are recorded in [the construction note](../work/twisted-construction.md).

## Reproducible calculation

[character.py](../work/character.py) computes exact coefficients of the candidate PBW product, retains repeated degrees, and compares \(A_1\) with the naive reflection-invariant jet algebra. It computes candidate algebraic dimensions, not the physical spectrum. From the repository root, use:

```sh
uv run research/sixd-ade-chiral-algebra/work/character.py <family> <rank> [--cutoff <weight>] [--r-filtration]
```

The first batch ran \(A_1,A_2,D_4,E_8\) through weight eight. The computed \(A_2\) dimensions at weights zero through five are \((1,0,1,2,3,4)\), as used in the OPE proof. At weight four the \(A_1\) candidate has dimension two, while the naive invariant jet algebra has dimension three. The \(D_4\) run preserves the two independent degree-four primitives. The \(E_8\) run gives central charge \(29768\); this is a check of the formula, not evidence for physical completeness.

The added R-filtration option counts the additive degree of candidate generators while derivatives preserve that degree. For \(A_3\), the three weight-six, R-degree-six monomials are the three Casimir products used in the proof. For \(A_4\), the candidate weight-eight subspace has dimension 29, distributed over R-degrees \(2,3,4,5,6,7,8\) as \((1,1,4,5,7,6,5)\). These are candidate counts, not a computation of the physical filtration or a proof of derivative independence.

[rank-four-gram.py](../work/rank-four-gram.py), executed with `uv run research/sixd-ade-chiral-algebra/work/rank-four-gram.py`, reproduces the exact positive projection using Virasoro commutators and Ward identities. The calculation checks its Gram symmetry, known low-level block coefficients, and the nontrivial inversion crossing identity. Its largest matrix has dimension seven. The calculation establishes the stated finite norm; it does not claim an unbounded strong-generation theorem.

[rank-four-mixed.py](../work/rank-four-mixed.py), executed with `uv run research/sixd-ade-chiral-algebra/work/rank-four-mixed.py`, reconstructs the mixed correlator from physical singular channels, solves its large-coordinate constraints, and verifies inversion crossing exactly. It yields the unique exceptional coupling and the nonzero spin-raising couplings there. The unbounded A4 conclusion uses the finite mode criterion, branch classification, simplicity, and full physical character in addition to these computations.

## Continuation

The successful finite mode criterion suggests recursive closure using successive spin-raising couplings for higher A-series theories; its extension and possible zero-coupling loci remain to be analyzed. In parallel, construct the supersymmetric finite-jet probes or the factorization-compatible tensor EFT map for the preserved Poincaré charge, now that the product comparison is proved. For exceptional type, identify the adjoint insertion on the small-instanton boundary and prove compatibility with the translation fermion factor, or establish the sufficient special-mass pole cancellation. The Toda route remains viable through an exact quantum boundary BRST calculation. None of these remaining tasks is replaced by additional central-charge or bounded-character checks.
