# E7 covariance on two generating rows

The fixed-stress-row covariance problem on the eleven E7 OPE rows based at weights six and eight has exact kernel dimensions 347, 174, and 35 at additional R losses two, four, and six. Every higher even-loss kernel vanishes on these rows. This gives 556 necessary covariance candidates before the remaining Jacobi identities and gauge quotient.

The calculation is restricted to these eleven rows; it does not assume that they determine the full E7 deformation. That conclusion requires the separate mode-propagation argument. These results are dated 2026-11-15 and await review.

## Restricted problem

Use degrees \(2,6,8,10,12,14,18\), with \(T=w_2\), and assume \(Q(T,{-})=0\). The input pairs are

\[
(6,j),\quad j=6,8,10,12,14,18,
\qquad
(8,j),\quad j=8,10,12,14,18.
\]

For each pair and each even loss, the script imposes the same exact Virasoro-covariance equation derived in [the E6 covariance note](e6-high-loss.md):

\[
\{T_\lambda Q(w_h{}_\mu w_k)\}_0
-(D+\mu+k\lambda)Q(w_h{}_\mu w_k)
-((h-1)\lambda-\mu)Q(w_h{}_{\lambda+\mu}w_k)=0.
\]

Self-skew symmetry is included when \(h=k\). The computation uses only primary Virasoro transformation laws and commutative differential-polynomial multiplication, with no E7 metric coefficient.

## Size and exact result

Before constructing any matrix, the partition-series count gave 21,126 coefficients in 388 factor-type blocks. The largest block has 564 columns, below the prescribed 1,000-column limit. Each block was handled separately in one process.

| Additional R loss | Cochain coefficients | Largest block | Exact kernel dimension |
| --- | ---: | ---: | ---: |
| 2 | 1,386 | 25 | 347 |
| 4 | 2,579 | 91 | 174 |
| 6 | 3,525 | 200 | 35 |
| 8 | 3,876 | 259 | 0 |
| 10 | 3,537 | 448 | 0 |
| 12 | 2,754 | 564 | 0 |
| 14 | 1,819 | 444 | 0 |
| 16 | 1,003 | 431 | 0 |
| 18 | 466 | 314 | 0 |
| 20 | 155 | 132 | 0 |
| 22 | 25 | 24 | 0 |
| 24 | 1 | 1 | 0 |

Full-rank blocks are certified by Gaussian elimination modulo \(1{,}000{,}000{,}007\), which proves full column rank over \(\mathbb Q\). Every deficient block was then solved exactly over \(\mathbb Q\). Its nullspace vectors were converted to primitive integer vectors and checked against every matrix row, establishing the displayed dimensions rather than only modular bounds.

The nonzero kernels split by input pair as follows:

| Input pair | Loss 2 | Loss 4 | Loss 6 |
| --- | ---: | ---: | ---: |
| \((6,6)\) | 2 | 0 | 0 |
| \((6,8)\) | 5 | 0 | 0 |
| \((6,10)\) | 9 | 1 | 0 |
| \((6,12)\) | 17 | 4 | 0 |
| \((6,14)\) | 29 | 9 | 0 |
| \((6,18)\) | 73 | 43 | 8 |
| \((8,8)\) | 7 | 2 | 0 |
| \((8,10)\) | 17 | 4 | 0 |
| \((8,12)\) | 29 | 10 | 0 |
| \((8,14)\) | 47 | 22 | 3 |
| \((8,18)\) | 112 | 79 | 24 |
| Total | 347 | 174 | 35 |

## Data and limit

[e7-two-base-witt-result.json](e7-two-base-witt-result.json) records every block, modular pivot data, and the exact nonzero kernels. A cochain basis entry specifies its power of \(\mu\) and factors \((d,r)\), meaning \(D^r w_d\); a sparse kernel vector supplies integer coefficients indexed into that basis. This is directly usable in a restricted Jacobi ansatz.

To deduce full cohomological vanishing at higher loss, one must first gauge the stress row to zero and prove that a full cocycle is determined by the eleven listed rows. Neither fact is supplied by this covariance computation. Likewise, the 556 surviving vectors are not asserted to satisfy any nonstress Jacobi identity or to represent distinct cohomology classes.

No matrix for the full 315,012-coefficient E7 ansatz was constructed.

## Reproduction

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e7-two-base-witt.py --count-only
uv run research/sixd-ade-chiral-algebra/work/e7-two-base-witt.py --exact
~~~

[The script](e7-two-base-witt.py) reuses the integer covariance and self-skew routines from the E6 calculation, checks the 1,000-column bound before constructing matrices, and then processes the blocks sequentially.
