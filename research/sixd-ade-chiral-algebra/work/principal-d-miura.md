# Principal D orbifold generation at the physical level

The principal-side generation premise in [the D identification criterion](de-identification.md) can be proved at \(k=-h^\vee-1\) directly. It does not require specializing a generic weak-generation statement. The Miura map supplies an exact Cartan-gradient formula for the derivative-free part of the pole-two product; this generates every original even Casimir and \(:pp:\). The previously established Pfaffian raising lemma then generates the whole orbifold.

## Mathematical input

Let

\[
W=\mathcal W^k(\mathfrak{so}_{2n},f_{\mathrm{prin}}),
\qquad n\geq4,\qquad \psi=k+h^\vee=-1,
\]

where \(W\) is the universal principal DS algebra. Its PBW generators have weights \(2,4,\ldots,2n-2,n\), and its charge is \(c_n=n(4n-3)^2\).

The diagram involution \(\sigma\) fixes the even Casimirs and negates the Pfaffian. It acts on the BRST construction and on the Miura realization. On the Cartan coordinates it can be chosen as \(x_n\mapsto-x_n\). Set \(B=W^\sigma\).

Use the injective quantum Miura homomorphism

\[
\mu:W\longrightarrow\mathcal H_n.
\]

At a noncritical level, rescale the Cartan currents so that \(J_i(z)J_j(w)\sim\delta_{ij}(z-w)^{-2}\). The induced map modulo \(C_2\) is the Chevalley restriction embedding

\[
R_W=W/C_2(W)\cong\mathbb C[\mathfrak h]^{W(D_n)}
\hookrightarrow R_{\mathcal H_n}\cong\mathbb C[x_1,\ldots,x_n].
\]

This is an exact-level statement. [Arakawa, Theorem 5.17 and Remark 5.18](https://arxiv.org/html/1605.00138#S5.SS9) proves injectivity at every level; its proof identifies the associated graded map with the jet of the classical restriction map. The PBW statement and \(C_2\) description are given by Theorem 5.8, with the general-simple-Lie-algebra extension explained in the same discussion.

In particular, one may choose homogeneous, parity-preserving PBW lifts of

\[
f_{2j}=\sum_{i=1}^n x_i^{2j},\qquad 1\leq j\leq n-1,
\qquad p_{\mathrm{cl}}=\prod_{i=1}^n x_i.
\]

The Pfaffian lift \(p\) is automatically Virasoro primary: any positive Virasoro mode would produce an odd state of weight below \(n\), where the PBW character has none.

## Pole-two lemma in the Heisenberg algebra

Write \(\pi:\mathcal H_n\to\mathbb C[x_1,\ldots,x_n]\) for the derivative-free projection, equivalently the quotient by \(C_2(\mathcal H_n)\). For any differential-polynomial fields \(a,b\),

\[
\pi(a_{(1)}b)
=\sum_{i=1}^n
\frac{\partial\pi(a)}{\partial x_i}
\frac{\partial\pi(b)}{\partial x_i}.
\]

This follows directly from Wick expansion. A term with \(r\geq1\) contractions and \(d\) derivatives on the contracted currents has pole order \(2r+d\) before Taylor expansion of the remaining fields at the first point. To contribute to pole two it requires Taylor order \(2r+d-2\). If that order is positive, the resulting term has a derivative on a remaining field and vanishes under \(\pi\); if there is no remaining first-point field, that positive Taylor coefficient is zero. An uncontracted differentiated current also makes the term vanish under \(\pi\). Therefore the only surviving contributions have \(r=1,d=0\), with both input monomials derivative free. Their sum is the displayed gradient pairing.

Normal-ordering corrections have already been included in the differential-polynomial expansions of \(a,b\); the argument applies to every resulting Heisenberg PBW monomial. For currents normalized with a nonunit constant metric \(\kappa_{ij}\), the right side is instead \(\kappa_{ij}\partial_i\pi(a)\partial_j\pi(b)\); noncritical rescaling removes that inessential factor.

By the homomorphism property and injectivity of the induced \(C_2\) map, this gives the exact identity

\[
\mu_{C_2}\bigl([a_{(1)}b]\bigr)
=\nabla\mu_{C_2}([a])\cdot
\nabla\mu_{C_2}([b])
\qquad(a,b\in W).
\]

There is no classical-limit or generic-level argument in this step.

## Quartic field and first raising chain

The [explicit quartic calculation](principal-d-quartic-norm.md) constructs a primary \(U\) in the principal Miura realization whose Cartan symbol is

\[
\mu_{C_2}([U])=-\frac14f_4+\beta f_2^2.
\]

Here \(\beta\) is regular at the physical point. Its coefficient of the primitive quartic is \(-1/4\), independent of the parameter. Also \(\mu_{C_2}([T])=f_2/2\). Hence the vertex subalgebra \(\mathcal U=\langle T,U\rangle\) contains a lift of \(f_4\), after subtracting a multiple of \(:TT:\) and a possible stress descendant.

Suppose that lifts of \(f_2,\ldots,f_{2j}\) have been obtained. The pole-two lemma yields

\[
\nabla\!\left(-\frac14f_4+\beta f_2^2\right)
\cdot\nabla f_{2j}
=-2j f_{2j+2}+8j\beta f_2f_{2j}.
\]

The second term is already generated, and the first has nonzero coefficient. For \(j<n-1\), this produces the next even PBW generator modulo \(C_2(W)\).

The \(C_2\) remainder can be removed inside \(\mathcal U\). Its conformal weight is \(2j+2\), and its even PBW expression has at least one derivative. Every even Casimir occurring in it has weight below \(2j+2\), so has already been generated. A pair of Pfaffians with at least one derivative has weight at least \(2n+1\); a single Pfaffian is excluded by parity. Thus no missing Pfaffian state occurs in this remainder, even at the final weight \(2n\).

At \(j=n-1\), Newton's identity gives

\[
f_{2n}=P(f_2,f_4,\ldots,f_{2n-2})
+(-1)^{n-1}n\,p_{\mathrm{cl}}^2.
\]

Since every lower even generator is now present, the same reasoning gives \(:pp:\in\mathcal U\). This proves the exact-level initial generation needed by the Pfaffian lemma.

## Regularity and full orbifold generation

The parameter in the free-field formulas is

\[
\alpha_0^2=\frac{(1-\psi)^2}{\psi}=-4.
\]

The quartic is constructed before normalizing its two-point function. Its actual norm is

\[
N_4=
\frac{n(2n-1)(2n+1)^2(4n-7)^2(4n-3)^2(4n-1)^2}
{2(5c_n+22)}>0.
\]

The [quartic note and exact script](principal-d-quartic-norm.md) give the explicit polynomial Miura field, the primary correction, and this specialization of the exact two-point coefficient. The primary correction divides only by the nonzero Virasoro factor \(5c_n+22\). Consequently rescaling \(U\) to norm \(c_n/4\) is legitimate.

The nonzero quartic-charge lemma in [the D criterion](de-identification.md#nonzero-quartic-charge) applies to this universal principal algebra as well. Its proof needs the nonzero quartic norm, the PBW odd sector through relative level three, and nondegenerate positive-weight Virasoro Gram matrices at \(c_n>25\). It does not require simplicity of the whole principal algebra or a preexisting nondegenerate Pfaffian two-point form.

All hypotheses of the Pfaffian-bilinear raising lemma are now met. For even \(m\geq0\),

\[
U_{(1)}:p\partial^mp:
\equiv wK_m:p\partial^{m+2}p:\pmod{\mathcal U},
\]

where \(w\neq0\) and

\[
K_m=
\frac{(2m+3)^2(m+2n+2)(5c_n+22)}
{n(m+1)(m+2)(2n-1)(2n+1)^2(4n-1)^2}\neq0.
\]

Induction generates every even Pfaffian bilinear, and PBW reconstruction gives

\[
\boxed{\mathcal W^{-h^\vee-1}(D_n)^\sigma=\langle T,U\rangle,\qquad n\geq4.}
\]

This supplies principal-side weak generation and quartic regularity independently of the generic-to-special specialization statement. Combined with the known orbifold character, it also supplies the low recursive PBW bases required by the universal even-spin seed argument. [The completed comparison](d-series-identification.md) matches those finite seeds and their corrected parameter convention; no physical/principal identification is inferred merely from the displayed degree list.

## Relation to the final Kanade–Linshaw version

The final version of [Kanade–Linshaw, arXiv:1805.11031v6, Section 9](https://arxiv.org/abs/1805.11031v6) gives a separate specialization route: away from poles of the central charge and parameter, the universal realization specializes, and the authors explicitly exclude the mismatch with the intended algebra for principal W-algebras and their orbifolds. That statement can shorten the final identification. The direct argument above additionally identifies the actual regular quartic and explains why the principal generation does not jump at the physical point.
