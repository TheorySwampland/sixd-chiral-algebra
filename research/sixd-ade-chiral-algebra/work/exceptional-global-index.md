# The exceptional global index in the physical factorization framework

The expected ADE Schur index follows from the central-charge pairing already established, provided the standard sphere factorization formula is interpreted with its specified *physical Coulomb-branch indices* as the local blocks. In that framework no additional exceptional high-charge interpolation or arbitrary meromorphic-regulator hypothesis is needed. The third block is fixed by cancellation of charged string sectors and the rank of the neutral tensor spectrum. The remaining integral is a finite Weyl–Gaussian identity, derived below for every ADE type.

This is a framework-conditional physical derivation dated 2026-11-15, pending independent review. It does not claim a new proof of the nonperturbative sphere factorization formula itself. In particular, compactness of the spacetime alone is not promoted to a theorem about all boundaries in instanton field space.

## The framework input

The input is the usual exact relation between the normalized physical index on \(S^5\times S^1\) and the five-dimensional localized expression, with its three local factors equal to the UV-completed \((2,0)\) indices on \(\mathbb R^4\times T^2\) in the Coulomb/tensor-branch chamber. Its vacuum/background normalization is the one in that relation, including the supersymmetric Casimir contribution.

This meaning is explicit in [Kim–Lee, *Indices for 6 dimensional superconformal field theories*, arXiv:1608.02969](https://arxiv.org/html/1608.02969), Section 1 equation (1.1) and Section 3.1 following equation (3.14): the local factor is the genuine six-dimensional observable, not an arbitrary prescription for a UV-incomplete five-dimensional instanton integral. [Duan–Nahmgoong, arXiv:2009.03626v2](https://arxiv.org/html/2009.03626v2), Section 4.2 equations (4.17)–(4.25), uses this same physical factorization.

Adopting only an equality with some unspecified five-dimensional path integral would be weaker. The present derivation uses the factorization with *physical* local indices. Conversely, importing that standard statement does not amount to requiring a construction of the entire nonperturbative six-dimensional theory, which is outside the task.

## The global Schur restriction

At generic positive squashing parameters, impose

\[
\Delta_L=\omega_1+\omega_2-\omega_3.
\]

The local factors then have special masses

\[
m_{[1]}=\pm\epsilon_{-,[1]},\qquad
m_{[2]}=\pm\epsilon_{-,[2]},\qquad
m_{[3]}=\pm\epsilon_{+,[3]},
\]

with signs fixed by the patch conventions and irrelevant to the cancellation. In the equivalent convention \(m=\tfrac12-a_3\), Kim–Lee Section 3.2 equations (3.15)–(3.20) names the extra global supercharges \(Q^{+-}_{++-}\) and \(S^{-+}_{--+}\) and gives this same local specialization. Thus the special masses come from one globally supersymmetric index restriction, not three unrelated choices.

The restriction can be imposed on the physical characters before expressing them as meromorphic functions. The [central-pairing theorem](exceptional-goldstino-pairing.md) applies to those physical blocks, including pointlike physical BPS states. This avoids assigning a value to a formal zero times a divergent arbitrary regulator. It does not prove that every independently chosen patch prescription has the same value.

## Fixing the three blocks

At \(m=\pm\epsilon_-\), every sector with positive instanton/KK charge \(k\) has a neutral odd Clifford pair with anticommutator \(2K>0\). Its physical supercharacter vanishes. Only the zero-instanton perturbative factor remains, and the known root contribution is

\[
Z_{\mathbb R^4\times T^2}\big|_{m=\pm\epsilon_-}
=\prod_{\alpha>0}(1-e^{-\alpha(\mathbf v)}),
\]

before Weyl symmetrization. This statement holds for every simple ADE algebra. The universal center-of-mass factors in Kim–Lee equations (3.24)–(3.27) already give the same cancellation in the first two patches.

At \(m=\pm\epsilon_+\), every nonempty positive string/electric-charge sector has instead a neutral odd pair with anticommutator \(2E>0\), where \(E=\mathbf n\cdot\mathbf v\). It cancels even when the sector also carries KK momentum. Thus the third block is entirely the neutral momentum sector.

At a regular point of the tensor branch, that neutral single-particle spectrum is the KK tower of \(r_{\mathfrak g}\) Abelian tensor multiplets. This is the standard massless tensor-branch spectrum underlying the known \(Z_0\) in Duan–Nahmgoong equation (3.7). An additional neutral half-BPS particle of mass \(k/R\) would lift to an additional six-dimensional massless degree of freedom, rather than evade the charged-sector cancellation. Multiparticle states give the plethystic exponential. Consequently, writing \(p=e^{2\pi i\tau}\) for the *local* momentum fugacity,

\[
Z_0\big|_{m=\pm\epsilon_+}
=\operatorname{PE}\left[r_{\mathfrak g}\frac{p}{1-p}\right]
=p^{r_{\mathfrak g}/24}\eta(\tau)^{-r_{\mathfrak g}}.
\]

This fixes the exceptional third-patch eta factor using the same neutral tensor input as the A/D case. The older review presents that E-series eta factor as supported evidence; the positive-electric-central-charge pairing supplies the missing exclusion of charged contributions. No all-degree refined exceptional genus is needed.

## The Weyl Gaussian integral

Let \(r=\operatorname{rank}\mathfrak g\), normalize long roots to length squared two, and write \(\rho=\tfrac12\sum_{\alpha>0}\alpha\). Define

\[
\Delta_a(x)=\prod_{\alpha>0}2\sinh\frac{a(\alpha,x)}2
=\sum_{w\in W}\epsilon(w)e^{a(w\rho,x)}.
\]

For \(a,b,c>0\), the finite integral obeys

\[
\frac1{|W|}\left(\frac c\pi\right)^{r/2}
\int_{\mathfrak h_{\mathbb R}}e^{-c(x,x)}\Delta_a(x)\Delta_b(x)\,dx
=e^{(a+b)^2(\rho,\rho)/(4c)}
\prod_{\alpha>0}\left(1-e^{-\frac{ab}{2c}(\alpha,\rho)}\right).
\]

**Proof.** Expand both denominators by their Weyl sums and integrate each exponential against the Gaussian. This gives

\[
e^{(a^2+b^2)(\rho,\rho)/(4c)}
\frac1{|W|}\sum_{w,v\in W}\epsilon(wv)
e^{\frac{ab}{2c}(w\rho,v\rho)}.
\]

Weyl invariance reduces the double sum to \(\sum_u\epsilon(u)e^{t(u\rho,\rho)}\), with \(t=ab/(2c)\). Applying the denominator identity once more produces \(e^{t(\rho,\rho)}\prod_{\alpha>0}(1-e^{-t(\alpha,\rho)})\), which proves the formula. Every sum is finite and the Gaussian converges absolutely.

In the dimensionless chemical-potential convention of Duan–Nahmgoong equation (4.28), put \(\omega=(\omega_1+\omega_2+\omega_3)/3\). After identifying their simple-root coordinates with the Cartan metric,

\[
a=\frac{2\pi\omega}{\omega_1},\qquad
b=\frac{2\pi\omega}{\omega_2},\qquad
c=\frac{2\pi^2\omega^2}{\omega_1\omega_2\omega_3},
\qquad t=\omega_3.
\]

The exponential is precisely the Weyl-anomaly/Casimir term, using \((\rho,\rho)=h^\vee\dim\mathfrak g/12\). The eta modular transformation cancels the Gaussian measure prefactor. With the physical normalization specified in the factorization input, the resulting vacuum-normalized index is

\[
I_{\mathfrak g}(q)=
\prod_{n\geq1}(1-q^n)^{-r}
\prod_{\alpha>0}(1-q^{(\alpha,\rho)}),
\qquad q=e^{-\omega_3}.
\]

The round-sphere limit can now be taken in this explicit nonsingular expression. Keeping the squashing generic until after the charge cancellations and Gaussian evaluation avoids the original vanishing-\(\Omega\) denominators. This is an ordinary analytic limit of the final formula, not a proposed change of the instanton regulator.

## Casimir product and the upper bound

For simply-laced \(\mathfrak g\), \((\alpha,\rho)\) is the height of a positive root. The principal \(\mathfrak{sl}_2\) decomposition of \(\mathfrak g\) gives

\[
\sum_{\alpha>0}q^{(\alpha,\rho)}
=\sum_{i=1}^r(q+q^2+\cdots+q^{d_i-1}),
\]

where \(d_i\) are the basic invariant degrees. Hence the finite root product cancels the first \(d_i-1\) factors in each corresponding infinite tower:

\[
I_{\mathfrak g}(q)=\prod_{i=1}^r\prod_{m\geq0}(1-q^{d_i+m})^{-1}.
\]

Repeated degrees are retained automatically. The [parity lemma](physical-completeness.md) then makes this exact integer-power physical index the ordinary character. Together with the separately derived [physical PBW lower bound](physical-pbw-theorem.md), it proves strong generation for E-series on the same physical factorization input. It still does not fix all singular OPE coefficients or identify the full exceptional W algebra.

## What has and has not been imported

The physical-block factorization is the single nonperturbative localization input here. On that input, the special values, finite Gaussian computation, and ordinary-dimension conclusion follow; there is no further independent assumption that an arbitrary exceptional meromorphic regulator happens to respect a zero mode.

If the factorization is itself to be derived, a genuine task remains. [Kim–Kim–Kim, arXiv:1211.0144](https://arxiv.org/html/1211.0144), equations (2.10)–(2.12), uses a one-supercharge localization deformation; Section 4 still lists the small-instanton prescription as a possible ambiguity. Compactness of \(\mathbb{CP}^2\) regulates instanton positions but does not eliminate a shrinking-instanton boundary in field space. The inspected sources do not prove a simultaneous two-supercharge regulator or a universal cancellation theorem for all such field-space boundaries.

Thus the correct next use of this result is to state the framework input explicitly and proceed with the exceptional strong-generation consequence, rather than continue treating unknown high-charge elliptic genera as a separate obstacle. A proof of sphere factorization from first principles would strengthen the foundation, but is not silently supplied by compactness and is not needed if that relation is accepted as the standard physical input.
