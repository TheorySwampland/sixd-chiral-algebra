# Cartan quantization and the Weyl descent problem

The established [Coxeter hydrodynamic bracket](hydrodynamic-quantization.md) suggests separating two questions: quantization on the Cartan cover, and descent to the differential Casimir algebra. On the entire polynomial Cartan cover, ordinary Weyl-equivariant formal chiral quantization is rigid. This rigidity does not identify the physical algebra: its nonzero background charge requires a different descent mechanism. The derivations below narrow the remaining mathematical problem and give a precise screening normalization, but do not prove a physical Miura map. New deductions dated 2026-11-15 await independent review.

## Cartan cover rigidity

Let \(\mathfrak h\) be the reflection representation of an irreducible Weyl group \(W\), with nondegenerate invariant metric. The free-boson PVA is

\[
B_{\mathfrak h}=\mathbb C[x_a,Dx_a,D^2x_a,\ldots],
\qquad \{x_a{}_\lambda x_b\}=\eta_{ab}\lambda.
\]

[Bakalov–De Sole–Kac, arXiv:1903.12059v2](https://arxiv.org/html/1903.12059v2), Theorem 4.2, computes its variational cohomology in the purely even case:

\[
H^n_{\mathrm{PV}}(B_{\mathfrak h},B_{\mathfrak h})
\cong\bigwedge^n\mathfrak h^*\oplus\bigwedge^{n+1}\mathfrak h^*.
\]

Every positive exterior power has zero Weyl-invariant subspace. To prove this, write a reflection-invariant alternating form as

\[
\omega=\alpha^*\wedge\beta+\gamma,
\]

where \(\beta,\gamma\) are tangential to the reflection hyperplane with normal \(\alpha\). The reflection changes the first summand's sign and fixes the second, so \(\beta=0\), equivalently \(\iota_\alpha\omega=0\). Apply this to every root. Their span is \(\mathfrak h\), so \(\omega=0\) in every positive degree. Consequently

\[
H^n_{\mathrm{PV}}(B_{\mathfrak h},B_{\mathfrak h})^W=0,
\qquad n\geq1.
\]

The comparison for very-smooth differential algebras and the order-by-order quantization theorem in [Butson–Nair, arXiv:2606.27341v1](https://arxiv.org/html/2606.27341v1), Corollary 5.45 and Theorem 7.26, turn this into a formal chiral statement. In their shifted convention, the relevant difference group \(H^1_{\mathrm c}\) corresponds to variational \(H^2_{\mathrm{PV}}\). An equivariant difference cocycle is exact; averaging a primitive over the finite group gives an equivariant primitive. Inductively remove the difference at every order. The usual Heisenberg quantization supplies existence.

**Conclusion.** Among formal quantizations of the whole polynomial Cartan PVA with its fixed ordinary linear Weyl action, there is one equivalence class of nonconformal chiral quantizations, represented by the Heisenberg algebra. This statement fixes the underlying classical product and bracket and uses the formal deformation category of the cited theorem. It does not assert convergence of an arbitrary formal gauge at a numerical parameter or preservation of an independently chosen conformal vector.

This argument is stronger than importing a generic Hamiltonian Darboux statement. [Getzler, arXiv:math/0002164v1](https://arxiv.org/html/math/0002164v1), Theorem 5.3, gives formality for Hamiltonian operators, with normal forms also containing a metric Lie algebra bracket and a Lie-algebra two-cocycle. Those data are exactly the kind of alternating tensors removed here by full Weyl equivariance. Getzler's result alone is not a quantum vertex-algebra uniqueness theorem.

## Why this does not identify the quotient

The physical associated graded is

\[
A=\mathbb C[f_i,Df_i,D^2f_i,\ldots]
=\mathbb C[J_\infty(\mathfrak h/W)],
\]

whereas ordinary Weyl invariants of the cover are \(B_{\mathfrak h}^W\). These rings differ, as already illustrated in [the jet comparison](jet-symbol.md). Therefore rigidity of equivariant cover quantizations does not imply rigidity of quantizations of \(A\).

There is an independent conformal obstruction to that shortcut. In an orthonormal Heisenberg basis with bracket \([J_a{}_{\lambda}J_b]=\delta_{ab}\lambda\), the weight-two conformal field with the standard quadratic leading symbol has the form

\[
T_Q=\frac12\sum_a:J_aJ_a:+\sum_a Q_aDJ_a,
\qquad c=r-12(Q,Q).
\]

If the ordinary linear Weyl action fixes this conformal field, then it fixes \(Q\). Since the irreducible reflection representation has no invariant vector, \(Q=0\) and \(c=r\). The physical value \(r+4h^\vee\dim\mathfrak g\) is different.

Thus an embedding with the expected quadratic stress symbol cannot simultaneously preserve the physical conformal vector and use undeformed linear Weyl invariance on the Cartan bosons. The actual Miura realization uses a background charge, and the relevant relation between different chambers must be implemented by screening or reflection intertwiners, or some other nontrivial descent. The absence of Weyl-invariant deformation classes on the polynomial cover is consistent with, rather than contrary to, the nontrivial W-algebra family on the quotient.

## Rank one shows where discriminant denominators enter

Already at the commutative differential level, the Miura expression

\[
t(x)=\frac12x^2+\varepsilon Dx
\]

is not fixed by \(x\mapsto-x\) when \(\varepsilon\ne0\). Seek a formal differential substitution \(s_\varepsilon(x)=-x+O(\varepsilon)\) which fixes \(t\). Solving the quadratic differential equation order by order, after inverting \(x\), gives

\[
s_\varepsilon(x)
=-x-2\varepsilon\frac{Dx}{x}
+\varepsilon^2\left(4\frac{(Dx)^2}{x^3}-2\frac{D^2x}{x^2}\right)
+O(\varepsilon^3).
\]

At every order the next coefficient is fixed by division by the leading coefficient \(-x\). This constructs a unique formal branch with leading term \(-x\). Its square is the identity: composing twice fixes \(t\), has leading term \(+x\), and that branch has the unique solution \(x\) itself. Hence even the first nontrivial descent model introduces denominators on the reflection hyperplane. This calculation is a statement about differential algebras; it is not asserted to be a quantum vertex-algebra automorphism.

The example pinpoints why ordinary Weyl-equivariant polynomial rigidity cannot settle the exceptional case. A useful next theorem would classify the compatible chamber intertwiners and their extension across the discriminant, including the rank-two braid compatibility. The restriction to a single root orbit makes a one-parameter answer plausible, but no proof that codimension-two compatibility or higher extension data are automatic is supplied here.

## Screening normalization fixes the target parameter

For a prospective physical screening construction, use bosons with

\[
\phi_a(z)\phi_b(w)\sim-\delta_{ab}\log(z-w),
\qquad
T=-\frac12:(D\phi,D\phi):+(Q,D^2\phi).
\]

Their central charge is \(c=r+12(Q,Q)\). The exponential with momentum \(b\alpha_i\), for a simple root of squared length two, has conformal weight

\[
\Delta_i=b(Q,\alpha_i)-b^2.
\]

If all simple-root screening currents are weight one with the same parameter \(b\), then

\[
(Q,\alpha_i)=b+b^{-1}\quad\text{for every }i,
\qquad Q=(b+b^{-1})\rho.
\]

Because the simple roots span the Cartan, there is no additional unconstrained background-charge component. Using \((\rho,\rho)=h^\vee\dim\mathfrak g/12\), the fixed physical central charge gives

\[
(b+b^{-1})^2=4,
\]

so \(b=1\) or \(b=-1\), differing by the sign convention for the bosons. With \(k+h^\vee=-b^{-2}\), this fixes \(k=-h^\vee-1\). In particular, a screening proof would not require a separate high-rank parameter selection once the physical stress tensor and uniform simple-root screening normalization are established.

This is conditional on the screening realization itself. Neither the leading gradient bracket nor cover rigidity constructs screening currents acting on the exact physical local cohomology, proves a common parameter for all roots in the quantum realization, or proves that their kernel at \(b=1\) is exhausted by the principal fields. The [screening criterion](twisted-construction.md) states the remaining injectivity and kernel conditions explicitly.

## Exceptional finite seed route

The independent computation in [exceptional-seed.md](exceptional-seed.md) gives a complementary reduction: under the already established physical PBW and gradient-bracket inputs, E6, E7, and E8 are weakly generated by \((T,w_5,w_6)\), \((T,w_6,w_8)\), and \((T,w_8,w_{12})\), respectively. This supplies a finite quantum seed problem instead of a direct calculation involving all primitive generators. It does not itself fix the lower-R quantum terms of those seed OPEs.
