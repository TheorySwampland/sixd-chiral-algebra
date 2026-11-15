# Tensor branch route

Status: exploratory, 2026-11-15. The full [entry](../ENTRY.md) was reread before this route. The goal here is transverse \(SU(2)\) neutrality of the exact six-dimensional Schur sector, especially for exceptional ADE theories. Neither a complete \(W\)-algebra identification nor its character coefficients are required.

## Finding

There is a useful weaker target than the \(W\)-algebra conjecture: construct an equivariant injection from the exact Schur state space into a space of free-boson states on which the transverse \(SU(2)\) acts trivially. The image need not be characterized by screenings. A convergent filtered-complex comparison could establish the same conclusion. The inspected tensor-branch, AGT, and localization constructions do not supply that comparison for every exact Schur class.

The core gap is **faithfulness of a comparison on the full protected local-operator space**. Constructing known half-BPS generators in free fields, matching their correlators, or embedding a candidate \(W\)-algebra into the physical algebra does not exclude additional transverse-spin Schur classes.

## Injection criterion

Let \(V_{\mathfrak g}\) denote the physical Schur cohomology, with physical parity, and let \(K=SU(2)_\perp\) be the transverse rotation group that acts on it. Let \(\mathcal F\) be any vector space with trivial \(K\)-action. If there is an injective \(K\)-equivariant linear map

\[
\Phi:V_{\mathfrak g}\hookrightarrow\mathcal F,
\tag{1}
\]

then \(K\) acts trivially on \(V_{\mathfrak g}\): for \(X\in\mathfrak{su}(2)_\perp\), equivariance gives \(\Phi(Xv)=X\Phi(v)=0\), and injectivity gives \(Xv=0\). Connectedness of \(K\) gives the group statement. This elementary implication is exact.

For a generic tensor-branch point, the candidate target consists of rank-\(\mathfrak g\) abelian chiral-boson states. Such a target is transverse-neutral. One may allow scalar momenta, inverse scalar functions, or a suitable completion without changing this implication, as long as the target action remains trivial and the map is defined on the original physical state space.

Two sufficient ways to prove injectivity would be:

* A map on **all** Schur classes preserving a nondegenerate physical two-point pairing. If \(\Phi(v)=0\), pairing preservation makes \(v\) orthogonal to every physical class, hence zero. The exact pairing, conjugation, and map must be specified; matching a distinguished half-BPS subset is insufficient.
* A nonzero unital vertex-algebra map from \(V_{\mathfrak g}\), together with a proof that this physical vertex algebra is simple. Its kernel is an ideal and cannot contain the vacuum, hence vanishes. This is only a conditional shortcut: the existence of the map and the relevant simplicity statement have not been established in this route.

The required map need not preserve the naive free conformal vector. An interacting theory and its free tensor-branch limit have different conformal anomalies, so a conformal-vector identification requires extra structure, such as an improvement term. Dropping the requirement of conformal-vector preservation does not remove the need for an exact equivariant map.

## Screening distinction

A screening-kernel construction starts with a free-boson algebra and selects a subspace or subalgebra by imposing screening conditions. Every state of that candidate is automatically transverse-neutral if the ambient bosons are neutral. This is enough for the proposed target \(\mathcal F\) in (1), but it does not construct \(\Phi\).

There are three different statements:

\[
\text{candidate }W_{\mathfrak g}\hookrightarrow\mathcal F,
\qquad
W_{\mathfrak g}\hookrightarrow V_{\mathfrak g},
\qquad
V_{\mathfrak g}\hookrightarrow\mathcal F.
\]

The first two arrows do not imply the third. In particular, a physical algebra containing the expected \(W\)-subalgebra could also contain spinful \(K\)-modules. Determining all screening kernels would still not exclude those extra states without a comparison in the third direction.

## Source assessment

The following primary sources were inspected for actual constructions and their domains, rather than for general evidence for the conjecture.

* [Beem–Rastelli–van Rees, *W symmetry in six dimensions*, arXiv:1404.1079](https://arxiv.org/abs/1404.1079), §4 and §4.1, uses half-BPS generators to motivate the candidate algebra. Its refined type-A index proves neutrality there by spin-statistics. Its D/E expressions are predictions. The input to the present route is its universal parity relation, not its proposed D/E character.
* [Yagi, *On the six-dimensional origin of the AGT correspondence*, arXiv:1112.0260v4](https://arxiv.org/pdf/1112.0260v4), introduction and §3, obtains a \(W_{\mathfrak g}\) inclusion under its topological-holomorphic construction, with currents integrated over transverse \(\mathbb R^4\). It expressly allows a larger algebra. This does not supply the injective arrow (1).
* [Córdova–Jafferis, *Toda Theory From Six Dimensions*, arXiv:1605.03997v1](https://arxiv.org/pdf/1605.03997v1), §6, relates its reduction to Toda using the stated complex/real Toda duality, and identifies half-BPS insertions through scalar Casimirs. It does not prove that every exact Schur class has a nonzero free-field image.
* [Bobev–Bomans–Gautason, *Comments on chiral algebras and Ω-deformations*, arXiv:2010.02267v2](https://arxiv.org/pdf/2010.02267v2), §§3.1–3.2, identifies the equal-parameter Ω-deformed supercharge with the Schur construction on the same SCFT. It separates that kinematic identification from the interacting localization computation, which it leaves unperformed. Equality of supercharges alone therefore does not establish a tensor-branch or Toda comparison on all classes.

These statements concern the inspected constructions. They do not prove that no stronger comparison theorem exists elsewhere.

## Neutral-page lemma

There is a precise spectral-sequence alternative to (1). Suppose a filtered complex \(C\) computes \(V_{\mathfrak g}\), the filtration is \(K\)-stable, and the resulting spectral sequence is strongly convergent. Assume the filtration on the resulting physical space is separated and exhaustive and is finite in each finite-energy sector. If one page \(E_r\) is a trivial \(K\)-module, every later page and the associated graded of \(V_{\mathfrak g}\) are trivial \(K\)-modules. The finite-energy sectors are finite-dimensional representations of the compact group \(K\), hence semisimple. A nontrivial irreducible summand cannot be hidden in a finite filtration with only trivial graded pieces. Consequently \(V_{\mathfrak g}\) is transverse-neutral.

Thus a theorem giving **a neutral free-tensor page converging to exact UV Schur cohomology** would suffice. No equality of characters, absence of differentials, or screening description of the surviving image is needed in this direction.

The convergence and filtration assumptions are part of the statement. Merely identifying a low-energy free theory is not the construction of such a page. In particular, a formal product of infinitely many UV energy sectors cannot silently replace the algebraic state space of the main problem.

## Purity lemma for the reverse direction

The universal Schur spin-statistics relation gives an additional tool. Write \(L_\ell\) for the irreducible \(K\)-module of highest weight \(\ell\), so its spin is \(\ell/2\). Physical Schur cohomology decomposes as

\[
V_{\mathfrak g}=\bigoplus_{\ell\geq0}M_\ell\otimes L_\ell,
\qquad
(-1)^F\big|_{M_\ell\otimes L_\ell}=(-1)^\ell.
\tag{2}
\]

Consider a spectral sequence whose first page consists of copies of this physical Schur space, possibly tensored with even, \(K\)-trivial deformation parameters. Suppose each differential is \(K\)-equivariant and odd for the **physical** parity in (2). Every such differential is zero: an equivariant map preserves the isotypic label \(\ell\), but the entire \(\ell\)-isotypic component has one physical parity, while the differential must reverse it. Inductively every page equals the first page as a \(K\)-supermodule.

If such a spectral sequence converged to a neutral tensor-branch cohomology, it would force the initial exact UV Schur cohomology to be neutral. This would prove the needed result without knowing any multiplicity \(\dim M_\ell\).

The hypotheses exclude hidden parity shifts from ghosts or auxiliary homological degrees. A differential odd only for an unrelated bookkeeping grading is not covered. They also exclude failure of convergence or loss of states at infinite filtration degree. Positivity of a proposed grading helps prove convergence once a filtered complex exists; it does not construct the complex or identify its endpoint.

## Why tensor-branch restriction is not yet that comparison

There are several distinct operations that must not be conflated.

1. **Taking vacuum expectation values.** A function on tensor-branch moduli records scalar expectation values. Lorentz-spinning operators, and many neutral descendants, have zero one-point functions in a Lorentz-invariant vacuum. This map therefore cannot be injective on the Schur sector. Even a perfect description of the half-BPS ring as functions on moduli does not remedy that defect. One needs a map to fluctuation operators and their jets.
2. **Taking the low-energy effective theory.** The abelian tensors describe low energies away from the singular origin. Additional massive or tensionless-string degrees of freedom need not appear in a truncation to those fields. A local operator being invisible in that truncation does not show it was zero in the exact UV cohomology. The proposed comparison must retain all terms relevant to protected classes and prove faithfulness.
3. **Changing the supersymmetric vacuum.** A tensor vev preserves Poincaré supersymmetry but breaks conformal supersymmetry. The BRvR chiral supercharges in §2 contain both Poincaré and conformal terms. Thus the same \(Q+S\) complex cannot be assumed to persist unchanged along the branch. A construction using unbroken Poincaré supercharges or Ω-deformation would require its own exact comparison back to the physical Schur cohomology.
4. **Changing the grading or completing.** The free tensor algebra has weight-one chiral currents, whereas an interacting theory may not. A naive comparison preserving the original conformal grading cannot simply identify the two full state spaces. Regradings, improvements, inverse vevs, and formal completions can be useful, but their effect on injectivity and finite-energy states must be controlled.

These are limitations of the proposed inference, not evidence for a spinful exceptional Schur class.

## Class-S limitation

Compactifying on a curve changes the observable problem. Four-dimensional Schur operators can receive contributions from wrapped defects, and local six-dimensional operators can be integrated, projected to zero modes, or combined with descendants. An identity for a four-dimensional class-S algebra or its index does not, by itself, define a faithful functor on the original six-dimensional Schur space. To use compactification here one would need an explicit equivariant map on local classes and an argument that a nonzero transverse-spin class cannot lie in its kernel.

Likewise, an Ω-background description must distinguish states at the fixed locus from transverse zero modes that have been integrated out. It is not sufficient to obtain a neutral algebra after an operation capable of discarding the charged sector one is trying to rule out.

## Next step

The smallest promising theorem is an exact tensor-branch expansion map on all Schur classes with either a preserved nondegenerate pairing or a controlled neutral associated-graded target. A physical construction of an equivariant convergent deformation spectral sequence would also be enough, and the purity lemma would remove its differentials automatically in the reverse direction described above.

At present this route supplies those conditional reductions and identifies the missing map. It does not prove transverse neutrality for exceptional ADE theories, and it does not produce a counterexample.
