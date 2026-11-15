# Exceptional index regulator and the small instanton boundary

The special-mass pairing can be made exact for a broad class of algebraic equivariant indices on singular ADE instanton spaces. A global translation factor produces the required fermionic zero, and localized coherent pushforward cannot cancel it with a mass pole. The physical application reduces to identifying the adjoint insertion at the small-instanton boundary. Ordinary translation symmetry and agreement with the smooth instanton moduli space do not fix that insertion; an explicit boundary-class ambiguity is given below.

This continuation of [the special-mass analysis](exceptional-index-identity.md), dated 2026-11-15, does not claim a completed exceptional physical index proof. It replaces the general concern about noncompactness with a concrete algebraic condition and a concrete possible correction. The result awaits independent review.

The subsequent [central-charge pairing argument](exceptional-goldstino-pairing.md) shows that the unrestricted boundary class below is not automatically physically admissible: an honest BPS supercharacter must carry a bounded Clifford pairing at the special mass. The residual comparison concerns a localization/relative-trace prescription, not arbitrary extra unpaired physical states.

## Generic equivariance does not remove every continuum

[Hwang–Kim–Kim, arXiv:1607.08557v2](https://arxiv.org/html/1607.08557), Section 2.2, identifies an ADHM vector-multiplet scalar \(\varphi\) neutral under every chemical potential. It remains a flat direction even with generic rotation and mass fugacities. Section 3 distinguishes its escaping-instanton contribution from the physical instanton partition function through

\[
Z_{\rm ADHM}=Z_{\rm inst}Z_{\rm extra}.
\]

Consequently generic \(\Omega\)-parameters cannot by themselves justify a trace-cyclicity argument on the full ultraviolet quantum mechanics. This is an explicit counterexample to that regulator shortcut. It does not show that the desired special-mass identity fails.

The known D-series correction is nevertheless harmless on the special locus. In their notation \(t=e^{-\epsilon_+}\), \(u=e^{-\epsilon_-}\), and \(v=e^{-m}\), the proposed \(SO(2N)\) extra factor is

\[
Z_{\rm extra}^{SO(2N)}=
\operatorname{PE}\left[
\frac{t^2(v+v^{-1}-u-u^{-1})(t+t^{-1})}
{2(1-tu)(1-tu^{-1})(1+tv)(1+tv^{-1})}
\frac{q}{1-q}\right].
\]

At \(m=\pm\epsilon_-\), so \(v=u^{\pm1}\), its numerator vanishes and the generic remaining denominators are nonzero. Thus this expression specializes to one. This shows explicitly how a known continuum correction can disappear at the enhanced-supersymmetry point despite surviving at generic mass. The source supports this extra-factor identification by its brane interpretation and finite instanton checks; it should not be recast as a newly proved all-order exceptional result.

## The actual Ward boundary term

Let \(D\) be the odd self-adjoint operator representing the additional real supercharge on the Hilbert space selected by the original index, normalized so \(H=D^2\). Let \(U\) be the remaining even fugacity insertion, commuting with \(D\). If \(Ue^{-\beta H}\) and the products needed for cyclicity are trace class on a supersymmetry-preserving domain, then

\[
\frac{d}{d\beta}\operatorname{Str}(Ue^{-\beta H})
=-\operatorname{Str}(UD^2e^{-\beta H})=0.
\]

For a noncompact configuration space, insert a smooth even cutoff \(\chi_R\), equal to one in a region of radius \(R\) and zero outside a larger compact region. Compactly supported heat-kernel manipulations give

\[
\frac{d}{d\beta}\operatorname{Str}(\chi_R Ue^{-\beta D^2})
=\frac12\operatorname{Str}([D,\chi_R]UD e^{-\beta D^2}).
\]

To see the sign and factor, write \(K=Ue^{-\beta D^2}\). Supertrace cyclicity on the cutoff expressions gives \(\operatorname{Str}(D\chi_RDK)=-\operatorname{Str}(\chi_RD^2K)\), whereas \(D\chi_RD=\chi_RD^2+[D,\chi_R]D\). Solving these two equalities yields the formula.

The commutator is supported where the cutoff varies. Therefore the precise analytic obstruction is the limit

\[
\mathcal B(\beta,U)=\frac12\lim_{R\to\infty}
\operatorname{Str}([D,\chi_R]UD e^{-\beta D^2}),
\]

plus any contribution from internal singular boundaries in a chosen resolution or excision. The enhanced supercharge removes the \(\beta\)-dependence only if this limit vanishes. A compact fixed-point set alone does not establish such a heat-kernel bound: a group action can have bounded orbit size along an infinite end. The neutral \(\varphi\) direction above is a direct physical obstruction to inferring confinement from the rotation fugacities.

This distinction is consistent with [Lee–Yi, *Witten Index for Noncompact Dynamics*, arXiv:1602.03530v2](https://arxiv.org/html/1602.03530), Section 1 and Section 3.4: a twisted partition function with chemical potentials need not be the \(L^2\) index, and multiparticle asymptotic sectors can contribute even with extended supersymmetry. The present target is the specified equivariant partition function, so one must determine its own boundary prescription rather than replace it by an \(L^2\) count.

## Translation factor on singular ADE instanton space

Let \(X=\mathcal U_G^k\) be the Uhlenbeck space of framed \(G\)-instantons on \(\mathbb A^2\), with \(k>0\). [Braverman–Finkelberg–Nakajima, *Instanton moduli spaces and W-algebras*, arXiv:1406.2381](https://arxiv.org/html/1406.2381), Section 4.8 immediately before equation (4.8.9), gives the algebraic product

\[
X\cong\mathbb A^2\times Y,\qquad Y={}^c\mathcal U_G^k.
\]

The center is defined using the factorization maps and the sum of positions. This product holds on the singular compactification, not only on the smooth instanton locus. For the full geometric torus \(T=T_G\times(\mathbb C^\times)^2\), the fixed set is the single ideal point \(k\cdot0\); see Section 6.1 and Section 8.7. Thus its localized equivariant coherent pushforward is defined algebraically without a smooth resolution. This algebraic fact does not identify the index of a larger ADHM Coulomb branch with that pushforward.

Let \(t_1,t_2\) be the two translation tangent weights, and set \(y=e^{\beta m_N}\), with \(t_i=e^{\beta\epsilon_i}\). The corrected mass convention is \(m_N=m+\epsilon_+\), so \(m=\pm\epsilon_-\) corresponds to \(y=t_1,t_2\).

## A vanishing lemma without smoothness

**Lemma.** Suppose the equivariant adjoint-index class on \(X\) has the form

\[
\mathcal C_y=\lambda_{-y}\Omega^1_{\mathbb A^2}\boxtimes\mathcal D_y,
\qquad
\mathcal D_y\in G_0^T(Y)[y,y^{-1}],
\]

with finite Laurent-polynomial dependence on \(y\). Here \(G_0^T\) is the Grothendieck group of equivariant coherent sheaves. Then, at generic geometric torus weights,

\[
\chi_T^{\rm loc}(X,\mathcal C_y)=
\frac{(1-yt_1^{-1})(1-yt_2^{-1})}
{(1-t_1^{-1})(1-t_2^{-1})}
\chi_T^{\rm loc}(Y,\mathcal D_y),
\]

and hence this index vanishes at \(y=t_1\) and \(y=t_2\).

**Proof.** Equivariant concentration at the proper fixed set defines \(\chi_T^{\rm loc}\) by inverting the closed-embedding pushforward from that set and then pushing to a point. Extend it coefficientwise in the independent mass variable \(y\). It is \(R(T)[y,y^{-1}]\)-linear, so it introduces denominators in geometric torus characters but none in \(y\). Künneth factorization and the coordinate-ring character of \(\mathbb A^2\) give the displayed rational function. Its numerator vanishes at either specialization while the remaining factor is regular there. The centered space \(Y\) may be singular throughout this argument. Overall invertible monomials from index normalization do not affect the zero.

This is a finite-radius K-theory argument. It does not obtain a five-dimensional statement by merely taking a four-dimensional cohomological formula and renaming parameters. On a smooth instanton moduli space the adjoint insertion is represented by the exterior algebra of its cotangent bundle, with the conventional mass shift; the lemma shows exactly which part of that structure must survive on the singular boundary.

## Explicit small instanton ambiguity

The geometry of \(X\), its fixed point, and the smooth-locus formula do not by themselves force the lemma's hypothesis. Let \(\mathcal B_y\in G_0^T(Y)[y,y^{-1}]\) be supported on the singular boundary of the centered space. The class

\[
\mathcal C'_y=\mathcal C_y+
\mathcal O_{\mathbb A^2}\boxtimes\mathcal B_y
\]

has the same restriction as \(\mathcal C_y\) to the smooth instanton locus and is compatible with ordinary translations. Its localized index changes by

\[
\Delta Z_k(y)=
\frac{\chi_T^{\rm loc}(Y,\mathcal B_y)}
{(1-t_1^{-1})(1-t_2^{-1})}.
\]

There is no necessary fermionic factor \((1-y/t_i)\) in this correction. For example, a skyscraper class at the centered ideal point gives a nonzero numerator. Thus agreement with the smooth adjoint bundle, finite polynomial mass dependence, and translation equivariance are insufficient to prove the special zero. The additional requirement is compatibility with the *supersymmetric* translation multiplet, or a specific extension of the adjoint class that has this property.

Any construction of the insertion that is multiplicative under a smooth product and carries the full de Rham/exterior class of the \(\mathbb A^2\) factor satisfies the lemma. The unknown physical boundary contribution is therefore sharply constrained: to obstruct the vanishing, it must violate that fermionic factorization, as the explicit \(\mathcal B_y\) term does. This is a model for the missing boundary term, not evidence that such a term actually occurs in the exceptional theory.

## Research consequence

The small-instanton singularity does not prevent an all-ADE vanishing theorem in localized K-theory. The remaining task is to construct the physical adjoint insertion on the complete exceptional instanton space, or prove directly that its boundary sector carries the free translation supermultiplet without an inverse mass pole. Either would give \(Z_{k>0}=0\) at \(m=\pm\epsilon_-\), and the previous perturbative-matching argument would give the exact Weyl-denominator specialization at every string charge.

The known D-series extra factor demonstrates special-mass cancellation of an actual continuum term. For exceptional type, the explicit \(\mathcal B_y\) ambiguity identifies what a proof must exclude. Computing the entire refined exceptional elliptic genus remains unnecessary, but replacing the physical insertion with an arbitrary natural algebraic class would assume the missing identification.
