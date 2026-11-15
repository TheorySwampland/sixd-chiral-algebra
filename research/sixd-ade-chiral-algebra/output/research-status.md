# ADE chiral algebra research status

The universal proposition in [Physics Atlas 91](../input/91-sixd-ade-chiral-algebra.md) remains unresolved. No physical counterexample has been found. The current results, dated 2026-11-15, include conditional complete identifications for A1 through A5 and a general physical Casimir-independence argument using protected contour sources. All new deductions await independent review; no claim of novelty is made.

## Target and scope

The target remains the exact vacuum local-operator cohomology of the specified supercharge in every interacting simple ADE theory, at the conformal origin. Both the conformal isomorphism to the simple principal W algebra at \(k=-h^\vee-1\) and strong generation by the actual Casimir images must hold. Center-of-mass tensors, defect sectors, transversely extended observables, and auxiliary cochain models do not replace this target.

[ENTRY.md](../ENTRY.md) has been read in full on each resumption. The research objective is active. In particular, the general OPE-identification clause has not been proved by the spectrum and completeness results below.

## Strongest result

| Result | Evidence and retained input |
| --- | --- |
| General ADE Casimir-jet independence | Protected linking modes act as derivations of the actual holomorphic-topological ring. Their response in a regular tensor vacuum is a nondegenerate Chevalley-Jacobian metric. Formal source characters then rule out every finite jet relation. The physical inputs are ordinary supersymmetry descent, the standard regular free-tensor infrared theory with irrelevant interactions, and the Casimir vacuum-function assignment. |
| Physical strong generation for the A and D series | The independence result supplies the PBW lower bound. Accepting the localized physical index as exact gives the matching ordinary-character upper bound. The actual Casimir images therefore form a strong generating set, without a guessed W-algebra OPE. |
| Complete conditional identification for A1 through A5 | Finite OPE and mode arguments establish closure; the referenced low-rank classification and principal simplicity results identify the algebra; the exact all-weight character gives surjectivity. The A5 result also has a separate route through the general independence theorem. |
| A uniform finite target for the general A series | Linshaw universality reduces identification to ten physical seed OPEs and one parameter value. A quotient-and-character argument then forces the full principal algebra, without separately assuming physical truncation or subalgebra simplicity. The physical seeds and parameter are still to be established for general rank. |
| All-ADE special-mass spectral cancellation for a physical supercharacter | Neutral broken supercharges have strictly positive central anticommutators and give bounded Clifford pairings in every positive charge sector. Their honest supercharacters vanish. Equality with the particular localized meromorphic exceptional genus remains an explicit comparison if not imported as part of the localization framework. |

The general independence result is a new physical derivation, not an established theorem quoted from the literature. Its protected linking operation and large-radius response are the critical review points. The algebraic source-character lemma is proved in full independently of those physical inputs.

## General completeness argument

The Poincaré charge \(q=Q_{\mathbf1,3}+Q_{\mathbf2,4}\) is preserved on the tensor branch and has the same radial Hodge kernel as the specified chiral charge. R-selection, transverse Ward identities, and locality identify

\[
\operatorname{gr}_R V\cong A_{\mathrm{HT}}
\]

as supercommutative differential algebras. The [product proof](../work/holomorphic-topological-product.md) covers arbitrary derivative composites; it assumes neither strong generation nor Omega-deformation flatness.

The [source construction](../work/holomorphic-source-construction.md) integrates four supersymmetry descendants over a linking five-sphere with kernel \(z^n dz\). Its even modes \(\delta_{i,n}\) are derivations of \(A_{\mathrm{HT}}\) and obey \([\delta_{i,n},D]=n\delta_{i,n-1}\). A fixed constant tensor vacuum gives a multiplicative evaluation \(\varepsilon_a\) with \(\varepsilon_aD=0\).

Radius independence allows the first-mode response to be evaluated at long distance. Only one massless tensor contraction survives, giving

\[
g_{ij}(a)=\varepsilon_a(\delta_{i,1}f_j)
=\kappa\,\partial f_i(a)\cdot\partial f_j(a),\qquad \kappa\ne0.
\]

The Chevalley Jacobian makes this matrix invertible at a regular point. The [protected-derivation lemma](../work/hamiltonian-jet-independence.md) constructs formal characters \(\varepsilon_a\exp(\sum t_{i,m}\delta_{i,m+1})\) with an invertible Jacobian on all jets through any fixed order. Thus the Casimir jets are independent in actual cohomology. Lifting through the R-filtration proves independence of all ordered physical derivative monomials.

The [physical PBW synthesis](../work/physical-pbw-theorem.md) states every input and consequence. This replaces the earlier need for a full ultraviolet-to-free ring map or nonconstant quantum profile. The older [profile-probe attempt](../work/holomorphic-background-probe.md) remains useful for understanding why classical background substitution alone was insufficient.

Independence gives \(\operatorname{ch}V\geq\prod_{i,m\geq0}(1-q^{d_i+m})^{-1}\) in ordinary dimensions. A matching physical upper bound proves strong generation. It does not determine the singular OPE coefficients.

## Finite rank identification

| Rank | Derivation |
| --- | --- |
| A1 | Stress-tensor Virasoro embedding at charge 25, simplicity, and character saturation. |
| A2 | Physical dimensions through weight five force the spin-three self-OPE at charge 98; simplicity and the full character complete the identification. |
| A3 | The highest-R symbol of the missing weight-six composite proves independence; skew symmetry controls the remaining spin-four self pole; known W4 classification applies. |
| A4 | Mixed correlators supply the last weight-eight direction except at one coupling. A finite mode criterion proves closure on that locus as well. The exotic W5 branch contradicts independent Casimir products. |
| A5 | Exact scalar projections and a two-channel determinant isolate two coupling endpoints. The interior satisfies a weight-eight mode criterion. At the endpoints, a lower W5 subalgebra closes; its exotic branch contradicts the Casimir ring and its principal branch gives an impossible weight-six quotient module. |

The complete proofs and assumptions are in [algebraic rigidity](../work/algebraic-rigidity.md), [rank three closure](../work/rank-three-closure.md), [rank four identification](../work/rank-four-identification.md), and [rank five identification](../work/rank-five-identification.md). The conclusions use the supplied mathematical classification/no-null results at the applicable ranks. They do not extrapolate low-rank uniqueness to general ADE.

The A5 endpoint contradiction is especially short after closure is established. The quotient has dimensions \((1,1,2)\) at weights six through eight and zero cubic charge. Its first two cubic descendants vanish, but the universal commutator

\[
[W_2,W_{-2}]-2[W_1,W_{-1}]=2L_0
\]

would then annihilate a nonzero weight-six top. The [module note](../work/rank-five-minimal-module.md) proves this without a full minimal-module classification or division by the zero cubic charge.

## General A series target

The [universal-seed reduction](../work/universal-a-route.md) uses Linshaw's Theorem 5.2 and Remark 5.1. Ten OPEs involving recursively generated fields, with singular outputs of weight at most eight, suffice for a universal map to the physical subalgebra generated by the stress tensor and the cubic Casimir. The required parameter is

\[
c_N=4N^3-3N-1,\qquad
\lambda_N=\frac1{4(N-2)(N+1)^2}.
\]

At this nonsingular principal specialization, every proper kernel lies in the unique maximal graded ideal. The physical generated subalgebra therefore surjects onto the simple principal W algebra. Its character is bounded above by the physical character, which equals the principal PBW character, forcing equality everywhere. The actual Casimirs then generate by their indecomposable classes.

The outstanding task is to establish the physical seed identities and the parameter. Neither central charge alone nor bounded character agreement fixes the parameter. The general completeness theorem does not silently supply those OPE identities.

## Spectral input and exceptional regulator

The [parity lemma](../work/physical-completeness.md) gives \(F\equiv2h\pmod2\) for every harmonic Schur state. Thus an exact integer-power index is an ordinary character even without a transverse fugacity. The supplied A-series localization formula and the inspected D-series formula provide the upper bounds when accepted as exact indices of the specified physical theory.

The exceptional source originally extrapolates special elliptic-genus identities beyond computed charges. The [special-mass reduction](../work/exceptional-index-identity.md) shows that chargewise cancellation fixes these identities from the known perturbative term, without calculating every refined genus.

The [central-pairing argument](../work/exceptional-goldstino-pairing.md) now proves the relevant cancellation for an honest physical supercharacter. At \(m=\pm\epsilon_-\), a neutral supercharge has anticommutator \(2K>0\) on every positive instanton-charge BPS sector. At \(m=\pm\epsilon_+\), another has anticommutator \(2E>0\) in each nonempty positive string sector. The resulting bounded odd unitary pairs bosonic and fermionic states, including genuine singular-sector states.

This excludes arbitrary unpaired *physical* small-instanton states as a loophole. It does not force every coordinate-relative regularization to compute the same character: a gapped half-line counterexample in the note has a nonzero relative heat trace despite spectral pairing. The remaining strict comparison is between the symmetry-compatible character and the localized meromorphic exceptional genus. The [regulator note](../work/exceptional-index-regulator.md) records the corresponding geometric insertion condition and the known D-series continuum cancellation.

## Other route and retained obstruction

The [Toda analysis](../work/toda-vacuum-bridge.md) rules out simply selecting one apparent complex-Toda factor: at the round point its naive charge is wrong, and a conformal quotient cannot repair it. A contour-dependent quantum boundary BRST calculation remains a possible identification route. The [correlator reconstruction and screening criteria](../work/twisted-construction.md) remain valid sufficient conditions for the full target.

The [jet note](../work/jet-symbol.md) also retains the failure of replacing the physical algebra by all Weyl-invariant Cartan jets: that ring already overcounts at weight four. The new protected-source proof establishes independence without making that replacement.

## Reproducible calculation

The scripts compute algebraic candidates or finite physical correlator projections under their stated inputs; none is a stand-alone verifier of the universal ADE proposition.

* [character.py](../work/character.py) computes candidate PBW coefficients, repeated degrees, and additive R-filtration counts: `uv run research/sixd-ade-chiral-algebra/work/character.py <family> <rank> [--cutoff <weight>] [--r-filtration]`.
* [rank-four-gram.py](../work/rank-four-gram.py) and [rank-four-mixed.py](../work/rank-four-mixed.py) reproduce the charge-484 projections and verify exact inversion crossing.
* [rank-five-spectrum.py](../work/rank-five-spectrum.py) reproduces the charge-845 projections, the two-channel determinant, and both coupling endpoints. It was executed successfully; its mixed inversion residuals vanish exactly.

The latter scripts run with `uv run <script-path>` and declare their SymPy dependency. The proofs combine their finite output with explicit mode identities, classification inputs, and all-weight character arguments.

## Continuation

Prioritize the general A-series finite seed and parameter identification, using the new completeness result without assuming unproved OPE uniqueness. For D and E, seek an identification mechanism respecting repeated primitive degrees and the established physical generators. Resolve the exceptional localization/supercharacter comparison if it is not accepted as framework input. The protected contour response is the key new physical derivation to scrutinize when independent review is assigned; routine rechecking of unchanged arithmetic is unnecessary.
