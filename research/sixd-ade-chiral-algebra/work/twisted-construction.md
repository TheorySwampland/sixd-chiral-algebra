# Twisted construction and a conditional reconstruction criterion

The most useful physical construction for the specified conjecture is a local-operator version of the six-dimensional reduction to Chern–Simons edge modes. Existing papers motivate this route, but the inspected arguments do not establish the exact finite-rank ADE vacuum local cohomology with the completeness required by the problem. A precise algebraic criterion below isolates what an all-correlator calculation plus a spectral upper bound would prove. The criterion is derived here; its physical hypotheses remain unproved in this exploration.

## Scope and source

The target is the cohomology and the actual Casimir images fixed in [the problem](../input/91-sixd-ade-chiral-algebra.md). The center-of-mass tensor, defect sectors, and operators extended in the transverse four directions are excluded.

Three primary sources distinguish the relevant constructions:

* Junya Yagi, [On the Six-Dimensional Origin of the AGT Correspondence, arXiv:1112.0260v2](https://arxiv.org/abs/1112.0260v2), Section 2 and Section 3, especially equation (5).
* Nikolay Bobev, Pieter Bomans, and Friðrik Freyr Gautason, [Comments on chiral algebras and Ω-deformations, arXiv:2010.02267v2](https://arxiv.org/abs/2010.02267v2), Section 3, especially equations (3.12)–(3.20), Section 3.1, and Section 3.2.
* Clay Córdova and Daniel L. Jafferis, [Toda Theory From Six Dimensions, arXiv:1605.03997v1](https://arxiv.org/abs/1605.03997v1), Section 3–Section 6. The arXiv submission has only v1; its author source `AGT.tex` was read. The journal version is [JHEP 12 (2017) 106](https://doi.org/10.1007/JHEP12(2017)106).

These references were inspected on 2026-11-15. Searches did not identify a newer exact ADE proof; this is a bounded search result, not an exhaustive literature theorem. The supplied [2025 bootstrap paper](../input/arxiv-2506.08094v2/source/6dWalgebra.tex), introduction and Section 4, still treats the correspondence conjecturally and explicitly cites the Córdova–Jafferis construction.

## Operator locality in the older DS argument

Yagi allows operators local on the holomorphic curve but nonlocal on the transverse four-manifold. His affine currents are integrals over that four-manifold, with framing at infinity. A cigar reduction creates a Nahm-pole boundary; a BRST reduction then motivates a principal W subalgebra. The paper explicitly allows a larger chiral algebra and leaves the Ω deformation to further work.

Consequently its inclusion cannot be used directly as an inclusion into the vacuum algebra in the problem. One needs a map from these integrated, framed observables to genuine local operators at the Ω fixed locus, preserving their OPE and boundary sector. The locality issue persists even if the formal DS reduction is correct. This is a concrete missing map, not a question about matching central charges.

## The supercharge bridge

Bobev–Bomans–Gautason identify the Ω-deformed supercharges with the chiral-algebra supercharges and reproduce the harmonic conditions

\[
\Delta=2R+h_1,\qquad r=0,\qquad h_2=h_3.
\]

Their Section 3.1 also resolves a six-dimensional lift subtlety: the direct supercurrent construction involves equal Ω parameters in all three planes. Section 3.2 explicitly separates this kinematics from the unsolved localization calculation needed to determine the interacting algebra.

This establishes which supercharge a localization calculation must preserve. It does not compute the spectrum, exclude additional local states, or determine all interacting OPE coefficients. A construction using a different twist or only the naive two-plane deformation must supply its own comparison map.

## The stronger Toda route

Córdova–Jafferis reduce the six-dimensional theory on a squashed three-sphere to complex Chern–Simons theory; degeneration of that sphere gives a principal Nahm pole and constrained WZW edge modes. Section 6.1 uses a conformal description of the index geometry. Section 6.2 uses the six-sphere and argues that half-BPS insertions descend to Casimir functions of the scalar connection, hence to W currents. At the round-sphere point their Toda parameter is \(b=1\).

Section 6 explicitly assumes the level-one complex-Toda/real-Toda duality proposed in Section 5. That proposal is formulated for type A, with additional low-rank evidence in Section 5.1. Thus its claimed all-correlator relation is a strong conditional input, not an unconditional all-ADE identification. The Chern–Simons integer level \(\kappa_{\mathrm{CS}}=1\) must not be confused with the target DS level \(k_{\mathrm{DS}}=-h^\vee-1\).

For the present task, one should aim to prove only the vacuum chiral part of that proposed duality, together with the exact local-operator transfer. A proof of the whole nonchiral Toda duality is stronger than needed. In types D and E, the transfer should be formulated using invariant polynomials and the principal Slodowy slice rather than assuming trace powers in one representation supply every primitive invariant. This last formulation is a proposed route, not an asserted physical result.

## Correlator and dimension criterion

**Conditional proposition.** Let \(W\) be a simple, nonnegatively integer-graded conformal vertex algebra over \(\mathbb C\), with finite-dimensional graded pieces and a nondegenerate invariant vacuum pairing. Suppose \(W\) is strongly generated by homogeneous fields \(W_i\). Let \(V\) be a physical conformal vertex algebra with finite-dimensional graded pieces and homogeneous fields \(w_i\) of the same weights. Assume:

1. The vacuum, translation operator, and conformal field match; in particular the weight-two generator maps to the actual conformal vector.
2. Every vacuum meromorphic correlation function with arbitrary numbers of insertions of the \(w_i\) equals the corresponding function for the \(W_i\), in a consistent common normalization. Equality includes the analytic continuations and Laurent coefficients that define iterated products and the vacuum pairing.
3. For every weight \(h\), an independently established ordinary dimension bound gives \(\dim V_h\leq\dim W_h\). A signed index without a proof that it controls ordinary dimensions does not satisfy this assumption.

Then there is a conformal vertex-algebra isomorphism \(W\cong V\) mapping \(W_i\) to \(w_i\), and the \(w_i\) strongly generate \(V\).

**Proof.** Fix \(h\). Choose a basis \(B_h\) of \(W_h\) represented by linear combinations of normally ordered products of derivatives of the strong generators. No assertion that the same expressions are already a basis of \(V_h\) is made. Evaluate these fixed expressions using the \(w_i\), obtaining a set \(\widetilde B_h\subset V_h\).

Each entry of the vacuum pairing matrix of \(B_h\) is an iterated Laurent coefficient of a generator correlation function. Assumption 2 therefore identifies that matrix with the pairing matrix of \(\widetilde B_h\). Its determinant is nonzero because the invariant form of \(W\) is nondegenerate and the grading is orthogonal. Hence \(\widetilde B_h\) is linearly independent, so

\[
\dim W_h\leq\dim V_h.
\]

Assumption 3 implies equality and makes \(\widetilde B_h\) a basis of \(V_h\). In particular, the normally ordered expressions in the \(w_i\) span every weight space. This proves physical strong generation before using any abstract uniqueness theorem.

Define a graded vector-space map \(F:W\to V\) by the chosen bases. Every additional normally ordered expression agrees with the image under \(F\) of the same expression in \(W\): its difference pairs to zero with the spanning set \(\widetilde B_h\), by Assumption 2, and the common pairing matrix is invertible. This also proves that every relation of \(W\) is a relation of the physical fields.

Finally, for any two basis expressions and any mode index, pair their product with every basis vector in the appropriate output weight. These matrix elements are again iterated coefficients of the matched generator correlation functions. The invertible pairing determines the product uniquely, giving

\[
F(a_{(n)}b)=F(a)_{(n)}F(b).
\]

The vacuum, translation, and conformal field agree by Assumption 1. Thus \(F\) is a conformal vertex-algebra isomorphism with the specified generators. \(\square\)

The argument does not need the universal principal W algebra to be freely generated at the target level: one may use a basis of the simple quotient. It does need access to a nondegenerate pairing on that quotient. The algebraic workstream can supply the stronger freeness statement separately if available.

## Why the dimension bound matters

All generator correlation functions determine the vacuum pairing on the vertex subalgebra generated by their modes. In an ambient vertex algebra with a nondegenerate bilinear form, that restriction can still have a radical. Correlation matching alone then identifies a quotient of the generated algebra by its invisible radical; it does not automatically give an embedding into the physical algebra. Ordinary dimension saturation in the proposition removes this problem, and also excludes a nontrivial orthogonal complement of additional generators.

A different sufficient hypothesis is that the generated subalgebra is closed under a compatible positive Hermitian adjoint, so its restricted form is nondegenerate. That could establish the subalgebra identification before a spectrum calculation, but it still would not exclude extra states. Six-dimensional Hilbert-space positivity by itself should not be substituted for this precise adjoint-compatibility statement without deriving the relation to the twisted pairing.

For a finite weight cutoff \(H\), the same proof gives a correspondingly bounded result only. Since the smallest generator weight here is two, basis expressions of weight at most \(H\) use at most \(\lfloor H/2\rfloor\) generator factors; their Gram entries require at most \(2\lfloor H/2\rfloor\) insertions. No fixed finite number of checked correlators implies the unbounded hypothesis.

## Next research step

The strongest actionable route is to establish the Córdova–Jafferis local insertion map at the round-sphere point as an exact statement about the vacuum chiral sector, and obtain an independent ordinary graded-dimension bound. This bypasses generic W-algebra uniqueness, covers repeated generator degrees, and makes the physical strong-generation conclusion explicit.

The map must preserve the actual Casimir generators, their quantum normal-ordering corrections, and all vacuum correlation functions. A localization theorem with a graded injection from physical local cohomology into the predicted DS vacuum space would supply the needed upper bound directly. Equality of partition functions alone supplies it only after the index-to-dimension issue has been resolved.

## Screening criterion without an index

There is a second useful conditional reduction, based on an injective physical Miura map. Write \(\mathcal H_{\mathfrak h}\) for the rank-\(r_{\mathfrak g}\) Heisenberg vertex algebra with the appropriate background-charge conformal vector. In type A this is the relative-boson factor after removing the center-of-mass Heisenberg algebra, not a literal quotient by a vertex subalgebra. Suppose:

1. There is an injective conformal vertex-algebra map \(\mu:V_{\mathfrak g}\to\mathcal H_{\mathfrak h}\), defined on every physical vacuum local class.
2. Every element of \(\mu(V_{\mathfrak g})\) lies in the kernel of each simple-root screening map \(S_i\).
3. At precisely the specialization corresponding to \(k=-h^\vee-1\), the common kernel inside this Heisenberg vacuum sector is the Miura image \(\mu_W(W)\) of the specified simple principal W algebra. A generic-parameter screening theorem must not be silently specialized if its exceptional locus has not been controlled.
4. The actual physical Casimir fields map to a strong generating set of \(\mu_W(W)\), allowing the degree-preserving changes and lower-degree additions permitted by the problem.

Then

\[
\mu_W(W)\subseteq\mu(V_{\mathfrak g})
\subseteq\bigcap_i\ker S_i=\mu_W(W).
\]

The first inclusion follows from closure of the image under derivatives and normal products; the second is Assumption 2. Equality and injectivity prove both target clauses. This is an elementary conditional argument, not a construction of \(\mu\). Its advantage is that an index and generic uniqueness are unnecessary. Its main physical content is the unproved injectivity: tensor-branch restriction cannot simply discard states localized at the conformal origin.

The recent primary construction by Nathan Haouzi and Saebyeok Jeong, [Miura operators as R-matrices from M-brane intersections, arXiv:2407.15990v2](https://arxiv.org/html/2407.15990v2), revised 14 August 2026, provides a brane mechanism for bosonic screenings of a q-deformed W algebra. Section 3.3.3, equation (121), obtains screeners from M2–M5 intertwiners after removal of a free boson, and gauge invariance gives commutation with Miura currents. Appendix D studies the exponential free-boson ansatz (281); [footnote 43](https://arxiv.org/html/2407.15990v2#footnote43) explicitly leaves completeness among arbitrary commuting endomorphisms conjectural. Neither the physical injectivity in Assumption 1 nor the undeformed physical \(\mathbb Q_\chi\) identification follows from this q-deformed construction.

The different minimal-twist route of [Raghavendran–Williams, arXiv:2210.07910v1](https://arxiv.org/html/2210.07910v1) computes a CE-model character (Theorem 6.5); its identification with the physical finite-rank index is Conjecture 6.6. Proposition 6.9 obtains a W-character on Schur specialization. The paper studies the local vector space rather than the complete factorization product, and Section 6.4.3 reports discrepancies with another full-index proposal. These statements neither refute the target Schur algebra nor provide the physical Miura injection. Likewise, the large-rank W-algebra action in [Costello, arXiv:1610.04144](https://arxiv.org/abs/1610.04144) cannot be substituted for a finite-rank local-operator isomorphism.
