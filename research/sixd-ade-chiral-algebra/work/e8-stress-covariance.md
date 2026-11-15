# E8 bounded stress and covariance reduction

A bounded preprocessing calculation leaves at most 230 parameters for the necessary stress-row and covariance equations on the six initial E8 rows. This combines 55 stress-row quotient parameters, the central parameter, and 174 homogeneous covariance parameters. Compatibility conditions, residual generator changes, and nonstress Jacobi identities have not yet been imposed.

The computation uses \(p=1{,}000{,}003\). Nonzero modular quotient and kernel dimensions are recorded as characteristic-zero upper bounds, not asserted to be exact rational dimensions. Full-column-rank results do certify characteristic-zero vanishing for the corresponding homogeneous blocks. No global E8 cohomology conclusion follows from this batch, which excludes the stress row of \(G_{30}\) and most nonstress OPE rows. The result is dated 2026-11-15 and awaits review.

## Stress-row complex

The target generators have degrees \(8,12,14,18,20,24\). The cochain \(Q(T{}_\lambda w_d)\) has zero coefficients of \(\lambda^0\) and \(\lambda^1\), so translation and conformal weight remain fixed. The central correction \(Q(T,T)\) is separate and does not enter the mixed \((T,T,w_d)\) Jacobi equation.

For a candidate polynomial \(Q(z)\), that equation is

\[
\begin{aligned}
0={}&A_\lambda Q(\mu)-A_\mu Q(\lambda)
+(D+\lambda+d\mu)Q(\lambda)\\
&-(D+\mu+d\lambda)Q(\mu)
-(\lambda-\mu)Q(\lambda+\mu),
\end{aligned}
\]

where \(A_\lambda=\{T_\lambda {-}\}_0\) acts by the primary Virasoro law and the Leibniz rule. A generator change \(w_d\mapsto w_d+\varepsilon F\) has boundary

\[
A_\lambda F-DF-d\lambda F.
\]

The calculation splits by target degree, additional R loss, and output factor multiset. It has 6,435 raw cochain coefficients, 3,729 after fixing the first two powers of \(\lambda\), and 1,203 generator-change coefficients in 112 factor blocks. The largest raw block has 431 columns; the largest fixed-stress block has 295.

| Target weight | Fixed-stress cochains | Modular cocycles | Modular boundary rank | Modular quotient | Residual generator changes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 8 | 15 | 7 | 6 | 1 | 0 |
| 12 | 63 | 26 | 24 | 2 | 0 |
| 14 | 122 | 48 | 43 | 5 | 1 |
| 18 | 422 | 150 | 142 | 8 | 2 |
| 20 | 760 | 260 | 246 | 14 | 5 |
| 24 | 2,347 | 748 | 723 | 25 | 11 |
| Total | 3,729 | 1,239 | 1,184 | 55 | 19 |

The quotient dimensions by additional R loss \(2,4,6,8,10,12\) are \(2,16,17,12,7,1\); they vanish above loss twelve. The residual primary generator changes have dimensions 15 at loss two and four at loss four. These are kernels of the stress-row boundary map, not claims that their full PVA boundaries vanish.

[e8-stress-row.py](e8-stress-row.py) constructs integer Jacobi and boundary matrices. It checks \(CB=0\) over the integers, then computes sparse kernels and canonical quotient representatives over the stated prime field. Every returned kernel and quotient representative is checked against its matrix, and the boundary-plus-quotient span is checked to have the full cocycle dimension. Because this is an integer complex, modular cohomology dimensions bound the rational cohomology dimensions from above.

[The stress-row result](e8-stress-row-result.json) stores the bases, quotient representatives, residual generator changes, and pivot data. It is not a combined 25,516-column stress-row calculation and contains no weight-30 target.

## Six-row covariance

The second calculation assumes the stress row has been fixed and considers only

\[
AA,AB,AC,BB,AD,BC,
\qquad
(\operatorname{wt}A,\operatorname{wt}B,\operatorname{wt}C,\operatorname{wt}D)
=(8,12,14,18).
\]

The prior [row count](e8-two-base-count.md) gives 12,615 coefficients and a largest factor block of 431 columns. [e8-initial-witt.py](e8-initial-witt.py) uses the bounded affine solver with zero sources, imposing Virasoro covariance and self-skew symmetry. Every returned modular kernel vector is checked.

| Additional R loss | Cochain coefficients | Modular rank | Modular kernel dimension |
| --- | ---: | ---: | ---: |
| 2 | 466 | 367 | 99 |
| 4 | 930 | 871 | 59 |
| 6 | 1,440 | 1,424 | 16 |
| 8–24 combined | 9,779 | 9,779 | 0 |

Thus the homogeneous fixed-stress completion space has dimension at most \(99+59+16=174\). For each choice of stress data, its possible affine completions are either empty or modeled on this homogeneous kernel. This gives the necessary-data bound \(55+1+174=230\), before compatibility and residual gauge constraints. It does not assert that all stress data extend, that the 174 vectors satisfy nonstress Jacobi, or that the six rows determine the whole algebra.

[The six-row result](e8-initial-witt-result.json) contains explicit modular kernel vectors and rank certificates. The affine solver's 564-column cap was unchanged. No matrix for the fifteen-row or thirteen-row alternatives was constructed.

## Reproduction

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-stress-row.py --count-only
uv run research/sixd-ade-chiral-algebra/work/e8-stress-row.py
uv run research/sixd-ade-chiral-algebra/work/e8-initial-witt.py
~~~

The calculations ran sequentially in bounded factor blocks. This batch ends here; higher-row propagation and the remaining Jacobi equations are separate tasks.
