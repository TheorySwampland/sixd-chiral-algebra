# ADE chiral algebra research status

The universal proposition in [Physics Atlas 91](../input/91-sixd-ade-chiral-algebra.md) remains unresolved in this exploration. No physical counterexample has been found. The research recorded on 2026-11-15 gives conditional complete deductions for \(A_1,A_2,A_3\), a stronger index-to-character argument, and concrete reductions of the general completeness and exceptional-spectrum problems. The deductions below await independent review; no claim of novelty is made.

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
| At least 28 of the 29 weight-eight dimensions in \(A_4\) are supplied by physical Casimir expressions | Under the same index and Casimir input, an exact Virasoro Gram calculation proves a strictly nonzero relative-derivative \(W_3W_3\) projection at \(c=484\). The mixed \(W_3W_4\) direction remains unresolved. The nonprincipal classification branch is excluded once closure is established. |
| Independence of all Casimir jets | A block-triangular Jacobian proves that \(\{\partial^m f_i\}\) is algebraically independent in the polynomial Cartan jet algebra for every ADE type. This is an algebraic theorem; a corresponding map from actual physical cohomology remains unconstructed. |
| A naive tensor-branch replacement overcounts | Weyl-invariant Cartan jets contain an extra quadratic weight-four direction beyond the Casimir differential algebra, for every simple ADE type. This disproves that proposed shortcut, not the physical conjecture. |
| A Poincaré charge removes the tensor-branch symmetry obstruction | \(q_{\mathrm{HT}}=Q_{\mathbf1,3}+Q_{\mathbf2,4}\) has the same radial Hodge kernel as the target charge and is preserved by the tensor vev. A comparison of products and supersymmetric matching of local observables remain necessary. |

The parity argument and physical index qualifications are proved or documented in [physical completeness](../work/physical-completeness.md). The first two low-rank derivations, including explicit Gram matrices and the W3 OPE, are in [algebraic rigidity](../work/algebraic-rigidity.md). The extension is in [rank three closure](../work/rank-three-closure.md). The jet independence proof and its physical hypothesis are in [Casimir jet independence](../work/jet-symbol.md).

The \(A_2\) deduction goes beyond a finite correlator check. Low-weight information constructs an actual homomorphism from the universal W3 algebra; the no-null theorem makes it injective; the exact all-weight character makes it surjective. Consequently every higher product and relation follows. Strong generation is obtained at the end of this argument, rather than inserted as an assumption.

The \(A_3\) proof uses the same final step after deriving closure of the actual generating OPEs. At weight six, the descendants of the vacuum, spin-three primary, and spin-four primary span nine of the ten physical dimensions. Their highest-R components cannot contain the independent Casimir monomial \(f_3^2\), which occurs in \(:W_3W_3:\). This supplies the tenth dimension. Skew symmetry fixes the spin-four self-OPE's weight-seven simple pole from lower coefficients, so the unsaturated weight-seven space does not obstruct closure. Only independence of the specified Casimir products is needed; exhaustion of the entire half-BPS ring is not required.

The [A4 extension](../work/rank-four-obstruction.md) saturates all spaces through weight seven. At weight eight, lower Virasoro families supply 25 dimensions, and the two independent Casimir products \(f_3f_5,f_4^2\) supply two more. The remaining spin-three self-product projection has norm \(A+B(C_{334})^2\), with both rational coefficients strictly positive; the real half-BPS normalization gives \((C_{334})^2\geq0\). This supplies a 28th dimension without principal W-algebra OPE input. The mixed relative-derivative direction is the remaining finite closure problem. Separately, the known exotic W(2,3,4,5) branch has a null relation whose highest-R symbol contradicts Casimir independence after quotienting by stress-tensor multiples; this branch exclusion does not itself prove physical closure.

## Spectral input

For A-series, the supplied [BRvR Section 4.1](../input/arxiv-1404.1079v2/source/sections/S41_index.tex) imports the localized index and obtains

\[
\operatorname{ch}V_{A_{N-1}}=\prod_{d=2}^{N}\prod_{m\geq0}(1-q^{d+m})^{-1},
\]

conditional on that calculation being the exact physical index. The same section supplies the relevant no-additional-null statement for the proposed A-series algebra. These are accepted reference inputs to the conditional low-rank deductions, rather than new derivations of the six-dimensional path integral.

For D-series, [Hwang–Kim–Kim, Section 4.3](https://arxiv.org/html/1607.08557) computes the expected one-variable product after removing the Casimir-energy prefactor. The parity lemma permits an exact physical version of this specialized index to control ordinary dimensions; an extra transverse-fugacity calculation is unnecessary for that purpose.

For exceptional type, [Duan–Nahmgoong, Section 4.2](https://arxiv.org/html/2009.03626v2) obtains the expected product using special elliptic-genus identities extrapolated beyond the computed string charges. The authors describe the exceptional result as a partial check. It therefore does not supply an unconditional all-degree physical character theorem. This spectral issue is additional to the OPE and strong-generation issue.

The [special-mass index derivation](../work/exceptional-index-identity.md) replaces the need to compute every high-charge genus with a narrower question. Enhanced worldsheet supersymmetry at \(m=\pm\epsilon_-\) would make every sector independent of the momentum fugacity; its known zero-momentum coefficient then fixes the full Weyl denominator at all charges. A universal fermion zero mode at \(m=\pm\epsilon_+\) gives the other required identity. The mechanism is explicit for M-strings; its action on regulated exceptional noncompact and singular sectors remains to be justified. A proved alternative criterion reduces the first identity to cancellation of all equivariant poles at the special mass.

## General proof route

Three conditional criteria isolate meaningful next tasks.

1. **Physical symbol map and character bound.** Construct a good filtration of the actual physical cohomology and a differential algebra map from its associated graded algebra to Cartan jets, sending the physical Casimir symbols to the basic invariant polynomials. The proved jet independence then supplies a PBW lower bound. A matching ordinary dimension upper bound proves physical strong generation. Singular OPE identification remains a further task.

2. **All Casimir correlators and character bound.** Establish equality of every vacuum meromorphic correlation function of the physical generators with the proposed simple W algebra, and an independent ordinary dimension upper bound. Invertible Gram matrices then force the normally ordered physical expressions to form a basis. The same correlators determine every mode product and relation. This proves both target clauses without assuming a general W-algebra uniqueness theorem.

3. **Physical Miura map and screening kernel.** Construct an injective conformal map from the full physical local cohomology to the appropriate Heisenberg space, show every image lies in the common screening kernel at the exact target parameter, and match the physical Casimirs to the Miura generators. Equality of the kernel with the specified W algebra then sandwiches the physical image between the same two algebras. This proves both clauses without an index.

The first criterion is proved in [the jet note](../work/jet-symbol.md); the second and third are proved in [the construction note](../work/twisted-construction.md). These are sufficient conditions, not established physical constructions.

## Physical obstacle

Tensor-branch restriction is not automatically a map on the chosen cohomology: \(\mathbb Q_\chi\) contains a special conformal supercharge broken by the tensor expectation value. The ultraviolet and free-tensor conformal charges also differ. Positivity identifies harmonic representatives but does not by itself make restriction multiplication-compatible or force exact classes to map to zero.

The [Poincaré tensor map](../work/poincare-tensor-map.md) advances beyond this obstruction. The preserved Poincaré charge has Hodge operator \(H-\mathcal L_1-2R\), equal to the original one. Lorentz spin forbids holomorphic derivative corrections to a primitive scalar's image in the leading free cohomology, fixing that image from its Casimir expectation values. Products defined by transverse separation offer a concrete way to make EFT matching multiplicative. The remaining steps are the six-dimensional product comparison \(\operatorname{gr}_R V\simeq A_{\mathrm{HT}}\) and a supersymmetric matching operation on completed local-observable complexes preserving exact relations. Neither follows from equality of Hodge kernels alone.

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

## Continuation

Prioritize the product comparison and factorization-compatible tensor EFT map for the preserved Poincaré charge; the supercharge and algebraic jet steps are now explicit. A direct finite-rank continuation is to control the mixed \(W_3W_4\) relative-derivative composite at weight eight in \(A_4\), the one remaining direction after the finite Gram calculation. For exceptional type, prove the regulator-compatible special-mass Ward identity or establish the sufficient pole-cancellation condition. The Toda route remains viable through an exact quantum boundary BRST calculation, with the naive independent-factor shortcut excluded. None of these remaining tasks is replaced by additional central-charge or bounded-character checks.
