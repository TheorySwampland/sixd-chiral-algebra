# Rank-four mixed channel

Date: 2026-11-15. This exact finite correlator calculation identifies the unique coupling locus where the last proposed weight-eight direction has zero projected norm. The subsequent [finite mode criterion](mixed-relation-route.md) proves closure on that locus without interpreting the zero norm; the [conditional A4 identification](rank-four-identification.md) combines these results. The deductions await independent review.

## Input

Use the character, independent half-BPS Casimir products, and saturation through weight seven established in [rank-four obstruction](rank-four-obstruction.md). The central charge is \(c=484\). Choose real unit-normalized half-BPS primary images \(W,U,V\) of weights \(3,4,5\), respectively. The allowed changes by lower-degree Casimir products make these Virasoro primary without changing the target strong-generation statement. Write \(X\) for the weight-six primary obtained from \(:WW:\), and \(Y\) for the weight-seven primary obtained from \(:WU:\).

The same low-weight argument used for \(U\) applies to \(V\): the derivative directions at weight five leave the two half-BPS scalar directions \(f_5,f_2f_3\), and taking the physical orthogonal complement of the latter gives the Virasoro primary \(V\). Thus the following squared half-BPS three-point couplings are real and nonnegative:

\[
x=(C_{WWU})^2,\qquad y=(C_{WUV})^2.
\]

The physical half-BPS OPE selection rules, rather than an assumed outer automorphism of the full vertex algebra, separate the channels used here. The \(WU\) channel has odd R-parity and its singular Virasoro-primary channels are \(W,V\). The \(UU\) channel has even R-parity and its singular channels that couple to \(WW\) are the vacuum, \(U\), and \(X\). The low-weight character has already excluded extra primaries in these ranges. These selection rules are described in the supplied [Woolley source](../input/arxiv-2506.08094v2/source/6dWalgebra.tex), its subsection labelled `OPEselectionrules`; the principal W-algebra bootstrap formulas are not inputs to this calculation.

Let

\[
u=C_{WWU}C_{UUU},\qquad v=C_{WWX}C_{UUX},
\]

where a unit normalization of \(X\) is used when interpreting the individual factors. Equivalently, \(v\) is the invariant coefficient of the entire weight-six primary contribution in the \(WW\)-to-\(UU\) channel. It is convenient to keep \(u,v\) independent initially.

## Correlator reconstruction

Consider

\[
H(z)=\langle W(\infty)U(1)U(z)W(0)\rangle.
\]

At \(z=0\) it has poles of order at most four, supplied by \(W\) and \(V\) exchange. At \(z=1\) it has poles of order at most eight, supplied by the vacuum, \(U\), and \(X\) families. At infinity it obeys \(H(z)=O(z^{-4})\), and interchange of the two weight-three insertions gives

\[
H(z)=z^{-8}H(1/z).
\]

For an internal primary of weight \(h\), the Ward vector for an ordered pair of external weights \((a,b)\), on a Virasoro descendant labelled by a partition \(\lambda\), has component

\[
\gamma_{a,b}(\lambda)
=\prod_i\left(h+\lambda_i a-b+\sum_{j>i}\lambda_j\right).
\]

Contracting two Ward vectors with the inverse Shapovalov matrix gives the corresponding Virasoro-block coefficient. At the mixed pole both pairs are \((4,3)\); at the crossed pole they are \((3,3)\) and \((4,4)\). Let \(b_{h,n}^{\rm mix}\) and \(b_{h,n}^{\rm cross}\) denote those coefficients.

The entire rational function is the sum of its principal parts:

\[
H(z)=\sum_{h=3}^{6}A_hz^{h-7}
+\sum_{h=0}^{7}B_h(1-z)^{h-8},
\]

with

\[
\begin{aligned}
A_3&=x,&A_4&=xb_{3,1}^{\rm mix},\\
A_5&=xb_{3,2}^{\rm mix}+y,&
A_6&=xb_{3,3}^{\rm mix}+yb_{5,1}^{\rm mix},
\end{aligned}
\]

and

\[
B_h=b_{0,h}^{\rm cross}
+\mathbf1_{h\geq4}\,u\,b_{4,h-4}^{\rm cross}
+\mathbf1_{h\geq6}\,v\,b_{6,h-6}^{\rm cross}.
\]

Here the vacuum block has \(b_{0,0}=1,b_{0,1}=0\). No polynomial remainder is allowed because of the behavior at infinity. Vanishing of the coefficients of \(z^{-1},z^{-2},z^{-3}\) at infinity uniquely determines

\[
u=\frac{487}{162}x-\frac{5928}{49247},
\qquad
v=\frac{193325}{61722}x-\frac{3406195}{178318668},
\]

\[
y=\frac{999185}{283662}x-\frac{15}{121}.
\]

Substitution makes inversion crossing an exact rational identity. Thus the mixed correlator is fixed by \(c=484\) and \(x\), using only singular channels already established in the physical cohomology. The calculation assumes neither principal W OPE coefficients nor physical strong generation.

## Primary projection

Expand \(F(z)=z^7H(z)\). Remove the full weight-three and weight-five Virasoro-family contributions to find the weight-seven primary coefficient

\[
a_7=[z^7]F-xb_{3,4}^{\rm mix}-yb_{5,2}^{\rm mix}
=\frac{5(875950577854x+451546736589)}{2128700840409}.
\]

This is positive for \(x\geq0\), consistent with the already established field \(Y\). Removing its complete family as well gives the projected weight-eight coefficient

\[
\begin{aligned}
a_8^{\rm mix}
&=[z^8]F-xb_{3,5}^{\rm mix}-yb_{5,3}^{\rm mix}-a_7b_{7,1}^{\rm mix}\\
&=\frac{143270607168-23382327859x}{40692732696}.
\end{aligned}
\]

The singular weights, subtracted families, and finite-dimensional Gram matrices here all concern actual physical states, not a postulated W-algebra module. The coefficient is the pairing of the primary projection of the relative-derivative \(WU\) state with its reflected counterpart. In particular, a nonzero value proves that this projected state is nonzero. It lies in the odd R-parity channel, whereas the three other new weight-eight states constructed previously are even, so it supplies the missing direction.

The unique zero is

\[
x_*=\frac{143270607168}{23382327859}\approx6.1273029799.
\]

This is exactly the exotic branch value

\[
x_{\rm ex}(c)=\frac{12(c+2)(c+10)^2(5c-4)}{c(c+7)(2c-1)(5c+22)}
\]

at \(c=484\). Equality was checked as an exact rational identity. Therefore the physical weight-eight saturation problem is reduced to excluding \(x=x_*\), or proving closure by another argument on that locus. The independent exotic-null exclusion cannot simply be invoked here, because its classification hypothesis is precisely closure of the singular physical OPEs.

## Pairing sign and the endpoint

There is a physical route to excluding isotropic-vector ambiguities when interpreting the zero. The A-series character removes \(c_1\ne0\) Schur states. For a symmetric-traceless Schur component with R-charge \(R\) and holomorphic tensor spin \(\ell=h-R\), take a null plane polarization \(\epsilon_+\). The six-dimensional inversion tensor obeys

\[
\epsilon_+\cdot I(x)\cdot\epsilon_+=-\frac{\bar z}{z}
\]

up to a positive normalization. Together with the twisted R-polarization factor \(\bar z^{2R}\), the physical positive two-point coefficient gives a chiral bilinear sign \((-1)^\ell\). Distinct six-dimensional quantum-number sectors are orthogonal. The \(WU\) primary projection has odd R-parity throughout, because multiplication by the even-R stress tensor in its Virasoro subtractions preserves that parity. At \(h=8\), all its components therefore have odd \(\ell\) and the same bilinear sign. The reflection ordering in \(H\) contributes the compensating sign, making \(a_8^{\rm mix}\) nonnegative and zero only for a vanishing projected vector. This is a sector-specific use of physical positivity, not a claim of full two-dimensional unitarity.

This sign argument uses the standard identification of the chiral global-primary components with six-dimensional conformal-primary Schur representatives. It should be kept explicit in any later proof relying on endpoint vanishing. The rational calculation and the implication \(a_8^{\rm mix}\ne0\Rightarrow P_8^{3,4}\ne0\) do not require the sign argument.

Combining this sector positivity with \(y\geq0\) gives the candidate allowed interval

\[
\frac{850986}{24180277}\leq x\leq\frac{143270607168}{23382327859}.
\]

The lower endpoint is approximately \(0.0351934\). The upper endpoint is not eliminated by positivity alone. A promising next step is a low-weight Jacobi identity tying the remaining possible primary in \(U_{(0)}V\) to the vanishing mixed composite at the endpoint; that would establish closure there before using the exotic-null contradiction.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/rank-four-mixed.py`. The [script](rank-four-mixed.py) constructs the Virasoro Gram matrices directly, solves the three large-coordinate conditions, verifies inversion crossing exactly, and prints \(u,v,y,a_7,a_8^{\rm mix}\) and the zero locus. It also checks that the zero equals the independently quoted exotic coupling. The script was executed successfully; no principal W OPE is imported into its reconstruction or projection.
