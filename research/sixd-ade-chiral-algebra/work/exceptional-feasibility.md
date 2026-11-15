# E7 and E8 deformation feasibility

Direct weak-seed calculations are substantially smaller than an unrestricted extension of the E6 computation. The E7 nonstress seed OPE pairs have 571 coefficients in total; the corresponding E8 pairs have 3,284. By comparison, the complete E8 ansatz has over 18 million coefficients and contains a single Virasoro-covariance factor block with 231,981 columns. A propagation argument should therefore precede any attempt to build the large E8 blocks.

These are exact combinatorial counts, dated 2026-11-15. No cochains, PVA matrices, Jacobi ranks, or propagation theorem were computed. In particular, the E6 six-pair determination argument is not assumed to extend to either exceptional type.

## Count convention

The degrees are \((2,6,8,10,12,14,18)\) for E7 and \((2,8,12,14,18,20,24,30)\) for E8. All degrees are even, so a homogeneous polynomial correction of odd additional R loss vanishes automatically.

For an input pair of weights \(h,k\) and additional loss \(\ell>0\), the output has R degree \(h+k-2-\ell\). The combined derivative and spectral-variable degree is \(\ell+1\). For a fixed output factor type with multiplicities \(c_d\), its derivative generating series is

\[
P_{\mathbf c}(q)=\prod_d\prod_{s=1}^{c_d}(1-q^s)^{-1}.
\]

The corresponding cochain block size is \([q^{\ell+1}]P_{\mathbf c}(q)/(1-q)\). A generator change at loss \(\ell\) instead contributes \([q^\ell]P_{\mathbf c}(q)\), with output R degree \(d-\ell\). Counts include unordered input pairs and precede self-skew symmetry, covariance, Jacobi constraints, and gauge quotients.

## Overall size

| Quantity | E7 | E8 |
| --- | ---: | ---: |
| All negative-R cochain coefficients | 315,012 | 18,731,048 |
| Generator-change coefficients | 405 | 4,553 |
| Coefficients in the stress-tensor row | 1,946 | 25,516 |
| Largest stress-row factor block | 125 | 1,346 |
| Largest nonstress covariance factor block | 4,801 | 231,981 |

The largest E7 nonstress block occurs for \((w_{18},w_{18})\), loss 20, and output factor type \(T^4w_6\). The largest E8 block occurs for \((w_{30},w_{30})\), loss 36, and factor type \(T^7w_8\). The largest stress-row blocks occur at \((T,w_{18})\), loss eight, output \(T^2w_6\), and at \((T,w_{30})\), loss 20, output \(T^5\), respectively.

Some early sectors remain substantially smaller:

| Additional loss | E7 coefficients | E7 largest nonstress block | E8 coefficients | E8 largest nonstress block |
| --- | ---: | ---: | ---: | ---: |
| 2 | 6,933 | 41 | 20,499 | 62 |
| 4 | 15,780 | 182 | 60,950 | 252 |
| 6 | 26,740 | 496 | 138,399 | 878 |
| 8 | 36,955 | 945 | 261,786 | 2,596 |

[The result file](exceptional-feasibility-result.json) contains every even-loss sector through loss 34 for E7 and loss 58 for E8, including gauge counts, stress-row counts, block counts, and largest-block witnesses.

## Weak-seed pair size

The established weak seed weights are \((2,6,8)\) for E7 and \((2,8,12)\) for E8. The direct nonstress pair counts are:

| Type | Input pair | Cochain coefficients |
| --- | --- | ---: |
| E7 | \((6,6)\) | 74 |
| E7 | \((6,8)\) | 161 |
| E7 | \((8,8)\) | 336 |
| E7 | Nonstress total | 571 |
| E8 | \((8,8)\) | 220 |
| E8 | \((8,12)\) | 744 |
| E8 | \((12,12)\) | 2,320 |
| E8 | Nonstress total | 3,284 |

Including the seed stress rows gives totals of 617 for E7 and 3,428 for E8. These counts do not show that the listed pairs determine all other deformation coefficients; that requires the separate mode-propagation argument.

For scale only, one can also count the ambient polynomial basis of a seed-triple Jacobi expression. Its output R degree is \(h+k+m-4-\ell\), and its combined derivative and two-spectral-variable degree is \(\ell+2\). Thus each factor type contributes \([q^{\ell+2}]P_{\mathbf c}(q)/(1-q)^2\). Summing over even losses gives:

| Type | Seed triple | Ambient coefficient rows |
| --- | --- | ---: |
| E7 | \((6,6,6)\) | 1,593 |
| E7 | \((6,6,8)\) | 3,262 |
| E7 | \((6,8,8)\) | 6,486 |
| E7 | \((8,8,8)\) | 12,608 |
| E8 | \((8,8,8)\) | 6,956 |
| E8 | \((8,8,12)\) | 21,661 |
| E8 | \((8,12,12)\) | 63,756 |
| E8 | \((12,12,12)\) | 179,271 |

These are ambient basis counts, not counts of nonzero or independent equations. Actual metric coefficients, permutation identities, and prior covariance reductions can lower them. Conversely, using a seed Jacobi identity may require additional OPE pairs beyond the three directly listed.

## Feasible next calculation

The E7 stress-row blocks are small enough to make mixed-Virasoro reduction a reasonable first calculation. For E8, the stress-row problem is still far smaller than the full ansatz, but exact elimination should remain split by loss and output factor type. No computation was launched here.

For both types, the main structural prerequisite is a proved list of OPE pairs sufficient for mode propagation. The direct weak-seed pair counts supply a favorable starting scale; they are not a substitute for that proof. In particular, neither full negative-cohomology vanishing nor a uniform exceptional analogue of the E6 reduced calculation follows from these counts.

## Reproduction

~~~sh
uv run research/sixd-ade-chiral-algebra/work/exceptional-feasibility.py
~~~

[The script](exceptional-feasibility.py) uses only integer partition-series coefficients. It does not enumerate the millions of individual jet monomials or allocate any PVA matrix.
