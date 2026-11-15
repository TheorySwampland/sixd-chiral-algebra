# Full E7 hydrodynamic PVA modulo 1000003

The [JSON table](e7-hydrodynamic-modp.json) contains all 28 symmetric metric polynomials and all 49 ordered connection one-forms for the E7 Cartan-induced hydrodynamic PVA over \(\mathbb F_{1000003}\). The normalized coordinates are

\[
(u_2,u_6,u_8,u_{10},u_{12},u_{14},u_{18})
=(T,f_6,f_8,f_{10},f_{12},f_{14},f_{18}),
\qquad T=f_2/288.
\]

The bounded single-process build used 80 regular Cartan samples in 80 attempts, within the fixed cap of 128. Its largest interpolation matrix was \(80\times80\). No E8 table, large Jacobi matrix, or deformation-cohomology rank was computed in this step.

## Construction

Use the 126 twice-standard E8 roots satisfying \(r_7+r_8=0\), and the Cartan embedding

\[
x=(x_1,\ldots,x_6,x_7,-x_7).
\]

The integer linear forms are \((r_1,\ldots,r_6,r_7-r_8)\cdot x\). Their power sums at degrees \(2,6,8,10,12,14,18\) are the basic invariants already certified in [the exceptional seed calculation](exceptional-seed.md). The inverse Cartan metric is \(\operatorname{diag}(1,1,1,1,1,1,1/2)\).

An exact quadratic sum in the builder verifies

\[
f_2=144(x_1^2+\cdots+x_6^2+2x_7^2),
\]

which fixes the stress normalization above.

The bracket convention is

\[
\{u_i{}_\lambda u_j\}
=g_{ij}(u)\lambda+\sum_kb_{ij}^k(u)Du_k,
\]

with

\[
g_{ij}=(\nabla u_i)^t\eta\nabla u_j,
\qquad
\sum_kb_{ij}^k\,du_k
=(\operatorname{Hess}u_i)\eta\nabla u_j\cdot dx.
\]

The Hessian belongs to the first input. At each regular Cartan point, the transpose of the normalized invariant Jacobian is inverted to obtain the seven connection coefficients. Each scalar coefficient is then interpolated in the complete invariant monomial basis of the required weighted degree.

## Size and certificate

The count-first bounds from [the feasibility note](exceptional-metric-feasibility.md) were attained without enlargement:

| Quantity | Count |
| --- | ---: |
| Symmetric metric coefficients | 537 |
| Upper-triangle connection coefficients | 1240 |
| Ordered connection coefficients | 2068 |
| Largest scalar interpolation dimension | 80 |
| Largest individual connection coefficient dimension | 67 |
| Regular Cartan samples used | 80 |
| Sample attempts permitted | 128 |

There are 504 nonzero metric residues and 1952 nonzero connection residues. A zero residue is not asserted to be a zero rational coefficient.

Chevalley's invariant-ring theorem and Solomon's invariant-one-form theorem give the complete finite-dimensional expansion spaces over \(\mathbb Q\) before sampling. The same \(p\)-integrality argument as in [the E6 certificate](e6-hydrodynamic-modp.md#exact-certification) applies here. The input coefficients lie in \(\mathbb Z_{(p)}\), since the only normalization denominators are 2 and 288. Every sampled normalized Jacobian determinant and every selected scalar evaluation determinant is a unit modulo \(p=1000003\).

Solving the Jacobian at a sample therefore gives the genuine residue of its rational connection-coefficient value. For the global coefficient vector, the exact relation \(Ec=v\), with \(E\) invertible over \(\mathbb Z_{(p)}\), then proves \(c=E^{-1}v\in\mathbb Z_{(p)}^m\). Thus the table is the legitimate reduction of the characteristic-zero polynomial PVA, rather than an uncertified finite-field fit. No characteristic-\(p\) analogue of the invariant-theory theorems is required.

The JSON records the random seed 91072026, the 126 linear forms, every sample point and invariant value, every normalized Jacobian determinant, each selected interpolation minor, and hashes of the builder and root source. The sample cap is enforced in the code.

## Global check

After interpolation, the builder verifies polynomial identities in invariant coordinates:

\[
b_{ij}^k+b_{ji}^k=\partial_k g_{ij}
\quad\text{for all }i,j,k,
\qquad
\sum_kd_k u_kb_{ij}^k=(d_i-1)g_{ij}
\quad\text{for all }i,j.
\]

All 343 skew-symmetry coefficient identities and all 49 Euler identities passed. The stress Ward identities passed in both orientations:

\[
g_{2j}=d_j u_j,\qquad
b_{2j}^k=\delta_j^k,\qquad
b_{j2}^k=(d_j-1)\delta_j^k.
\]

Jacobi follows by reduction of the Cartan-induced characteristic-zero PVA. These checks concern the classical table; they do not compute the deformation differential or its rank.

## JSON use

The schema identifier is e7_hydrodynamic_pva_modp_v1. Its layout matches the E6 table. Every polynomial entry has a weight and a coefficient list, paired with the exponent vectors in the monomial basis for that weight. Exponents follow the stored generator order \((T,w6,w8,w10,w12,w14,w18)\).

Metric keys are degree pairs such as 6,8, with only the symmetric upper triangle stored. Connection keys include every ordered degree pair; each value contains seven polynomial entries in generator order. Empty coefficient lists denote zero polynomials. Every residue is represented between 0 and \(p-1\).

Run the builder with

    uv run research/sixd-ade-chiral-algebra/work/e7-hydrodynamic-modp.py

The [builder](e7-hydrodynamic-modp.py) writes the JSON beside itself. It was executed successfully within the stated bounds.
