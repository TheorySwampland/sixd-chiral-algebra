# Exceptional modular metric feasibility

Both E7 and E8 fit within a modest single-process modular interpolation calculation. The largest required scalar matrix is \(80\times80\) for E7 and \(163\times163\) for E8. This note counts the spaces and estimates the bounded algebraic workload only; no E7 or E8 hydrodynamic coefficient table has been constructed.

## Count

For basic degrees \(d_i\), let \(m(w)\) count monomials of weighted degree \(w\) in the basic invariants. A metric entry \(g_{ij}\) uses \(m(d_i+d_j-2)\) coefficients. The coefficient of \(Df_k\) in the connection \(B_{ij}\) uses \(m(d_i+d_j-2-d_k)\).

The degree lists are

\[
E_7:\ (2,6,8,10,12,14,18),
\qquad
E_8:\ (2,8,12,14,18,20,24,30).
\]

| Quantity | E7 | E8 |
| --- | ---: | ---: |
| Symmetric metric entries | 28 | 36 |
| Ordered connection one-forms | 49 | 64 |
| Total metric monomial coefficients | 537 | 1140 |
| Total upper-triangle connection coefficients | 1240 | 2958 |
| Total ordered connection coefficients | 2068 | 4981 |
| Largest scalar interpolation dimension | 80 | 163 |
| Largest individual connection coefficient dimension | 67 | 146 |
| Largest full connection one-form dimension | 226 | 511 |

For E7, the largest metric is \(g_{18,18}\), of degree 34. The largest connection component is its \(Df_2\) coefficient, of degree 32. For E8 these are \(g_{30,30}\), of degree 58, and its \(Df_2\) coefficient, of degree 56.

The apparent 226- and 511-dimensional one-form spaces do not require matrices of those sizes. As in [the E6 construction](e6-hydrodynamic-modp.md), solve a rank-seven or rank-eight Jacobian system at each regular Cartan sample to extract the invariant-coordinate components, then interpolate each scalar coefficient separately.

## Scalar basis size

E7 needs the following nonempty weighted-degree spaces:

| Degree | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 | 34 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dimension | 1 | 1 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 14 | 18 | 22 | 29 | 36 | 44 | 55 | 67 | 80 |

For E8:

| Degree | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dimension | 1 | 1 | 1 | 1 | 2 | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 12 | 14 | 17 |

| Degree | 30 | 32 | 34 | 36 | 38 | 40 | 42 | 44 | 46 | 48 | 50 | 52 | 56 | 58 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dimension | 20 | 25 | 28 | 34 | 40 | 47 | 54 | 64 | 72 | 85 | 97 | 111 | 146 | 163 |

Degree 54 is not needed by these metric and connection entries.

## Work estimate

Reuse one interpolation inverse for every scalar polynomial of the same weighted degree. The sums over needed degrees are

\[
\begin{array}{c|rr}
&E_7&E_8\\ \hline
\sum_w m(w)^2&19223&96682\\
\sum_w m(w)^3&1156421&11393950.
\end{array}
\]

The first row counts the scalar entries in all shared square inverses. The second is the standard cubic elimination workload proxy, not a measured runtime. Both are small relative to the available memory; even the E8 matrices contain fewer than one hundred thousand stored scalar entries in total before auxiliary elimination buffers.

The existing root descriptions have 126 vectors for E7 and 240 for E8. At the minimum possible 80 and 163 regular samples, direct Hessian accumulation over all generators uses 3,457,440 and 20,029,440 rank-one scalar terms, respectively. These are bounded finite-field operations, with no large symbolic Cartan expansion.

A suitable next implementation can use the existing E6 interpolation design with fixed sample caps of 128 attempts for E7 and 256 for E8. Each accepted sample must have a nonzero modular Jacobian determinant; each scalar basis must obtain a nonzero evaluation minor. If the cap is exhausted, the script should report the incomplete degree spaces instead of enlarging the calculation automatically. The counts alone do not promise that a particular set of the minimum number of points is nonsingular.

This assessment concerns construction of the classical PVA table. It does not bound the size of a later deformation cochain space, Witt block, or Jacobi matrix.

## Normalization

The cheap quadratic sums can be recorded before table construction. In the exact integer-root normalization of [the exceptional seed script](exceptional-seed.py),

\[
f_2^{E_7}=144(x_1^2+\cdots+x_6^2+2x_7^2),
\qquad
f_2^{E_8}=240(x_1^2+\cdots+x_8^2).
\]

Thus the canonical stress coordinates are

\[
T_{E_7}=f_2/288,\qquad T_{E_8}=f_2/480.
\]

All these normalizing denominators, and the E7 inverse-metric denominator 2, are units modulo 1000003. The prior nonzero Jacobian certificates already show that the chosen basic invariants remain algebraically independent at the stated prime.

The [count script](exceptional-metric-feasibility.py) computes these dimensions by exact dynamic programming and checks the quadratic sums directly from the root vectors. It constructs no metric or connection table. Run it with

    uv run research/sixd-ade-chiral-algebra/work/exceptional-metric-feasibility.py

The script was executed successfully.
