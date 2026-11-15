# Reflection phase of the even Schur pairing

At even holomorphic weight in the E7 physical algebra, the bilinear two-point matrix on the real global-primary subspace is positive definite after physical null removal. In particular, its restriction to real Virasoro-primary states of weight twelve is positive definite. This supplies the positivity required for the weight-twelve OPE Gram test. It does not assume that the full chiral vertex algebra is unitary, nor infer positivity from its central charge.

The derivation below is new, dated 2026-11-15, and awaits independent review. It uses six-dimensional radial unitarity, the specified twist, and the already established physical strong generation and R-parity rule. The last two inputs imply that the E7 cohomology is a transverse scalar and has even R degree.

## Global primaries are six-dimensional conformal primaries

Write the positive Hodge operator as

\[
\mathcal D=H-\mathcal L_1-2R\geq0.
\]

For a harmonic representative \(v\), \(\mathcal Dv=0\). These statements and the identification of the holomorphic global conformal generators are given in supplied BRvR [Section 2](../input/arxiv-1404.1079v2/source/sections/S2_chiral_symmetry.tex), equations labelled `eq:two_dimensional_conformal_generators`, `eq:twisted_L_def`, and `eq:chirality_condition`.

Every special conformal generator has \(H\)-degree \(-1\) and R degree zero. Its Lorentz \(\mathcal L_1\)-weight is \(-1,0\), or \(+1\). Accordingly its change of \(\mathcal D\) is respectively \(0,-1\), or \(-2\). The unique component with change zero is the holomorphic \(L_1\). Every other component must annihilate \(v\): a nonzero image would have negative Hodge eigenvalue.

The holomorphic global algebra commutes with the supercharges and their adjoints, so \(L_1v\) is harmonic. Thus if the cohomology class is global-primary, its vanishing \(L_1\) class means \(L_1v=0\) as a physical state. All special conformal generators then annihilate \(v\). Therefore every harmonic global primary is a genuine six-dimensional conformal primary.

This applies to a Virasoro primary because it is, in particular, a global primary. No statement about the adjoints of higher Virasoro modes is needed.

## Lorentz and R representation in the present sector

The half-BPS strong generators are transverse scalars. Holomorphic translation and the chiral OPE commute with the transverse rotation group. Physical strong generation therefore makes every E7 cohomology state a transverse singlet; this is stronger than merely choosing a zero-weight component in a nontrivial transverse representation.

Lorentz raising operators that increase \(\mathcal L_1\) also lower \(\mathcal D\) and annihilate a harmonic state. The remaining raising operators are transverse and annihilate the singlet. Hence the corresponding conformal primary is a Lorentz highest-weight tensor with weights \((\ell,0,0)\), or Dynkin labels \([0,\ell,0]\): a symmetric traceless tensor of rank \(\ell\). The R representation of a harmonic state is the symmetric traceless \([R,0]\) representation, as in supplied BRvR Appendix D and [the parity note](physical-completeness.md).

The Schur equation gives

\[
\Delta=2R+\ell,\qquad h=\frac{\Delta+\ell}{2}=R+\ell.
\]

All primitive E7 R degrees are even, and the established R-parity selection rule is preserved by their products. Thus \(R\) is even on the entire E7 cohomology. At even \(h\), every conformal-primary summand consequently has even \(\ell\).

## Two-point phase on a positive real separation

Choose a real tensor basis for a fixed pair of Lorentz and R representations, including all multiplicities. Six-dimensional radial unitarity makes its Hermitian normalization matrix \(G\) positive definite after null removal. For Hermitian tensor fields the same matrix is real symmetric. In null-polarization notation the two-point tensor structure is

\[
\left\langle O_a(x;n,Y_1)O_b(0;n,Y_2)\right\rangle
=G_{ab}\,
\frac{\bigl(n\cdot I(x)\cdot n\bigr)^\ell
\bigl(Y_1\cdot Y_2\bigr)^R}{(x^2)^\Delta},
\qquad
I_{\mu\nu}(x)=\delta_{\mu\nu}-2\frac{x_\mu x_\nu}{x^2}.
\]

Positive conventional normalization factors from the symmetric-traceless projectors may be absorbed into \(G\). The Lorentz structure is the standard unique two-point structure; see [Costa–Penedones–Poland–Rychkov, arXiv:1107.3554, §4.1](https://arxiv.org/html/1107.3554#S4.SS1).

Evaluate on the positive real axis, \(x=r e_1\), \(r>0\). Either complex null polarization \(n_\pm=(e_1\pm i e_2)/\sqrt2\) obeys

\[
n_\pm\cdot I(r e_1)\cdot n_\pm=-1.
\]

The sign is therefore independent of which polarization convention labels the holomorphic highest component. The prescribed R twist has \(Y(r)\cdot Y(0)=r^2\), with positive normalization. This is fixed by the scalar calibration in supplied BRvR [Section 3](../input/arxiv-1404.1079v2/source/sections/S3_abelian_tensor.tex), and is also the explicit polarization convention used in the supplied [bootstrap source](../input/arxiv-2506.08094v2/source/6dWalgebra.tex), §2.3.

Equivalently, \(I(r e_1)n_\pm=-\overline{n_\pm}\). Ordinary radial conjugation includes this inversion tensor and therefore gives the positive radial matrix. The chiral two-point coefficient uses the same holomorphic highest polarization at both points, leaving the factor \((-1)^\ell\). At large positive \(r\), the leading twisted R polarization is the conjugate highest polarization with positive coefficient; there is no additional rank-dependent R phase in the prescribed scalar calibration.

It follows that the twisted two-point function on this axis is

\[
\left\langle O_a^\chi(r)O_b^\chi(0)\right\rangle
=(-1)^\ell G_{ab}\,r^{-2\Delta+2R}
=(-1)^\ell G_{ab}\,r^{-2h}.
\]

Meromorphic covariance fixes the chiral two-point function from this value. Thus its bilinear coefficient on a fixed real conformal-primary block is

\[
\boxed{B_\chi=(-1)^\ell G.}
\]

This is a sign statement for the chosen physical real form, not positivity of a complex bilinear form on arbitrary complex multiples of states. The corresponding Hermitian form is obtained by conjugating the first coefficient vector.

## Application to the weight-twelve Gram matrix

At \(h=12\) in E7, \(R\) and \(\ell=12-R\) are even. Every block in the global-primary subspace therefore has \(B_\chi=G>0\). Different R blocks are orthogonal: at fixed \(h\) they have distinct six-dimensional dimensions \(\Delta=h+R\), and conformal-primary two-point functions of different dimensions vanish. Multiplicities within a fixed block retain their positive matrix \(G\).

The real Virasoro-primary subspace is a subspace of this positive global-primary space. Its bilinear Gram matrix is consequently positive definite. This conclusion does not require a positive invariant adjoint for every mode of the vertex algebra.

The OPE vectors used in the E7 calculation belong to this real form. They are produced from real normalized primitive fields by OPE expansion on the positive axis and projection with real Ward coefficients. Three-point tensor structures for the transverse symmetric tensors are real on that axis in the same polarization convention; possible epsilon structures vanish in this collinear transverse-scalar configuration. The Virasoro projector uses real rational functions of the real charge and weights. Thus taking the primary parts of \(:AA:\) and \(A_{(1)}B\) does not introduce an arbitrary imaginary rephasing.

Let \(v_{AA},v_{AB}\) be these two weight-twelve primary OPE vectors. Their highest-R symbols are, respectively, a nonzero multiple of the decomposable invariant \(f_6^2\) and a polynomial with a nonzero primitive \(f_{12}\) component. The established Casimir PBW and gradient results therefore make them independent. In particular,

\[
\boxed{
B_\chi(v_{AA},v_{AA})B_\chi(v_{AB},v_{AB})
-B_\chi(v_{AA},v_{AB})^2>0.
}
\]

Any candidate with a negative weight-twelve first Gram minor is excluded by the six-dimensional physical pairing. A positive minor is only a necessary condition and does not identify the full E7 OPE or select every remaining branch.

## Scope

The same argument proves the sign \((-1)^{h-R}\) on real transverse-scalar global-primary blocks. It does not assign the same sign to every weight or every R sector, and it does not automatically extend to transverse spinning cohomology. It also does not license replacing all physical block-positivity questions by positivity of the central charge. The present application only needs the even-weight, even-R, transverse-scalar sector established for E7.
