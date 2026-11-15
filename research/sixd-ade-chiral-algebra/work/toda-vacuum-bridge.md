# Vacuum chiral reduction of complex Toda

The classical edge-mode reduction of Córdova–Jafferis cannot be converted into the required principal W algebra merely by selecting one of its apparent Toda factors or by discarding the other factor. The parameter and central-charge calculation below gives a concrete obstruction to that shortcut. A calculation of the contour-dependent quantum boundary BRST algebra remains necessary even when the goal is restricted to the vacuum chiral sector.

This is an exploration result dated 2026-11-15, pending independent review. It does not refute the [physical ADE conjecture](../input/91-sixd-ade-chiral-algebra.md).

## Parameter distinction

Use \(\kappa\) for the integer Chern–Simons level, to distinguish it from the affine Drinfeld–Sokolov level \(k_{\mathrm{DS}}\). Let

\[
C_{\mathfrak g}=h^\vee\dim\mathfrak g,\qquad r=\operatorname{rank}\mathfrak g.
\]

The physical target is

\[
k_{\mathrm{DS}}+h^\vee=-1,\qquad c_\chi=r+4C_{\mathfrak g}.
\]

The complex Chern–Simons couplings in [Córdova–Jafferis, arXiv:1605.03997v1](https://arxiv.org/html/1605.03997v1), equations (1.3), (3.2), and (4.5), are

\[
q=\kappa+is,\qquad\widetilde q=\kappa-is,
\qquad
S_\partial=\frac q2 I_{\mathrm{WZW}}(G)
+\frac{\widetilde q}2 I_{\mathrm{WZW}}(\overline G).
\]

Both boundary fields are chiral in the same boundary coordinate. The bar denotes the complex-conjugate sector, not an antiholomorphic spacetime dependence on a single boundary. The two-boundary geometry supplies the opposite chirality separately. At the unorbifolded round point,

\[
\kappa=1,\qquad s=0,\qquad q=\widetilde q=1.
\]

The coefficients \(q/2\) and \(\widetilde q/2\) in this action have not thereby been identified with a renormalized complex affine level in the standard algebraic DS convention. The current normalization, quantum shift, real integration cycle, and ghost complex are part of that missing identification.

## A concrete obstruction to the independent-factor shortcut

Equation (5.8) of Córdova–Jafferis associates the two apparent ordinary-Toda factors with

\[
b_+^2=\frac{2}{\kappa+is},\qquad
b_-^2=\frac{2}{\kappa-is}.
\]

At the round point, both would have \(b_\pm^2=2\). For an ordinary simply laced Toda W algebra, the central charge is

\[
c(b)=r+C_{\mathfrak g}(b+b^{-1})^2.
\]

Consequently either apparent factor would have

\[
c_+=c_-=r+\frac92C_{\mathfrak g},
\]

whereas a tensor product of two independent factors would have

\[
c_{\mathrm{split}}=2r+9C_{\mathfrak g}.
\]

Neither equals \(c_\chi=r+4C_{\mathfrak g}\). The mismatch is already visible for \(A_1\): a selected factor would have charge 28, the tensor product charge 56, and the required physical algebra charge 25.

This calculation is exactly the ordinary-factor interpretation that the source warns against around equations (5.8)–(5.9). Its arithmetic is independent of whether the proposed complex-Toda duality eventually holds. It is not a computation of the actual contour-quantized boundary central charge.

In DS parameters the same issue reads

\[
\psi=k_{\mathrm{DS}}+h^\vee=-b^2
\quad\text{or, by Feigin–Frenkel duality,}\quad
\psi=-b^{-2}.
\]

The naive factor therefore gives \(\psi=-2\) or \(-\tfrac12\), whereas the required point is \(\psi=-1\). Relabeling the geometric integer \(\kappa=1\) as the DS level does not resolve this distinction. Choosing \(\kappa=2\) to make \(b_\pm=1\) would change the geometric orbifold sector and is outside the fixed problem.

## Why a conformal quotient cannot fix the split model

Suppose one nevertheless starts from two independent ordinary Toda vertex algebras with stress tensors \(T_+\) and \(T_-\). Their conformal vector is \(T=T_++T_-\), with charge \(c_{\mathrm{split}}\). Any vacuum-preserving conformal homomorphism \(F\) satisfies

\[
F(T)_{(3)}F(T)
=F(T_{(3)}T)
=\frac{c_{\mathrm{split}}}{2}\mathbf1.
\]

It therefore cannot have the physical conformal vector of charge \(c_\chi\) as its image. In particular, a conformal quotient preserves the central charge; it cannot change 56 to 25 in the rank-one example.

There is also no nonzero vacuum quotient obtained simply by setting one factor's stress tensor to zero. If an ideal contains \(T_-\), then it contains

\[
(T_-)_{(3)}T_-=\frac{c_-}{2}\mathbf1,
\]

and \(c_-\ne0\), so the quotient is zero. The same applies to \(T_+\). Identifying \(T_+\) with \(T_-\) is also impossible by this prescription: the third product of their difference with itself is \((c_++c_-)/2\) times the vacuum.

Selecting a factor as a subalgebra avoids this quotient obstruction but retains the wrong charge \(r+\tfrac92C_{\mathfrak g}\). Thus none of these operations constructs a vacuum-preserving conformal identification with the target. A different quantum reduction, a nontrivial commutant construction, or an integration-cycle quantization could in principle give another algebra, but it would be an additional operation that has to be established.

## What the known quantization argument does supply

Córdova–Jafferis Section 5.1.1 quantizes a basic rank-one complex flat-connection phase space. The resulting space is \(L^2(\mathbb R)\otimes\mathbb C^\kappa\); the finite factor is one-dimensional at \(\kappa=1\). This supports the proposed relation to real Chern–Simons quantization. It does not identify the boundary conformal vector, all local current modes, the physical vacuum submodule, or its OPE. In particular, removing a finite factor in this zero-mode quantization does not justify deleting an independent nonzero-central-charge chiral vertex algebra.

The source explicitly retains two quantum ingredients in Section 5: the improvement of the stress tensor caused by the principal constraint, and the ghost system implementing that constraint. Its displayed central-charge comparison is an asymptotic consistency check; it is not the exact constrained boundary calculation at \(\kappa=1,s=0\). The linked integration contours also obstruct interpreting the two complex field variables as decoupled ordinary Toda theories. These qualifications remain relevant to the vacuum sector because the central term of the stress-tensor OPE is itself vacuum data.

## The smaller theorem that would suffice

One need not prove the full nonchiral complex-Toda/real-Toda duality to use this route. A sufficient replacement is an exact computation of the vacuum boundary local-observable complex arising from the six-dimensional reduction, with the following data fixed together:

1. The real integration cycle and boundary gauge redundancies inherited from the six-dimensional construction, rather than two independently quantized complex sectors.
2. The quantum current levels and complete BRST differential for the principal Nahm-pole constraints, including the determinant and boundary ghost contributions.
3. The conformal vector inherited from the six-dimensional twist, including its improvement, with charge \(r+4C_{\mathfrak g}\).
4. The physical vacuum pairing and null ideal, so that the result is the specified simple algebra rather than an unspecified universal algebra or a larger completion.
5. A map of the actual local \(\mathbb Q_\chi\) classes, carrying each half-BPS Casimir image to the corresponding homogeneous generator and preserving iterated local products.

Items 1–4 isolate the boundary quantization problem. Item 5 is a distinct local-operator comparison problem; an equality of reduced actions or Hilbert spaces does not itself establish it. If the construction gives equality of all Casimir vacuum correlators, the [correlator and dimension criterion](twisted-construction.md#correlator-and-dimension-criterion) can use an independent physical character bound to obtain both target clauses. If it gives a direct isomorphism on the whole local cohomology, no separate character argument is needed.

The classical Casimir-to-principal-slice assignment in Section 6.2 is compatible with this program. Its quantum version must include normal-ordering corrections and, in D and E type, use primitive invariant polynomials rather than assuming a single collection of matrix trace powers covers all degrees. The source's Section 6 expressly assumes the level-one duality from Section 5; the explicit calculations above explain why the assumption cannot be removed by a one-factor DS identification.

## Consequence for continuation

The next useful calculation on this route is the quantum boundary BRST stress tensor and its anomaly at \(\kappa=1,s=0\), with the inherited integration cycle. It must explain why the independent-factor algebra is the wrong quantum object before its currents can be used as a physical W embedding. Repeating the classical Nahm-pole reduction or using the known physical anomaly to assign a DS level would leave this issue untouched. The full ADE proposition remains unresolved.
