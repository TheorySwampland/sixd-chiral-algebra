# E6 low hydrodynamic metric

The low E6 metric and connection can be reconstructed exactly from evaluations of the 27 minuscule linear forms, without expanding any six-variable invariant. In the orbit normalization of [the exceptional seed calculation](exceptional-seed.md),

\[
\begin{aligned}
g_{55}&=240f_8-\frac{160}{3}f_2f_6+\frac{25}{108}f_2^4,\\
g_{56}&=\frac{1440}{7}f_9-5f_2^2f_5,\\
g_{58}&=\frac{4880}{63}f_2f_9+\frac{320}{3}f_5f_6-\frac{115}{27}f_2^3f_5.
\end{aligned}
\]

The connection coefficients below complete the corresponding first-order PVA brackets. In particular, these data supply every classical bracket entering the triples \((T,f_5,f_5)\) and \((f_5,f_5,f_5)\). They do not determine the lower-filtration quantum corrections.

## Coordinate and stress normalization

Use the 27-element fiber of twice the norm-two E8 root system

\[
\mathcal O=\{r:\ r_6-r_7=-2,\quad r_7+r_8=0\},
\]

restricted to

\[
x=(x_1,x_2,x_3,x_4,x_5,x_6,x_6,-x_6).
\]

Write its linear forms as \(\ell_r(x)\) and set

\[
f_d(x)=\sum_{r\in\mathcal O}\ell_r(x)^d,
\qquad d=2,5,6,8,9,12.
\]

The Cartan metric in these six coordinates is \(\operatorname{diag}(1,1,1,1,1,3)\); its inverse is \(\eta=\operatorname{diag}(1,1,1,1,1,1/3)\). Direct summation of the 27 rank-one quadratic matrices gives

\[
f_2=24(x_1^2+\cdots+x_5^2+3x_6^2).
\]

Thus the requested constant is \(q=24\), and

\[
T=\frac{f_2}{48}.
\]

With the Cartan PVA \(\{x_a{}_\lambda x_b\}=\eta^{ab}\lambda\), this gives

\[
\{T_\lambda T\}=DT+2\lambda T,
\qquad
\{T_\lambda f_d\}=Df_d+d\lambda f_d.
\]

These formulas use the canonical metric above; an additional common normalization of the Cartan bracket scales all the metric coefficients accordingly.

## Connection orientation

Fix the PVA convention

\[
\{f_i{}_\lambda f_j\}=g_{ij}\lambda+B_{ij},
\qquad
g_{ij}=(\nabla f_i)^t\eta\nabla f_j.
\]

The chain rule gives

\[
B_{ij}
=\sum_{a,b,c}
\partial_a f_j\,\eta^{ab}\,\partial_b\partial_c f_i\,Dx_c.
\]

Thus the Hessian belongs to the first input. Reversing the Hessian gives \(B_{ji}\), not \(B_{ij}\). The stress bracket just displayed fixes this orientation: since \(T\) is the quadratic metric function, its Hessian gives \(B_{Tj}=Df_j\).

Skew symmetry gives

\[
B_{ij}+B_{ji}=Dg_{ij},
\qquad B_{ii}=\frac12Dg_{ii}.
\]

## Low bracket

For the self-bracket,

\[
B_{55}
=120Df_8-\frac{80}{3}(f_2Df_6+f_6Df_2)
+\frac{25}{54}f_2^3Df_2.
\]

The mixed connection is

\[
\boxed{B_{56}=\frac{640}{7}Df_9-10f_2f_5Df_2.}
\]

The possible \(f_2^2Df_5\) coefficient vanishes. Its reverse is therefore

\[
B_{65}=\frac{800}{7}Df_9-5f_2^2Df_5.
\]

In stress-normalized coordinates,

\[
\begin{aligned}
g_{55}&=240f_8-2560Tf_6+1228800T^4,\\
B_{55}&=120Df_8-1280(TDf_6+f_6DT)+2457600T^3DT,\\
g_{56}&=\frac{1440}{7}f_9-11520T^2f_5,\\
B_{56}&=\frac{640}{7}Df_9-23040Tf_5DT,\\
B_{65}&=\frac{800}{7}Df_9-11520T^2Df_5.
\end{aligned}
\]

One useful recursive coordinate is

\[
\widetilde f_8=f_8-\frac29f_2f_6+\frac{5}{5184}f_2^4
=f_8-\frac{32}{3}Tf_6+5120T^4.
\]

It puts the classical self-bracket in the short form

\[
\{f_5{}_\lambda f_5\}
=120(D+2\lambda)\widetilde f_8.
\]

This is a triangular change of invariant coordinate, not a statement about a unit-normalized physical quantum primary.

## Bracket needed by the cubic Jacobi identity

The nested \((f_5,f_5,f_5)\) Jacobi identity also uses the bracket with \(f_8\). Its metric is the \(g_{58}\) stated above, and its connection is

\[
\begin{aligned}
B_{58}={}&\frac{400}{63}f_9Df_2-\frac{235}{54}f_2^2f_5Df_2
+\frac{208}{3}f_6Df_5-\frac53f_2^3Df_5\\
&+\frac{40}{3}f_5Df_6+\frac{2080}{63}f_2Df_9.
\end{aligned}
\]

The reverse bracket follows from \(B_{85}=Dg_{58}-B_{58}\). No degree-twelve invariant enters these particular nested brackets. The formulas for \(g_{55},B_{55},g_{56},B_{56},g_{58},B_{58}\), together with the stress brackets, therefore form a small exact classical input for this deformation pilot.

## Why finite evaluation is a proof

The existing exceptional-seed certificate proves that \(f_2,f_5,f_6,f_8,f_9,f_{12}\) are basic E6 invariants. Chevalley's theorem therefore makes the following polynomial bases exhaustive:

| Coefficient | Degree | Invariant basis |
| --- | --- | --- |
| \(g_{55}\) | 8 | \(f_8,\ f_2f_6,\ f_2^4\) |
| \(g_{56}\) | 9 | \(f_9,\ f_2^2f_5\) |
| \(g_{58}\) | 11 | \(f_2f_9,\ f_5f_6,\ f_2^3f_5\) |

For the connections, [Solomon's theorem on invariant differential forms](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/160748DDB7C9D17C5379F6FF65BB5B98/S0027763000011028a.pdf/invariants_of_finite_reflection_groups.pdf), Section 3, states that invariant polynomial one-forms are freely generated over the invariant ring by the differentials of basic invariants. Degree counting gives the exhaustive bases

\[
B_{56}:\quad Df_9,\quad f_2^2Df_5,\quad f_2f_5Df_2,
\]

\[
B_{58}:\quad
f_9Df_2,\quad f_2^2f_5Df_2,\quad
f_6Df_5,\quad f_2^3Df_5,\quad f_5Df_6,\quad f_2Df_9.
\]

The connection expressions constructed from gradients and Hessians are invariant polynomial one-forms, so they lie in these spaces before any numerical evaluation. An invertible evaluation matrix consequently determines the exact polynomial identity. Extra test points are not being used as a probabilistic substitute for a degree bound.

The metric systems use

\[
P_0=(1,2,3,4,5,6),\quad
P_1=(1,0,2,0,3,1),\quad
P_2=(2,-1,3,1,-2,4),
\]

with the first two points sufficient for \(g_{56}\). For \(B_{56}\), use coordinate components \(0,1,2\) at \((1,2,3,0,0,1)\), with zero-based component numbering.

For \(B_{58}\), set

\[
Q_0=(1,0,0,0,0,1),\quad Q_1=(1,1,0,0,0,1),\quad
Q_2=(1,2,0,0,0,1),\quad Q_3=(1,2,1,0,0,1),
\]

and use rows \((Q_0,0),(Q_1,0),(Q_1,5),(Q_2,0),(Q_2,1),(Q_3,0)\). Divide each augmented evaluation row by its common integer factor. The exact coefficient-matrix determinants are

| System | Determinant after row reduction by common integer factors |
| --- | --- |
| \(g_{55}\) | \(683649156314467123200000\) |
| \(g_{56}\) | \(12171523840\) |
| \(g_{58}\) | \(-1352119614341448960000\) |
| \(B_{56}\) | \(1690386432000\) |
| \(B_{58}\) | \(-1279948013568000000\) |

Every system is nonsingular over the rationals. The [exact script](e6-low-metric.py) reconstructs and solves these systems directly from the 27 forms, checks \(q=24\), and verifies the stress orientation and Euler contraction \(x\cdot B_{ij}=(i-1)g_{ij}\). Run it with the following command:

    uv run research/sixd-ade-chiral-algebra/work/e6-low-metric.py

The script was executed successfully. The result supplies exact leading-PVA structure coefficients; a quantum uniqueness conclusion still requires the deformation calculation.
