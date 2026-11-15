# Holomorphic background probe

Status: forward exploration, 2026-11-15. Formal holomorphic tensor profiles give a sharper candidate test for physical Casimir-jet relations than a map on the entire operator algebra. The local supersymmetry and operator-symbol arguments are strong; a quantum functional implementing the profiles has not been constructed here.

The subsequent [contour-source construction](holomorphic-source-construction.md) realizes the required formal characters without imposing a nonconstant physical background. The obstacles below remain valid for direct profile substitution, but are bypassed in the [physical PBW theorem](physical-pbw-theorem.md).

## Local profile

Work near a regular Cartan point $a$ on the tensor branch and complexify the selected highest-weight scalar. Consider

$$
\varphi^a(z)=a^a+\sum_{j\geq0}u_j^a\frac{z^j}{j!},
$$

with only finitely many prescribed jets needed in any test. Set all fermions and tensor field strengths to zero and keep the other scalar components constant. This is a formal local field configuration; it is not yet a state or a path integral boundary condition of the exact theory.

The proposed twisting charge $q=Q_{\mathbf1,3}+Q_{\mathbf2,4}$ has plane spin $-1/2$. A tensor-multiplet fermion component has plane spin $\pm1/2$, so its bosonic $q$ variation has plane spin $0$ or $-1$. On the profile, all nonzero spacetime derivatives are holomorphic derivatives of a scalar and have strictly positive plane spin. A local Lorentz-covariant expression for $q\psi$ therefore cannot acquire a nonzero derivative correction on this profile. Its zero-derivative contribution vanishes because every neighboring constant tensor-branch configuration is supersymmetric. Variations of bosonic fields contain fermions and vanish as well.

Thus, subject to a local Lorentz-covariant derivative expansion of the tensor EFT and its supersymmetry transformations, these profiles remain $q$-fixed to every local derivative order. This argument does not control nonlocal terms in a one-particle-irreducible action, boundary terms, or quantum composite-operator contact terms.

Likewise, a Lorentz-scalar primitive half-BPS operator cannot have a derivative correction with a nonzero value on the profile: all surviving derivative monomials have positive plane spin. Its zero-derivative value is fixed by the half-BPS ring assignment on constant vacua. Therefore its local EFT symbol evaluates to

$$
w_i\longmapsto f_i(\varphi(z)),\qquad
\partial_z^m w_i\longmapsto\partial_z^m f_i(\varphi(z)).
$$

This recovers the scalar-matching argument in [poincare-tensor-map.md](poincare-tensor-map.md) directly at the level of backgrounds.

## Free quantum realization

For free tensors, the holomorphic-topological local ring is the polynomial differential algebra in the scalar jets. Evaluation on $\varphi(z)$ is therefore an honest algebra character of that known quantum ring.

There is also a direct Wick explanation. The selected scalar is a complex highest-weight polarization $\Phi_+=(\Phi_1+i\Phi_2)/\sqrt2$, whose ordinary untwisted two-point contraction with itself vanishes. Consequently all self-contractions among $\Phi_+$ and its holomorphic derivatives vanish. A formal Gaussian shift by the holomorphic profile gives

$$
\left\langle\prod_\alpha\partial_z^{m_\alpha}
f_{i_\alpha}(\Phi_+(z_\alpha))\right\rangle_{\varphi}
=\prod_\alpha\partial_z^{m_\alpha}
f_{i_\alpha}(\varphi(z_\alpha)).
$$

This statement concerns the untwisted Poincaré cohomology. It must not be confused with the chiral-algebra twisted scalar, whose OPE has the nonzero Heisenberg contraction displayed in supplied BRvR [Section 3](../input/arxiv-1404.1079v2/source/sections/S3_abelian_tensor.tex).

The free ring character alone does not yield a functional on ultraviolet cohomology: precomposing it with an ultraviolet-to-free operator map would assume the matching operation being sought.

## Minimum quantum requirement

One need not construct a map on the entire ultraviolet algebra. A sufficient replacement is a family of linear probe functionals $\mathcal L_{a,u,\epsilon}$ on ultraviolet local operators satisfying the following conditions for every finite collection under consideration.

1. They annihilate $q$-exact operators: $\mathcal L_{a,u,\epsilon}(qX)=0$.
2. They obey the transverse translation Ward identity on separated products and admit clustering in those directions, with a fixed vacuum/profile sector rather than an average over moduli.
3. Their controlled low-energy or slow-profile asymptotic expansion has leading values given by the free profile evaluation above, uniformly for the finite products being tested.

Condition 2 makes the leading product multiplicative: move the insertions far apart in a topological direction, use clustering, and move them back at the level of cohomology. The profile and its sources must preserve those transverse translations. Even exact multiplicativity at finite $\epsilon$ is stronger than necessary if the leading asymptotic term is controlled.

To test a relation of fixed R charge and holomorphic weight, all its differential monomials have the same total derivative degree. Scale the prescribed jets by $u_j\mapsto\epsilon^j u_j$; this isolates their common leading slow-profile order. An exact relation would vanish under every functional and hence at that leading order. The Chevalley Jacobian at a regular point implies that arbitrary Casimir jets are independent, as proved in [jet-symbol.md](jet-symbol.md), so the leading polynomial cannot vanish for all $u$ unless the putative relation was trivial.

Combined with [holomorphic-topological-product.md](holomorphic-topological-product.md), such functionals would prove independence of the physical chiral PBW monomials. They would not require injectivity of a global tensor-branch restriction map, nor reconstruction of every ultraviolet cohomology class.

## Reality and boundary

The formal profile is generally complex. A real tensor configuration would require the opposite polarization to satisfy $\Phi_-=(\Phi_+)^*$, hence to vary antiholomorphically when $\Phi_+$ varies holomorphically. Negative-spin derivatives of $\Phi_-$ can then appear in $q\psi$, so the positive-spin argument no longer proves supersymmetry. A complex supersymmetric profile may be a valid formal path integral probe, but its contour or boundary-state realization must be specified.

Global regularity also matters. A nonconstant bounded entire holomorphic function on the chiral plane does not exist. Polynomial profiles grow at infinity and can leave a chosen regular tensor-branch chart or encounter the discriminant. A local germ avoids this issue algebraically, but does not supply a global quantum state. Possible realizations include a finite holomorphic domain with supersymmetric boundary data, sources outside the region containing the insertions, or an explicitly constructed formal boundary functional around a constant vacuum. Each realization must preserve $q$ and the transverse Ward identity.

An ordinary cutoff of a polynomial profile introduces antiholomorphic derivatives and spoils the local supersymmetry argument. Merely taking the cutoff far away does not prove that its Ward-identity contribution vanishes at the same order at which a derivative relation is being tested.

## Quantum Ward identity

A point of the classical $q$-fixed locus is not automatically a character of quantum cohomology. A quantum expectation obeys $\langle qX\rangle=0$ only when the measure, integration cycle, and boundary/source terms are invariant. In BV language, the quantum observable differential can also include measure/contraction terms not detected by evaluating the classical transformation of elementary fields at a background. This is a general distinction, not a claim that the present supersymmetry is anomalous.

For example, the ordinary constant tensor-branch vacuum does give protected vacuum values, but those test only zero jets. A nonconstant profile must extend this statement to derivatives. The exact identities for physical local operators cannot be tested by simply substituting a classical configuration unless that substitution is known to annihilate exact composite operators.

The separated-product argument reduces the contact-term problem once a valid functional exists. It does not establish that existence. General accounts of cohomological Ward identities explicitly require the other insertions, boundary conditions, and vacuum to be closed; see Garner's [*From Coulomb Branches to HOMFLY-PT Homology*](https://escholarship.org/uc/item/57w2h8hj), Section 1.3.1, equation (1.3.3). The primary-product framework is developed in [*Secondary Products in Supersymmetric Field Theory*](https://doi.org/10.1007/s00023-020-00888-3). Perturbative topological-holomorphic quantization results such as [Wang–Williams, arXiv:2407.08667v3](https://arxiv.org/html/2407.08667v3) provide an infrastructure for constructing such observables, but do not already construct these tensor-branch profile probes of the exact ultraviolet theory.

## Assessment

The profile construction gives a precise and weaker target than a full RG equivalence: construct supersymmetric finite-jet probe functionals with controlled leading free evaluation. The all-order local spin argument fixes the candidate background and primitive symbols, and free tensors supply the required quantum functional exactly. The outstanding step is the extension to the interacting ultraviolet theory with invariant boundary/source data and sufficient asymptotic control. Until that step is established, formal classical profiles provide a conditional route to PBW independence, not a proof that physical exact relations can be evaluated on arbitrary jets.
