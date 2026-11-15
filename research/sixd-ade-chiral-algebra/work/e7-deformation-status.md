# E7 deformation reduction status

The E7 cohomology calculation was reduced to bounded data before the direct E7 identification was completed by a separate route. The preparatory tables and reusable elimination code are retained for higher-rank work. This note does not claim the full E7 deformation group.

## Completed calculation

The global polynomial ansatz has 315,012 coefficients before any Jacobi relation. The [mixed-stress calculation](e7-deformation-count.py) instead solves only the \((T,T,w_d)\) equations in 1,945 mixed coefficients, excluding the one possible \(TT\) central term. It found

\[
\dim Z_{\mathrm{mixed}}=446,\qquad
\dim B_{\mathrm{mixed}}=393
\]

from 405 generator changes. Requiring the actual conformal stress action removes twelve \(\lambda F_d\) anomalies, leaving 41 mixed-stress classes.

Their distribution by additional \(R\)-loss is

| Loss | Mixed-stress classes | Central class | Residual changes preserving the stress row |
| --- | --- | --- | --- |
| 2 | 4 | 1 | 11 |
| 4 | 18 | 0 | 1 |
| 6 | 13 | 0 | 0 |
| 8 | 5 | 0 | 0 |
| 10 | 1 | 0 | 0 |
| 12 and above | 0 | 0 | 0 |

All generator degrees are even. The calculation and its explicit representatives are saved in [e7-deformation-count.json](e7-deformation-count.json); the run took 61.09 seconds.

On the eleven rows involving either weak seed of weights six and eight, [the covariance calculation](e7-two-base-witt.md) gives exact zero-stress-row kernels of dimensions \(347,174,35\) at losses \(2,4,6\), and zero at every higher even loss. The largest factor block had 564 columns.

The complete [modular PVA table](e7-hydrodynamic-modp.md) is also available. It contains all 28 metrics and 49 ordered connections and used only 80 regular samples, with largest interpolation matrix \(80\times80\).

## Affine elimination

[witt-affine.py](witt-affine.py) solves each covariance block with an inhomogeneous stress row:

\[
Cq+S\theta=0.
\]

It returns a particular family, the homogeneous kernel, all compatibility constraints on \(\theta\), and nonzero-pivot certificates. Every returned kernel and particular solution is checked modulo the prime. The source \(S\) is constructed from the full Cartan PVA, not inferred from degree counts.

[pva-modular.py](pva-modular.py) provides the bracket operations for these tables. Missing pairs and insufficient jet bounds raise errors. Its low-mode operators are available without expanding irrelevant high powers of the spectral parameter.

[e7-affine-jacobi.py](e7-affine-jacobi.py) combines these components on the eleven seed rows. The maximum remaining parameter counts after homogeneous covariance are \(352,192,48,5,1\) at losses \(2,4,6,8,10\), respectively. These are necessary-Jacobi ansatz bounds, not cohomology dimensions.

## Confirmed loss-ten certificate

Only loss ten was run through affine elimination. Its 3,538 raw columns reduce to one stress parameter. The affine compatibility conditions themselves have rank one, so no nonstress Jacobi expansion is needed.

[e7-affine-loss10.json](e7-affine-loss10.json) records the block elimination, and [e7-reduced-jacobi-loss10.json](e7-reduced-jacobi-loss10.json) records the full parameter-rank certificate. The first run had already saved the affine data before starting an unnecessary seed expansion; that process was stopped, and the optimized run resumed from the cache to save the compatibility certificate.

Together with the exact two-base-row propagation lemma, this proves that global cohomology vanishes at loss ten. The same stress-row and homogeneous-covariance reasoning proves vanishing at every loss at least twelve. No corresponding final rank is asserted here for losses \(2,4,6,8\).

## Reproduction

The completed affine certificate can be reproduced with

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e7-affine-jacobi.py --loss 10 --resume-affine
~~~

Omit the resume flag to rebuild its bounded affine blocks. The other loss choices are implementation capabilities; they were not run to a final Jacobi certificate in this batch.

The independent quantum E7 identification is in [e7-identification.md](e7-identification.md). Work moved to E8 after that result, rather than treating this partial cohomology calculation as necessary for an already completed identification.
