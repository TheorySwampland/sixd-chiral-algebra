# Casimir jet independence and physical strong generation

The algebraic part of a tensor-branch route can be proved for every ADE type: derivatives of algebraically independent Casimir polynomials remain algebraically independent. A well-defined physical symbol map would therefore prove independence of normally ordered products of the actual Casimir images. Together with an upper bound on the physical character, this would establish the second clause of the target. The physical symbol map is an additional, presently unproved hypothesis.

## Algebraic lemma

Let \(\mathfrak h\cong\mathbb C^r\) be a Cartan space, and let \(f_1,\ldots,f_r\) be homogeneous generators of \(\mathbb C[\mathfrak h]^W\), of degrees \(d_i\). Put

\[
R=\mathbb C[x_{a,m}:1\leq a\leq r,\ m\geq0],\qquad D x_{a,m}=x_{a,m+1}.
\]

Write \(x_m=(x_{1,m},\ldots,x_{r,m})\). There is an injective differential algebra map

\[
\iota:\mathbb C[u_{i,m}:1\leq i\leq r,\ m\geq0]\longrightarrow R,
\qquad u_{i,m}\longmapsto D^m f_i(x_0),
\]

where \(D u_{i,m}=u_{i,m+1}\).

**Proof.** Fix a maximal jet order \(M\). For \(m>0\),

\[
D^m f_i(x_0)=\sum_a\frac{\partial f_i}{\partial x_a}(x_0)x_{a,m}
+P_{i,m}(x_0,\ldots,x_{m-1}).
\]

Order both source and target variables by jet order. The Jacobian matrix of \((f,Df,\ldots,D^M f)\) with respect to \((x_0,x_1,\ldots,x_M)\) is block lower triangular, with \(M+1\) diagonal blocks equal to \(J_f(x_0)\). Consequently its determinant is

\[
\det J_{(f,Df,\ldots,D^M f)}=\bigl(\det J_f(x_0)\bigr)^{M+1}\ne0.
\]

The last inequality follows from algebraic independence of the \(f_i\) in characteristic zero. Thus all jet polynomials up to order \(M\) are algebraically independent. Every alleged relation uses finitely many jets, proving the claim. This argument allows arbitrary homogeneous choices of primitive invariants, including repeated degrees in even \(D_n\).

Give \(x_{a,m}\) weight \(1+m\). Then \(D^m f_i\) has weight \(d_i+m\), and the image of \(\iota\) has Hilbert series

\[
P_{\mathfrak g}(q)=\prod_{i=1}^r\prod_{m\geq0}(1-q^{d_i+m})^{-1}.
\]

## Conditional physical consequence

Let \(V=\chi[T_{\mathfrak g}]\), with finite-dimensional weight spaces and the physical Casimir images \(w_i\). Assume the following two statements.

1. There is an exhaustive nonnegative filtration \(F\) on the actual cohomology \(V\), compatible with the conformal grading, such that \(\operatorname{gr}_F V\) is a commutative differential algebra, normally ordered multiplication induces its multiplication, and translation induces its derivation. There is a differential algebra map

    \[
    \sigma:\operatorname{gr}_F V\longrightarrow R
    \]

    carrying the symbol of each \(w_i\) to \(f_i(x_0)\). The filtration degree of \(w_i\) can be chosen as \(d_i\), while derivatives preserve filtration degree; this is the polynomial degree on the target.

2. The physical dimensions obey the coefficientwise upper bound

    \[
    \operatorname{ch}V\leq P_{\mathfrak g}(q).
    \]

Then the vacuum and fixed-order, fixed-bracketing normally ordered monomials in \(\partial^m w_i\) form a basis of \(V\). In particular, the physical \(w_i\) strongly generate \(V\).

**Proof.** A linear dependence between those monomials would have a highest filtration component. Applying \(\sigma\) gives a nonzero polynomial relation among the \(D^m f_i\), contradicting the lemma. There are exactly \([q^h]P_{\mathfrak g}\) independent monomials at weight \(h\). The assumed upper bound forces them to span every \(V_h\). Neither injectivity nor surjectivity of \(\sigma\) on all of \(\operatorname{gr}_F V\) is needed.

This consequence proves strong generation under the two hypotheses. It does not determine the singular OPE coefficients or prove the first clause of the target. Those require a physical identification of the OPE, an appropriate uniqueness theorem, or a conformal homomorphism from the specified principal W algebra.

## Why the symbol map remains a physical problem

The input fixes \(\mathbb Q_\chi=\widetilde Q_{\mathbf1}-S_{\mathbf3}\) at the conformal origin. Giving a tensor-branch expectation value breaks conformal symmetry, including the special supercharge appearing in this differential. Restriction of ordinary operators to the branch therefore does not automatically descend to this cohomology: a \(\mathbb Q_\chi\)-exact expression need not vanish after such a restriction. A map on the half-BPS ring alone does not establish a map on all its normally ordered derivative products modulo physical nulls.

There is also a concrete conformal obstruction to identifying this map with the ordinary free-tensor conformal embedding. The ultraviolet central charge is \(r+4h^\vee\dim\mathfrak g\), whereas \(r\) free tensors have charge \(r\). Background-charge terms can change a free-boson conformal vector, as in Miura realizations, but the existence of an algebraic realization of the proposed W algebra does not construct a map out of the actual physical cohomology. A filtered symbol map is a weaker candidate precisely because it need not preserve the full conformal OPE.

The next substantive task along this route is to construct a supersymmetric deformation or filtration that preserves the relevant differential and makes the proposed symbol assignment well defined on null classes. Treating the tensor-branch effective theory as an automatic restriction of the ultraviolet chiral algebra would assume this missing step.

The later [Poincaré tensor map](poincare-tensor-map.md) supplies a preserved Poincaré differential with the same harmonic space and an explicit mechanism for primitive-operator matching. It bypasses the special-conformal-charge obstruction above, while leaving the comparison of products and the map on completed local-observable complexes to be constructed.

## Failure of the naive invariant jet replacement

Another tempting replacement is

\[
\operatorname{gr}V\stackrel{?}{=}\mathbb C[J_\infty\mathfrak h]^W.
\]

This invariant algebra is larger than the differential algebra generated by the basic Casimirs, already for \(A_1\). Set \(R=\mathbb C[x_0,x_1,\ldots]\), with the reflection acting as \(x_m\mapsto-x_m\), and let \(f=x_0^2\). Then

\[
Df=2x_0x_1,\qquad D^2f=2x_1^2+2x_0x_2.
\]

At weight four, the full invariant algebra has three linearly independent monomials

\[
x_0^4,\qquad x_0x_2,\qquad x_1^2.
\]

The Casimir differential subalgebra has only \(f^2\) and \(D^2f\) at that weight. Thus \(x_1^2\) is not a polynomial in the Casimir jets. On the open set \(f\ne0\), it is the rational expression

\[
x_1^2=\frac{(Df)^2}{4f}.
\]

This distinguishes jets of the quotient from invariants of jets and shows why data on the regular tensor branch alone can miss a regularity condition at the discriminant. It is an obstruction to a proposed proof shortcut, not a counterexample in the six-dimensional theory.

The exact finite-weight count can be reproduced from the repository root with `uv run research/sixd-ade-chiral-algebra/work/character.py A 1 --cutoff 8`. The candidate Casimir differential character begins with coefficients \((1,0,1,1,2,2,4,4,7)\); the naive invariant jet character gives \((1,0,1,1,3,3,6,7,12)\).

The same quadratic obstruction occurs for every simple ADE reflection representation. Its unique invariant quadratic form \(B\) gives two independent quadratic jet invariants \(B(x_0,x_2)\) and \(B(x_1,x_1)\) of weight four. Derivatives of the single degree-two Casimir give only their sum. Higher-degree Casimirs and products cannot supply the missing quadratic expression, since polynomial degree separates them. Consequently the naive invariant jet algebra universally contains more than the differential Casimir algebra.

## Source and status

The two algebraic arguments and the conditional consequence above are derived here in full; no physical symbol map is claimed. The input half-BPS assignment and the cohomology differential are fixed by [the authoritative problem](../input/91-sixd-ade-chiral-algebra.md). Their physical origin is described in [Beem–Rastelli–van Rees, Section 2](../input/arxiv-1404.1079v2/source/sections/S2_chiral_symmetry.tex) and [Section 4](../input/arxiv-1404.1079v2/source/sections/S4_nonabelian_conjecture.tex). The character discussion is in [Section 4.1](../input/arxiv-1404.1079v2/source/sections/S41_index.tex). This is a conditional research result, pending independent review.
