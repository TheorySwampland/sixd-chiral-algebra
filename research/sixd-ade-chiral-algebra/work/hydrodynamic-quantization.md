# Leading Poisson bracket and the quantization problem

The physical R-filtration determines more than a polynomial graded character. Under the strong-generation and secondary-OPE results obtained in this unit, its first nonzero singular bracket is the first-order Poisson vertex bracket associated with the flat Cartan metric on the Weyl quotient. This identifies a common classical structure across ADE. It does not establish uniqueness of its quantum deformation at a fixed central charge.

This derivation, dated 2026-11-15, retains the physical inputs of [Casimir independence](physical-pbw-theorem.md), the exact physical index framework needed for strong generation, and the [half-BPS comparison](secondary-ope-comparison.md). The new deductions await independent review.

## The first singular R degree

Every harmonic representative transforms in a symmetric-traceless \(SO(5)_R\) representation \([R,0]\). A three-point invariant of three such tensors has even total tensor rank. An epsilon tensor cannot change this conclusion: with only three symmetric tensor groups, at least two of its five indices would lie in the same symmetric group and give zero. Pairs of epsilon tensors reduce to contractions by the metric.

The physical OPE therefore preserves R parity. The [product comparison](holomorphic-topological-product.md) already shows that a singular chiral coefficient strictly lowers the total R charge. The first possible decrease is consequently two. For homogeneous representatives, define

\[
\{a_\lambda b\}_{R}
=\sum_{n\geq0}\frac{\lambda^n}{n!}
\operatorname{pr}_{R_a+R_b-2}(a_{(n)}b).
\]

The associated-graded commutator, Jacobi, and Wick identities give an even Poisson vertex algebra on \(\operatorname{gr}_R V\). Terms involving two singular contractions lower R further and disappear from the leading Leibniz identity. This is the usual filtered-vertex-algebra construction with the first nonzero filtration decrease equal to two.

## First-order form

The established physical PBW basis and strong generation identify the underlying differential algebra with

\[
A=\mathbb C[f_i,Df_i,D^2f_i,\ldots],\qquad
\operatorname{wt}(D^m f_i)=d_i+m,\quad R(D^m f_i)=d_i.
\]

On two zero-derivative generators, the \(n\)-th coefficient of the bracket has weight \(d_i+d_j-n-1\) and R charge \(d_i+d_j-2\). Hence its derivative degree is \(1-n\). No term with \(n\geq2\) is possible. The \(n=1\) coefficient is a polynomial in the zero jets, and the \(n=0\) coefficient is linear in first derivatives. Thus

\[
\{f_i{}_\lambda f_j\}_{R}
=g_{ij}(f)\lambda+\sum_k b_{ij}^{k}(f)Df_k.
\]

The comparison with the protected linking response identifies the metric coefficient:

\[
g_{ij}(f(x))=\sum_{a,b}\partial_a f_i(x)\,\eta^{ab}\,\partial_b f_j(x).
\]

The common normalization is fixed by calibrating with free tensor composites. Equality of these polynomials follows from their values on every regular tensor vacuum; no full ultraviolet-to-free operator map is used.

## Determination of the derivative coefficient

At a regular Cartan point the metric is nondegenerate. The one-dimensional Dubrovin–Novikov theorem says that a nondegenerate first-order Hamiltonian bracket has a flat metric and the corresponding torsion-free metric connection; see the authors' [primary account](https://people.sissa.it/~dubrovin/Papers/1984/dubrovin_novikov_1984_dan.pdf), first section. In particular, the metric fixes the derivative coefficient locally. This statement is local in the field coordinates and does not require a positive real metric.

There is an explicit bracket with the displayed metric: start from the constant Cartan bracket

\[
\{x_a{}_\lambda x_b\}=\eta^{ab}\lambda
\]

and transform to the invariant coordinates \(f_i(x)\). On a regular Cartan cover these are local coordinates, so this transformed bracket and the physical bracket have the same first-order coefficients by the theorem. The physical coefficients are polynomial in the \(f_i\); agreement on the dense regular locus therefore determines them globally. The free differential algebra has no discriminant-supported torsion that could conceal another coefficient.

Consequently the entire leading R-degree Poisson vertex bracket is the Cartan-metric, or hydrodynamic, bracket on the invariant differential algebra. This is stronger than knowing only its metric at one vacuum. It is not the claim that all Weyl-invariant Cartan jets equal the physical algebra: the strict distinction recorded in [the jet note](jet-symbol.md) still applies.

For example, in type A2 choose \(T=p_2/2\), \(W=p_3\) on the traceless three-dimensional Cartan. Newton's identity gives \(p_4=p_2^2/2\), and the resulting bracket is

\[
\{T_\lambda T\}=DT+2\lambda T,\qquad
\{T_\lambda W\}=DW+3\lambda W,\qquad
\{W_\lambda W\}=6T\,DT+6\lambda T^2.
\]

These formulas concern invariant-polynomial coordinates, not unit two-point normalization of the quantum cubic field. They exhibit directly the first-order vertex structure that would be lost by retaining only the zero-jet ordinary Poisson bracket.

## What this does not fix

The central stress-tensor term occurs at R decrease four, whereas the bracket above retains decrease two. With a formal parameter \(\hbar\) assigned R degree two, the homogenized stress-tensor OPE has the schematic bracket

\[
[T_\lambda T]_\hbar
=\hbar(D+2\lambda)T
+\hbar^2\frac c{12}\lambda^3.
\]

Higher generators likewise have quantum terms invisible to the leading bracket. Thus identifying this Poisson vertex algebra does not determine the actual central charge or all higher singular coefficients. The known physical charge supplies one further datum; a uniqueness theorem for the remaining quantization is still required for a general identification.

[Butson–Nair, arXiv:2606.27341v1](https://arxiv.org/html/2606.27341v1), Theorem 7.26, supplies an order-by-order deformation-obstruction framework: extension obstructions lie in coisson \(H^2\), and unobstructed extensions form a torsor for \(H^1\). Proposition 9.10 classifies graded quantizations of the Virasoro Poisson vertex algebra by the single central parameter. The inspected paper does not compute the corresponding uniqueness result for the ADE invariant hydrodynamic bracket above.

Its uniqueness theorem for jets of affine symplectic varieties cannot be imported merely because the Casimir base is an affine space. Here the ordinary bracket obtained by setting derivatives and \(\lambda\) to zero is zero, while the vertex bracket is nonzero and first order in \(\lambda\). The Casimir base with that ordinary bracket is not a positive-dimensional symplectic variety. The rank-one example already has a family of central charges despite its affine-line base.

A sufficient remaining mathematical theorem would identify the allowed graded coisson deformation classes for this Coxeter bracket and show that, after fixing the conformal central charge, all quantizations compatible with the physical filtration are equivalent to the principal one. No vanishing of those deformation groups is asserted here. The subsequent [Cartan-cover analysis](cartan-quantization.md) computes the ordinary Weyl-equivariant cover case and isolates the additional quantum descent problem on the quotient.

## Why low A-series metric data do not select the parameter

For type A, write \(p_s=\sum_{a=1}^{N}x_a^s\), with \(p_1=0\). The metric calculation gives

\[
g_{ij}=ij\left(p_{i+j-2}-\frac1N p_{i-1}p_{j-1}\right).
\]

Before imposing the finite-rank trace relations, set \(q_s=N^{(s-2)/2}p_s\) for \(s\geq2\), with \(q_1=0\). The quadratic coordinate, and hence the stress-tensor normalization at this level, is unchanged. Direct substitution gives

\[
\{q_i{}_\lambda q_j\}_{R}\big|_{\lambda\text{ coefficient}}
=ij\bigl(q_{i+j-2}-q_{i-1}q_{j-1}\bigr).
\]

The explicit \(N\) dependence disappears from these unrestricted low-degree metric formulas. Rank returns through the first finite trace relation and the number of independent coordinates. This does not prove that different quantum parameters have the same full filtered theory; it explains why the near-extremal metric alone, without normalization and higher quantum data, is insufficient to read off the physical \(C_{334}\) or Linshaw parameter. The [subsequent scalar calculation](a-cubic-normalization.md) makes that normalization dependence explicit: the universal seed and gradient metric give \(\lambda_*=3c_N/(2Nn_3)\), leaving a particular ultraviolet cubic norm to determine. The nonzero spin-raising conclusion remains valid and is proved in [the comparison note](secondary-ope-comparison.md).

## Consequence

The general identification has a precise classical input. The subsequent [A-series Ward obstruction](a-principal-parameter.md) and [D-series comparison](d-series-identification.md) complete those families under the retained physical inputs. For exceptional E type, the deformation-theoretic target remains an alternative to the finite seed-OPE comparisons. Neither route may replace the missing quantum statement with the degree list, a central-charge match, or contractibility of the zero-jet base.
