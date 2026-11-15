# Principal negative-level nondegeneracy

## Result

The universal principal algebra \(\mathcal W^{-13}(E_6)\), with shifted level \(t=k+h^\vee=-1\) and central charge \(3750\), has a positive definite invariant Hermitian form, and hence is simple. In particular, its independent primitive generators of weights \(5,6,8,9,12\) admit Virasoro-primary representatives with nonzero two-point norms.

The argument below supplies a strict-positivity step beyond the positive semidefiniteness explicitly proved in Kac–Möseneder Frajria–Papi, [*On unitary vertex operator algebras*, arXiv:2610.29878v1](https://arxiv.org/html/2610.29878v1). It applies to every principal \(\mathcal W^k(\mathfrak g)\) with real \(k+h^\vee<0\). This is a derivation in this note, not an assertion that their Theorem 4.5 itself states simplicity. It remains subject to the project's eventual independent review.

## Source premise

The cited paper provides the following precise ingredients.

* Section 2.2, Theorem 2.1 and Proposition 2.2: a normalized invariant Hermitian form exists when \(L_1V_1=0\); its radical is the maximal proper ideal; the vector space decomposes into the vacuum and derivatives of quasiprimary states. Their word “unitary” allows a positive **semidefinite** form on a nonsimple universal algebra.
* Section 3, Lemma 3.1, equation (14): if \(a\) is quasiprimary of weight \(\Delta\), and \(v\) is a unit-norm lowest-energy vector in an invariant positive-energy module, then, for sufficiently large positive integers \(n\),

\[
 \|a_{-n}v\|^2
 =\sum_{j=0}^{2\Delta-1}
   \binom{n+\Delta-1}{j}
   \bigl((g(a)_{(j)}a)_0v,v\bigr).
 \tag{1}
\]

Here \(Y(a,z)=\sum_n a_nz^{-n-\Delta}\), and \(g\) is their antilinear adjoint operation. The coefficient of \(n^{2\Delta-1}\) is

\[
 \frac{(a,a)_V}{(2\Delta-1)!}.
 \tag{2}
\]

* Section 4, equation (17), Lemmas 4.3–4.4: at real \(t=k+h^\vee<0\), there is an injective Miura map into a rank-\(r\) Heisenberg vertex algebra, with the background-charge conformal vector, and a positive definite shifted Fock module whose Hermitian form restricts invariantly to the universal principal algebra. Equation (26) gives the oscillator adjoints; the final paragraph of Lemma 4.4 gives the positive monomial norms explicitly. The shift changes only the zero-mode eigenvalue. The Heisenberg vacuum grading equals its usual oscillator grading because the zero mode of the background charge acts trivially on the vacuum module.

Only these ingredients, not a generic-level screening-kernel description, are needed below. The injective all-level Miura map can also be sourced from Arakawa's [*Introduction to W-algebras and their representation theory*, arXiv:1605.00138](https://arxiv.org/abs/1605.00138); the 2026 paper states and uses it at the precise levels in question.

## Fock growth lemma

Let \(\mathcal H\) be a finite-rank Heisenberg vertex algebra. Normalize its oscillators \(b^i_m\) so that

\[
 [b^i_m,b^j_n]=m\delta^{ij}\delta_{m,-n},
 \qquad (b^i_m)^\dagger=b^i_{-m}\quad(m\ne0).
\]

Let \(v_\mu\) be a unit-norm Fock ground state, with an arbitrary fixed zero-mode eigenvalue compatible with a positive oscillator form. Let \(A\ne0\) be a homogeneous Heisenberg state of oscillator weight \(\Delta>0\), and use physical modes \(Y(A,z)=\sum_n A_nz^{-n-\Delta}\). There is a constant \(C_A>0\) and an integer \(n_A\) such that

\[
 \|A_{-n}v_\mu\|^2\ge C_A n^{2\Delta-1}
 \qquad(n\ge n_A).
 \tag{3}
\]

### Proof

Expand \(A\) in the free oscillator basis, or equivalently expand \(Y(A,z)\) as finite Wick-normal-ordered differential monomials in the currents \(b^i(z)\). Let \(s\ge1\) be the largest number of current factors appearing with nonzero coefficient. Its weight-\(\Delta\), length-\(s\) part is a linear combination of expressions

\[
 :\prod_{j=1}^{s}\partial^{d_j}b^{i_j}(z):,
 \qquad \sum_{j=1}^{s}d_j=\Delta-s.
 \tag{4}
\]

On the Fock ground state, every annihilation mode in a Wick monomial kills the state. A zero-mode factor lowers the number of creation operators. Since \(s\) was chosen maximal, the length-\(s\) sector of \(A_{-n}v_\mu\) therefore comes **only** from the all-creation contribution of (4). In particular, no shifted zero-mode term or lower-length component can cancel it.

The creation term of \(\partial^d b^i(z)\) with frequency \(n_j>0\) is

\[
 (n_j-1)(n_j-2)\cdots(n_j-d)\,
 b^i_{-n_j}z^{n_j-d-1}.
 \tag{5}
\]

Consequently the coefficient of any fixed color pattern in the length-\(s\) sector is a polynomial \(P(n_1,\ldots,n_s)\) on positive integer compositions \(\sum_jn_j=n\). Its top homogeneous part \(P_{\mathrm{top}}\) has degree \(\Delta-s\). At least one color pattern has \(P_{\mathrm{top}}\ne0\): replacement of the derivative factors in (4) by the corresponding powers \(n_j^{d_j}\), followed by symmetrization among equal colors, identifies the free oscillator basis with the basis of symmetric monomials in the frequency variables. Thus a nonzero length-\(s\) state cannot have all of these top polynomials vanish.

A nonzero homogeneous polynomial cannot vanish identically on the positive simplex

\[
 \Sigma_s=\{(x_1,\ldots,x_s):x_j>0,\ \sum_jx_j=1\}.
\]

Indeed, homogeneity would extend such vanishing to the open positive cone. Choose a small compact patch inside \(\Sigma_s\) on which \(|P_{\mathrm{top}}|\) is bounded below and all \(x_j\) are bounded away from zero. Choose the patch inside one ordering chamber for equal colors, so distinct lattice points label distinct orthogonal oscillator monomials. For sufficiently large \(n\), this patch contains at least \(c_1 n^{s-1}\) positive compositions of \(n\), and on each of them

\[
 |P(n_1,\ldots,n_s)|^2\ge c_2n^{2\Delta-2s},
 \qquad
 \|b^{i_1}_{-n_1}\cdots b^{i_s}_{-n_s}v_\mu\|^2
 \ge c_3n^s.
\]

For \(s=1\), the patch-count statement means the single frequency \(n_1=n\), and the same bound follows directly. Orthogonality and positivity then give

\[
 \|A_{-n}v_\mu\|^2
 \ge c_1c_2c_3\,
       n^{s-1}n^{2\Delta-2s}n^s
 =C_A n^{2\Delta-1}.
\]

This proves (3). Only a lower bound is needed; the existence of a full asymptotic expansion or an integral formula is unnecessary.

## Strict invariant positivity

Let \(V\) be a conformal vertex algebra of CFT type with \(L_1V_1=0\), embedded injectively in the Heisenberg algebra above. Suppose its conformal grading is the oscillator grading and the positive Fock form is invariant for \(V\).

For every nonzero quasiprimary \(a\in V_\Delta\), injectivity makes \(A=\Psi(a)\) nonzero. The Fock growth lemma supplies (3). On the other hand, the invariant-form identity (1) expresses the same squared norm as a polynomial in \(n\) of degree at most \(2\Delta-1\), with coefficient (2). If \((a,a)_V\) were zero, that polynomial would have degree at most \(2\Delta-2\), contradicting (3). Its leading coefficient must therefore be strictly positive:

\[
 (a,a)_V>0\qquad(a\ne0\text{ quasiprimary}).
 \tag{6}
\]

The quasiprimary decomposition is orthogonal between distinct derivative towers, and on a weight-\(\Delta\) quasiprimary vector,

\[
 (L_{-1}^{m}a,L_{-1}^{m}a)_V
 =m!(2\Delta)_m\,(a,a)_V.
 \tag{7}
\]

Equations (6)–(7), together with \((\mathbf1,\mathbf1)=1\), show that the entire form is positive definite. Its radical is zero, so \(V\) is simple. This argument uses the specific polynomial Heisenberg realization; it does not assert that every faithful positive-energy unitary module of an arbitrary vertex algebra forces simplicity.

There is an even shorter argument when semipositivity has already been supplied by their Theorem 4.5. If the radical were nonzero, choose a nonzero homogeneous vector of its smallest weight. Every positive Virasoro mode annihilates it because the radical is an ideal and has no smaller positive-weight component; the vacuum is not in the radical. This vector is primary, and its zero norm makes (1) a polynomial of degree at most \(2\Delta-2\), contradicting (3). Thus the radical vanishes. This version does not require any choice of primary complement before nondegeneracy has been established.

## Application to principal E6

For any real \(t<0\), the Miura image and shifted Fock module in Lemmas 4.3–4.4 of the cited paper satisfy exactly the preceding hypotheses. Universal principal \(\mathcal W^k(\mathfrak g)\) has weight-one space zero and is freely generated by even fields of the principal invariant degrees. Consequently its invariant Hermitian form is positive definite and the universal algebra is simple at these levels.

For \(E_6\),

\[
 h^\vee=12,\qquad \dim E_6=78,\qquad
 (\rho,\rho)=\frac{h^\vee\dim E_6}{12}=78.
\]

At \(k=-13\),

\[
 t=-1,\qquad
 c=\operatorname{rank}E_6+48(\rho,\rho)=6+3744=3750.
\]

The even PBW generator weights are \(2,5,6,8,9,12\). At each primitive degree, project its PBW generator orthogonally away from the subspace of derivatives and normally ordered composites of lower-degree generators. The projection remains nonzero by free generation and has positive norm. The subspace removed contains every lower-weight Virasoro descendant at that degree, so the remaining representative is Virasoro primary. Hence each primitive direction can be normalized to a nonzero standard two-point coefficient. In particular all Gram matrices through weight 12 are nondegenerate, which is more than the finite E6 identification argument requires. Here the composite subspace is the PBW span under derivatives and normal products, not the vertex subalgebra closed under all singular OPE products.

For complex bilinear OPE conventions, choose a compatible real structure and rescale each one-dimensional primitive direction as needed. Positivity here is the invariant **Hermitian** statement; arbitrary complex isotropic linear combinations are not being claimed to have nonzero self-pairing.

## Shortcut that does not prove this result

Gorelik–Kac, [*On simplicity of vacuum modules*, arXiv:math-ph/0606002](https://arxiv.org/abs/math-ph/0606002), Theorem 0.2.1, implies that the affine vacuum algebra \(V^{-13}(E_6)\) is simple. However, Arakawa–Jiang–Moreau, [*Simplicity of vacuum modules and associated varieties*, arXiv:2003.12997](https://arxiv.org/abs/2003.12997), Theorem 1.3, only identifies its DS reduction with the universal W-algebra; that statement does not itself establish that the latter is simple. The nonintegrality condition in the usual plus-reduction irreducibility theorem also fails at this integral level. Neither shortcut is used above.
