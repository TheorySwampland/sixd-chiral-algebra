# Full E8 hydrodynamic PVA modulo 1000003

The [JSON table](e8-hydrodynamic-modp.json) contains all 36 symmetric metric polynomials and all 64 ordered connection one-forms for the E8 Cartan-induced hydrodynamic PVA over \(\mathbb F_{1000003}\). Its coordinates are

\[
(u_2,u_8,u_{12},u_{14},u_{18},u_{20},u_{24},u_{30})
=(T,f_8,f_{12},f_{14},f_{18},f_{20},f_{24},f_{30}),
\qquad T=f_2/480.
\]

The single-process build used 163 regular Cartan samples in 163 attempts, within the fixed cap of 256. No interpolation matrix exceeded \(163\times163\). This artifact provides the complete classical PVA coefficients; no deformation-cohomology rank or large Jacobi matrix was computed.

## Construction

Use all 240 vectors in twice the standard norm-two E8 root system, as constructed by [the exceptional seed script](exceptional-seed.py). For degrees \(d=2,8,12,14,18,20,24,30\), set

\[
f_d(x)=\sum_r(r\cdot x)^d.
\]

The Cartan metric is \(I_8\). The builder checks the exact quadratic matrix

\[
\sum_r r_ar_b=240\delta_{ab},
\qquad f_2=240\sum_a x_a^2,
\]

so the stated normalization gives \(T=\frac12\sum_a x_a^2\).

The convention is

\[
\{u_i{}_\lambda u_j\}
=g_{ij}(u)\lambda+\sum_kb_{ij}^k(u)Du_k,
\]

\[
g_{ij}=(\nabla u_i)^t\nabla u_j,
\qquad
\sum_kb_{ij}^k\,du_k
=(\operatorname{Hess}u_i)\nabla u_j\cdot dx.
\]

The Hessian belongs to the first input. At each regular Cartan sample, the transpose of the normalized invariant Jacobian is inverted to extract the eight invariant-coordinate connection coefficients. Each scalar coefficient is then interpolated in its complete weighted-degree monomial basis.

## Size and certificate

The [count-first bounds](exceptional-metric-feasibility.md) were not enlarged:

| Quantity | Count |
| --- | ---: |
| Symmetric metric coefficients | 1140 |
| Upper-triangle connection coefficients | 2958 |
| Ordered connection coefficients | 4981 |
| Largest scalar interpolation dimension | 163 |
| Largest individual connection coefficient dimension | 146 |
| Regular samples and attempts used | 163 |
| Attempt cap | 256 |

The largest scalar space has degree 58, for \(g_{30,30}\). The largest connection coefficient space has degree 56, for the \(DT\) coefficient of \(B_{30,30}\). The result has 1092 nonzero metric residues and 4791 nonzero connection residues. A zero residue is not being identified with a zero rational coefficient.

The exact certification is the same finite-basis argument used in [the E6 table](e6-hydrodynamic-modp.md#exact-certification). The prior exceptional invariant calculation establishes basic generators over \(\mathbb Q\). Chevalley theory gives the finite metric polynomial bases, and Solomon's theorem gives the finite polynomial one-form bases. Thus the characteristic-zero expansions exist before sampling.

Work over \(\mathbb Z_{(p)}\), \(p=1000003\). The root forms are integral, and the only normalization denominator here is 480, a unit modulo \(p\). Every sampled Jacobian determinant is a unit modulo \(p\), so the extracted rational connection values are \(p\)-integral. Every selected scalar evaluation matrix also has unit determinant. Its exact equation \(Ec=v\) then implies \(c=E^{-1}v\in\mathbb Z_{(p)}^m\). Consequently the output is the genuine modular reduction of the rational coefficients, rather than a finite-field fit without a degree certificate.

The JSON records the 240 linear forms, seed 91082026, every Cartan point and normalized invariant value, every normalized Jacobian determinant, and every scalar interpolation minor. It also records hashes of the builder and root source. The code enforces the attempt cap.

## Global check

The interpolated invariant-coordinate polynomials satisfy

\[
b_{ij}^k+b_{ji}^k=\partial_k g_{ij},
\qquad
\sum_kd_k u_kb_{ij}^k=(d_i-1)g_{ij}.
\]

All 512 skew-symmetry coefficient identities and all 64 Euler identities passed as polynomial identities modulo \(p\). The stress identities also passed in both orientations:

\[
g_{2j}=d_ju_j,\qquad
b_{2j}^k=\delta_j^k,\qquad
b_{j2}^k=(d_j-1)\delta_j^k.
\]

Jacobi follows by reducing the characteristic-zero Cartan-induced PVA. These classical checks are not a deformation-rank calculation.

For convenient access to the exceptional raising chain, the primitive coefficients extracted from the metric table are

| Gradient pair and primitive output | Coefficient modulo 1000003 |
| --- | ---: |
| \(g_{8,8}\): \(f_{14}\) | 92585 |
| \(g_{8,12}\): \(f_{18}\) | 232365 |
| \(g_{8,14}\): \(f_{20}\) | 53964 |
| \(g_{12,14}\): \(f_{24}\) | 659155 |
| \(g_{14,18}\): \(f_{30}\) | 445797 |

All are nonzero, in agreement with the earlier primitive-generation certificate.

## JSON use

The schema identifier is e8_hydrodynamic_pva_modp_v1. Its layout matches the E6 and E7 tables and is accepted by [the modular PVA library](pva-modular.py). A polynomial entry contains its weight and a coefficient list. The matching exponent vectors are in the monomial basis for that weight, in generator order \((T,w8,w12,w14,w18,w20,w24,w30)\).

Metric keys are degree pairs such as 8,12, with only the symmetric upper triangle stored. Connection keys include every ordered pair; each value is a list of eight polynomial entries. Empty coefficient lists denote zero polynomials. All coefficients are canonical residues from 0 through \(p-1\).

Run the builder with

    uv run research/sixd-ade-chiral-algebra/work/e8-hydrodynamic-modp.py

The [builder](e8-hydrodynamic-modp.py) writes the JSON beside itself. It was executed successfully within the stated bounds.
