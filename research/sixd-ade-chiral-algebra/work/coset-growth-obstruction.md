# Character-growth obstruction for nonprincipal A-series branches

Status: derived here, 2026-11-15; independent review pending. The known nonprincipal hook-coset truncation families cannot provide a freely generated algebra with their full generic strong-generator list at the positive physical central charge. This eliminates these families uniformly, rather than calculating a separate finite character mismatch for each one. It does not prove that the known truncation families exhaust the universal algebra.

## Input

Use the notation of Creutzig–Linshaw, [*Trialities of W-algebras*, arXiv:2005.10234v3](https://arxiv.org/html/2005.10234v3). Its §3.6 gives the hook algebra \(\mathcal W^\psi(n,m)\), its positive conformal weights, and its Heisenberg current. Theorem 6.1 and Lemma 6.1 identify the coset \(\mathcal C^\psi(n,m)\) as a universal-algebra quotient of generic strong type

\[
\mathcal W(2,3,\ldots,S),\qquad S=(m+1)(m+n+1)-1.
\]

Here \(n\geq0\) and \(m\geq1\); the principal family has \(m=0\). The specialization discussion in §5, equations (5.2) and the following paragraphs, allows the universal image at finite regular values of its parameters. That image may be smaller than the actual coset. Only the image is needed below.

## Growth lemma

For a nonnegative graded character \(F(q)\), define, when the limit exists,

\[
\nu(F)=\lim_{t\downarrow0}\frac{6t}{\pi^2}\log F(e^{-t}).
\]

A single bosonic derivative tower beginning at any fixed positive integer or half-integer weight \(d\) contributes one:

\[
\lim_{t\downarrow0}\frac{6t}{\pi^2}
\log\prod_{j\geq0}(1-e^{-t(d+j)})^{-1}=1.
\]

For example, after multiplying the logarithm by \(t\), the Riemann sum converges to

\[
\int_0^\infty-\log(1-e^{-x})\,dx
=\sum_{a\geq1}\frac1{a^2}=\frac{\pi^2}{6}.
\]

The integrable logarithmic singularity at zero does not change the limit. Consequently a PBW character with \(D\) even strong generators has \(\nu=D\), independently of their starting weights. Coefficientwise character domination implies the corresponding inequality of these limits. No modular transformation law, rationality, or identification of \(\nu\) with the conformal central charge is involved.

Suppose a nonzero-level Heisenberg algebra \(\mathcal H\) commutes with a subalgebra \(U\) of a positive-energy algebra \(A\). Multiplication gives an injective map of graded vector spaces

\[
\mathcal H\otimes U\hookrightarrow A.
\]

Indeed, every state of \(U\) is killed by the nonnegative Heisenberg modes. In a putative finite linear relation among its negative-mode descendants, positive Heisenberg modes extract the coefficient of a maximal oscillator monomial. The oscillator pairing is nonsingular at nonzero level. Repetition eliminates every coefficient. Thus if \(U\) has a graded quotient \(V\),

\[
\operatorname{ch}\mathcal H\,\operatorname{ch}V
\leq\operatorname{ch}A.
\tag{1}
\]

## Application to the hook family

For \(n\geq1\), the ambient hook algebra has \(m^2\) weight-one fields, \(n-1\) further neutral fields of weights \(2,\ldots,n\), and \(2m\) fields of weight \((n+1)/2\). For \(n=0\), the ambient algebra is an affine \(\mathfrak{sl}_m\) algebra times a rank-\(m\) beta-gamma system, with the evident \(m=1\) interpretation. In both cases the number of even PBW generators is

\[
D=m^2+2m+n-1.
\]

The ambient PBW character is an upper bound even if an additional quotient is taken. On the coset the ambient and coset weight gradings agree, because the subtracted affine and Heisenberg Sugawara zero modes annihilate a commuting vacuum-sector state.

In the source normalization, the Heisenberg level is

\[
\kappa_J=-\frac{m(m+n-n\psi)}{m+n}.
\]

It equals \(-m\) for \(n=0\). For \(n>0\), its only zero is \(\psi=(m+n)/n\). Substituting this value into the coset central-charge formula gives \(c=-1\). It is therefore nonzero at the physical charge \(c_S=4S^3-3S-1>0\).

Let \(F=\mathcal W(c_S,\lambda_*)\), and suppose the point belongs to the displayed hook family with generic type \(\mathcal W(2,\ldots,S)\). Its specialized image \(U\) lies in the ambient coset. The physical algebra \(V\), if realized at the same universal parameter, is the unique simple graded quotient of \(F\). Thus \(\ker(F\to U)\) is contained in \(\ker(F\to V)\), and \(U\) surjects onto \(V\). Applying (1), physical freeness would require

\[
1+(S-1)\leq D.
\]

But

\[
S-D=mn+1>0.
\]

This contradiction excludes every \(m\geq1\) branch satisfying these premises. In particular, it covers the equal-arm case \(n=0\), where comparison with the ambient algebra alone would give equality and fail to exclude the branch. The independent Heisenberg oscillator supplies the needed strict inequality.

## Specialization at the physical charge

The rational parametrization in Theorem 6.1 is

\[
c(\psi)=-\frac{(n\psi-m-n-1)((n-1)\psi-m-n+1)((n+1)\psi-m-n)}{(\psi-1)\psi},
\]

\[
\lambda(\psi)=-\frac{(\psi-1)\psi}{(n\psi-n-m-2)((n-2)\psi-m-n+2)((n+2)\psi-m-n)}.
\]

At \(\psi=0\), the central charge has a pole except in the constant \((n,m)=(0,1)\) family, whose charge is \(-2\). At \(\psi=1\), it has a pole for \(m>1\); for \(m=1\) the removable value is \(-2(n+1)\). At infinity, it diverges for \(n\geq2\), while the finite limits are \(2m\) for \(n=1\) and \(-(m+1)\) for \(n=0\). None equals \(c_S\) with the displayed \(S\).

Therefore a point of this family at finite physical \((c_S,\lambda_*)\) has a finite parameter \(\psi\neq0,1\). At such a point a zero of the displayed denominator of \(\lambda\) cannot be canceled by its numerator. Finiteness of \(\lambda_*\) excludes that pole. The source's universal-image specialization then applies. Possible enlargement of the actual coset is harmless: the image still embeds in the same ambient algebra, which is all the growth proof uses.

## Consequence for A parameter selection

The [fixed-fiber argument](free-a-identification.md) supplies a universal quotient with first monic relation in weight \(N+1\). Its invariant pairing has no radical through weight \(N\) and a one-dimensional radical at weight \(N+1\). An irreducible determinant component through the physical point therefore has, generically, the same first monic truncation and type \(\mathcal W(2,\ldots,N)\): the nonvanishing lower determinants and a nonzero corank-one adjugate entry persist on an open neighborhood of that component.

If that component is one of the established hook-coset curves, its generic top weight must be \(S=N\). The argument above eliminates every nonprincipal choice. Thus a nonprincipal physical solution would require a truncation component outside that established family, rather than merely another member of the known family at a special level.

This growth argument alone is not a proof that such a component cannot exist. The exhaustion question is explicitly open in the cited source. The subsequent [Newton/Ward argument](a-principal-parameter.md) selects the physical principal parameter without resolving that classification problem. The finite BP character calculation for A6 remains a separate, sharper low-weight check; it is not needed for this asymptotic exclusion lemma.
