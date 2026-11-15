# Type-D refined index

Research date: 2026-11-15. This note derives the retained-transverse-fugacity version of the type-D Schur-index calculation from the general squashed-sphere localization formula. Its scope is conditional on the physical instanton identity stated in Hwang–Kim–Kim and on the five-dimensional localization description of the six-dimensional index. The remaining conditional input is stated explicitly below; the round-sphere result alone is not used to infer transverse neutrality.

## Result

Let \(G=SO(2N)\), with \(N\geq4\) for a simple type-D algebra. Retain two independent Schur fugacities \(q=e^{-\beta}\) and \(s=e^{-\beta a}\). Using the general-Omega instanton specialization in [Hwang–Kim–Kim, 1607.08557v2](https://arxiv.org/abs/1607.08557v2), equation (4.10), the vacuum-normalized squashed-sphere calculation gives

\[
I_{D_N}(q,s)
=\operatorname{PE}\!\left[
\frac{q^N+\sum_{j=1}^{N-1}q^{2j}}{1-q}
\right].
\]

The calculation retains \(s\) throughout; its disappearance is established before setting \(a=0\). All \(a\)-dependence of the unnormalized supersymmetric partition function is in the vacuum exponential

\[
\exp\!\left[
\beta\left(\frac{2(\rho,\rho)}{1-a^2}+\frac{N}{24}\right)
\right],
\]

where \(\rho\) is the \(D_N\) Weyl vector with long-root length squared two. The vacuum-normalized index is therefore coefficientwise independent of \(s\), under the physical premises below.

## Source boundary

The relevant primary sources are:

* Hee-Cheol Kim, Joonho Kim, Seok Kim, [*Instantons on the 5-sphere and M5-branes*, 1211.0144v1](https://arxiv.org/abs/1211.0144v1). Section 2 gives the general squashed-sphere measure and vector/hypermultiplet determinants. Section 3 defines the six-dimensional charges. Its Appendix A.3 instanton argument must not be used: the later source explicitly identifies it as incorrect.
* Yoonseok Hwang, Joonho Kim, Seok Kim, [*M5-branes, orientifolds, and S-duality*, 1607.08557v2](https://arxiv.org/abs/1607.08557v2). Section 4.2, equation (4.10), states the general-Omega simplification of the corrected \(SO(2N)\) instanton index. Section 4.3, equations (4.14) onward, combines three Nekrasov factors on the sphere and obtains the type-D Casimir product after taking the round-sphere limit.

Two scope qualifications matter.

First, the later paper's stated sphere calculation takes \(m=1/2\) and \(a,b,c\to0\). Thus its final \(W_{D_N}\) character does not, by itself, prove that the fully refined Schur index is independent of the transverse fugacity. The retained-\(a\) Gaussian calculation below fills that algebraic step.

Second, the general-Omega instanton formula in equation (4.10) is a physical result supported by a supersymmetry argument and an identification of neutral instantons with Kaluza–Klein modes. The preceding neutral-sector formula is explicitly checked only for \(N\leq6\), through instanton order three. The inspected source does not supply an independent all-order ADHM proof. It argues that charged W-boson-bound sectors vanish at \(m=\epsilon_+\), due to their broken-supersymmetry factor, leaving neutral Kaluza–Klein states of \(N\) free tensors. Treating that identification as valid gives the all-order formula used here; treating only the displayed finite checks as established does not.

The earlier 1211.0144 Appendix A.3 does not repair this issue. Footnote 1 of 1607.08557 says its instanton derivation was wrong. The old argument also explicitly sends \(a=-b\to0\) after \(c\to0\), and its colored-partition reasoning uses the larger \(O(2N)\) sign Weyl group. This note uses neither that contour argument nor its claimed all-order proof.

## Retained fugacity

Use the conventions in section 3 of 1211.0144:

\[
I=\operatorname{Tr}(-1)^F
e^{-\beta(H-(R_1+R_2)/2)}
e^{\beta m(R_1-R_2)}
e^{-\beta(aJ_1+bJ_2+cJ_3)},
\qquad a+b+c=0.
\]

The Schur specialization suitable for retaining the transverse fugacity is

\[
m=\frac12,
\qquad c=0,
\qquad b=-a.
\]

The trace then weights states by

\[
q^{H-R_1}s^{J_1-J_2}.
\]

It commutes with the original holomorphic supercharge and the additional supercharge of charges \((H;J_1,J_2,J_3;R_1,R_2)=(1/2;1/2,1/2,-1/2;1/2,-1/2)\). On their common harmonic sector, \(H-R_1\) is the chiral-plane \(L_0\), and \((J_1-J_2)/2\) is the transverse \(SU(2)\) Cartan, up to the harmless plane-orientation convention. Consequently \(a\) is precisely the refinement whose independence is needed in [the extension criterion](../output/report.md).

Set

\[
\omega_1=1+a,
\quad\omega_2=1-a,
\quad\omega_3=1,
\quad\omega_1+\omega_2=2.
\]

Initially one may take real \(|a|<1\), so the Gaussian integral converges. Its identity then extends to the domain of fugacity convergence by analytic continuation.

## Instanton specialization

The sphere has three Nekrasov factors. In the sine-function convention of 1211.0144, the factor at the first fixed point uses

\[
\epsilon_1=b-a,
\quad\epsilon_2=c-a,
\quad m_{\mathrm{eff}}=m+\frac32(1+a),
\]

with all arguments divided by \(1+a\). The other two factors follow cyclically. At the retained Schur specialization, the first factor satisfies

\[
m_{\mathrm{eff}}\equiv\epsilon_-\pmod{2(1+a)},
\]

and the second satisfies the analogous identity with \(\epsilon_-\) or its negative, depending on the order chosen for its two Omega parameters. A nonzero-instanton sector has a universal center-of-mass zero proportional to \(\sin\pi(m_{\mathrm{eff}}\pm\epsilon_-)/(1+a)\). For generic \(a\) and Coulomb parameters the other denominator factors are nonsingular at this specialization. Therefore their nonzero-instanton contributions vanish and

\[
Z_{\mathrm{inst}}^{(1)}=Z_{\mathrm{inst}}^{(2)}=1.
\]

At the third fixed point,

\[
(\epsilon_1,\epsilon_2)=(a,-a),
\quad\epsilon_+=0,
\quad m_{\mathrm{eff}}=2\equiv0\pmod2.
\]

It is exactly the \(m=\epsilon_+\) specialization of the physical flat-space instanton function. Applying 1607.08557 equation (4.10), with \(q_{\mathrm{inst}}=e^{-4\pi^2/\beta}\), gives

\[
Z_{\mathrm{inst}}^{(3)}
=\operatorname{PE}\left[\frac{Nq_{\mathrm{inst}}}{1-q_{\mathrm{inst}}}\right],
\]

independently of \(a\) and the Coulomb variable. Including the same background-curvature normalization as in 1607.08557 and using the Dedekind-eta modular identity gives

\[
\left(\frac{2\pi}{\beta}\right)^{N/2}
e^{\beta N/24}
\prod_{n\geq1}(1-e^{-\beta n})^{-N}.
\]

This is the only nonperturbative spectrum input in the retained-fugacity calculation. Its physical status is the source qualification above. The vanishing argument also presumes the physical instanton factor after the subtraction of the extra continuum sector described by Hwang–Kim–Kim; it is not an assertion about an uncorrected D0 quantum-mechanical index.

## Perturbative cancellation

The perturbative step is independent of the instanton conjecture. The vector determinant and adjoint-hyper determinant in 1211.0144 §2 are products over \(p,q,r\geq0\). For a given weight \(x\), set \(u=x+p\omega_1+q\omega_2+r\). At the retained specialization their ratio simplifies as

\[
\prod_{p,q,r\geq0}\frac{u(u+3)}{(u+1)(u+2)}
=\prod_{p,q\geq0}
\frac{x+p\omega_1+q\omega_2}{x+p\omega_1+q\omega_2+2}.
\]

Since \(\omega_1+\omega_2=2\), shifting both \(p\) and \(q\) in the denominator cancels all interior terms. The surviving edge products are one-dimensional sine products. Combining opposite roots and analytically continuing to the real Coulomb contour gives

\[
Z_{\mathrm{1-loop}}(x)
=(\omega_1\omega_2)^{-N/2}
\prod_{\alpha>0}
4\sinh\frac{(\alpha,x)}{2\omega_1}
\sinh\frac{(\alpha,x)}{2\omega_2}.
\]

Here the Coulomb variable has been rescaled by \(x=2\pi\lambda\). The Cartan prefactor \((\omega_1\omega_2)^{-N/2}\) is the zero-mode normalization in 1211.0144, equation labeled `prefactor`; retaining it is essential.

Thus the perturbative integral is

\[
Z_{\mathrm{pert}}
=\frac{(\omega_1\omega_2)^{-N/2}}{|W|(2\pi)^N}
\int_{\mathfrak h_{\mathbb R}}d^Nx\,
e^{-\frac{(x,x)}{2\beta\omega_1\omega_2}}
\prod_{\alpha>0}
4\sinh\frac{(\alpha,x)}{2\omega_1}
\sinh\frac{(\alpha,x)}{2\omega_2}.
\]

Apply the Weyl-denominator identity separately to the two root products. The Gaussian term for \(w,v\in W\) is proportional to

\[
\exp\left[
\frac\beta2\left(\frac{\omega_2}{\omega_1}+\frac{\omega_1}{\omega_2}\right)(\rho,\rho)
+\beta(w\rho,v\rho)
\right].
\]

The Weyl sum reduces to a single denominator, yielding

\[
Z_{\mathrm{pert}}
=\left(\frac\beta{2\pi}\right)^{N/2}
\exp\left[
\frac\beta2\left(\frac{\omega_2}{\omega_1}+\frac{\omega_1}{\omega_2}\right)(\rho,\rho)
\right]
\prod_{\alpha>0}2\sinh\frac{\beta(\alpha,\rho)}2.
\]

In particular, the cross term \(\beta(w\rho,v\rho)\), which carries the nontrivial spectral information, is independent of \(a\). Since

\[
\prod_{\alpha>0}2\sinh\frac{\beta(\alpha,\rho)}2
=e^{\beta(\rho,\rho)}\prod_{\alpha>0}(1-q^{(\alpha,\rho)}),
\]

the total \(a\)-dependent exponent is

\[
\frac\beta2\left(
\frac{\omega_2}{\omega_1}+\frac{\omega_1}{\omega_2}+2
\right)(\rho,\rho)
=\frac{2\beta(\rho,\rho)}{1-a^2}.
\]

This completes the retained-transverse-fugacity calculation of the perturbative integral.

## Normalized character

Multiplying the preceding perturbative result by the modular-transformed instanton factor cancels the powers of \(\beta/2\pi\). After removing the vacuum exponential, one obtains

\[
I_G(q,s)
=\prod_{n\geq1}(1-q^n)^{-N}
\prod_{\alpha>0}(1-q^{(\alpha,\rho)}).
\]

The root-height/exponent identity

\[
\sum_{\alpha>0}q^{(\alpha,\rho)}
=\sum_{i=1}^N\sum_{j=1}^{d_i-1}q^j
\]

converts this expression to \(\operatorname{PE}[\sum_iq^{d_i}/(1-q)]\). For \(D_N\), the degrees are \(2,4,\ldots,2N-2,N\), including the repeated degree when \(N\) is even. This proves the claimed refined formula from the stated localization and instanton premises.

Because the identity holds with variable \(a\), it implies independence of \(s\) throughout a nonempty analytic domain. At every finite chiral energy the character is a finite Laurent polynomial in \(s\); uniqueness of the convergent \(q\)-expansion therefore makes the neutrality statement coefficientwise. Combined with six-dimensional spin statistics, there is no hidden cancellation of charged transverse representations in that statement.

## Remaining input

There is no remaining algebraic obstacle in passing from the corrected general-Omega instanton formula to the fully refined type-D Schur formula. The premises still needed for its use as an exact statement about \(H_{D_N}\) are:

* The corrected physical instanton specialization (4.10) of 1607.08557 holds to all instanton orders and all \(N\), rather than only at the displayed tested orders.
* The three-factor squashed-sphere localization formula, with its curvature normalization, computes the exact six-dimensional type-D vacuum index.

These are standard physical inputs in the cited calculation. They are not proved from the mathematical definition of the exact interacting cohomology in the question. A theorem established only from finite instanton checks, or from the round-sphere specialization, would not suffice. Under the published physical inputs, the retained-fugacity calculation supplies the exact neutrality needed for the type-D exceptional-module extension.

## Local source record

* 1211.0144v1 author source was obtained from `https://arxiv.org/src/1211.0144v1` and decompressed to `/tmp/sixd-1211/s5-instanton.tex`. Relevant labels are `gaussian2`, `prefactor`, `pert-integral`; the non-Abelian vector/adjoint-hyper product appears immediately before `pert-expand-vector-2`.
* 1607.08557v2 author source and numbered PDF text are at `/tmp/sixd-type-d-1607/paper.tex` and `/tmp/sixd-type-d-1607/paper.txt`. Relevant source sections are `subsec:s-dual` and `subsec:superconformal-w`.
