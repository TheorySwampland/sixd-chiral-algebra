# Full E6 hydrodynamic PVA modulo 1000003

The complete classical E6 hydrodynamic PVA has been reconstructed over \(\mathbb F_{1000003}\), using the 27 minuscule forms from [the exceptional seed calculation](exceptional-seed.md). The [JSON table](e6-hydrodynamic-modp.json) contains all 21 symmetric metric entries and all 36 ordered connection entries in coordinates

\[
(u_2,u_5,u_6,u_8,u_9,u_{12})=(T,f_5,f_6,f_8,f_9,f_{12}),
\qquad T=f_2/48.
\]

The construction used 22 regular Cartan points, with no matrix larger than \(22\times22\), and no expansion of the six-variable Casimir polynomials. This supplies the classical coefficient data for subsequent modular deformation-rank calculations. No variational cohomology group or deformation rank is computed here.

## Size

Count every invariant monomial allowed by degree before interpolation. For \(d=(2,5,6,8,9,12)\), the metric \(g_{ij}\) has degree \(d_i+d_j-2\), and the coefficient \(b_{ij}^k\) of \(Du_k\) has degree \(d_i+d_j-2-d_k\).

| Quantity | Number of scalar coefficients before zero residues are removed |
| --- | --- |
| 21 symmetric metric polynomials | 130 |
| 21 upper-triangle connection one-forms | 257 |
| 36 ordered connection one-forms | 415 |
| Largest metric polynomial basis | 22 |
| Largest individual connection coefficient basis | 18 |
| Largest full connection one-form basis | 53 |

The largest metric basis has degree 22; the largest individual connection coefficient basis has degree 20. Splitting a connection into its six invariant-coordinate components avoids a 53-variable one-form fit.

The completed table has 121 nonzero metric residues and 385 nonzero connection residues. A zero residue is a statement modulo the specified prime; it does not by itself prove that the corresponding rational coefficient vanishes.

## Bracket convention

The table uses

\[
\{u_i{}_\lambda u_j\}
=g_{ij}(u)\lambda+\sum_k b_{ij}^k(u)Du_k.
\]

With the inverse Cartan metric \(\eta=\operatorname{diag}(1,1,1,1,1,1/3)\),

\[
g_{ij}=(\nabla u_i)^t\eta\nabla u_j,
\qquad
\sum_kb_{ij}^k\,du_k
=(\operatorname{Hess}u_i)\eta\nabla u_j\cdot dx.
\]

The Hessian belongs to the first input. This convention gives

\[
g_{2j}=d_j u_j,\qquad
b_{2j}^k=\delta_j^k,\qquad
b_{j2}^k=(d_j-1)\delta_j^k.
\]

At every sample, the normalized Jacobian has rows \(\nabla u_i\). Solving its transpose against the Cartan covector extracts the six \(b_{ij}^k\) values. The algorithm then interpolates each coefficient in the complete invariant monomial basis of its required degree.

## Exact certification

The prior basic-generator certificate and Chevalley theory give each metric polynomial an a priori finite expansion over \(\mathbb Q\). [Solomon's theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/160748DDB7C9D17C5379F6FF65BB5B98/S0027763000011028a.pdf/invariants_of_finite_reflection_groups.pdf), Section 3, gives each invariant connection one-form a unique polynomial expansion in \(du_2,du_5,du_6,du_8,du_9,du_{12}\). Thus polynomiality and the complete basis dimension are known before sampling.

To certify reduction modulo \(p=1000003\), work over \(\mathbb Z_{(p)}\). The orbit forms have integer coefficients, and the metric and stress normalizations introduce only denominators 3 and 48, which are units in this ring. Every recorded Cartan point has normalized Jacobian determinant nonzero modulo \(p\). Cramer's rule therefore shows that the rational connection-coefficient values at that point lie in \(\mathbb Z_{(p)}\), and their modular linear solve computes their genuine residues.

For any one coefficient polynomial, let \(c\) be its a priori rational coefficient vector in the complete monomial basis. The selected sample values satisfy

\[
Ec=v.
\]

The JSON records a nonzero determinant modulo \(p\) for this evaluation matrix \(E\). Since \(E\in\operatorname{GL}_m(\mathbb Z_{(p)})\) and \(v\in\mathbb Z_{(p)}^m\), it follows that

\[
c=E^{-1}v\in\mathbb Z_{(p)}^m.
\]

This proves \(p\)-integrality of every expansion coefficient and identifies the output as the actual reduction of the characteristic-zero PVA. It is stronger than fitting a finite-field function at some points. No characteristic-\(p\) version of Chevalley or Solomon theory is needed, and no probabilistic conclusion is drawn from a zero evaluation.

The sample generator has fixed seed 91062026. For each weighted degree, independent evaluation rows are selected by exact modular elimination. All bases were completed with the first 22 regular points, within the explicit limit of 128 attempts. The JSON stores every point, every invariant value, every Jacobian determinant, and every selected interpolation minor; the random seed is a reproducibility device rather than a substitute for these certificates.

## Global check

After interpolation, the script checks polynomial identities directly in the invariant coordinates:

\[
b_{ij}^k+b_{ji}^k=\frac{\partial g_{ij}}{\partial u_k}
\quad\text{for all }i,j,k,
\]

\[
\sum_kd_k u_k b_{ij}^k=(d_i-1)g_{ij}
\quad\text{for all }i,j.
\]

All 216 skew-symmetry coefficient identities and all 36 Euler identities pass, as do the stress Ward identities in both orientations. The known exact low coefficient also reduces correctly:

\[
g_{55}=240u_8-2560Tu_6+1228800T^4.
\]

Jacobi holds because the table is the certified reduction of the Cartan-induced characteristic-zero PVA. A large symbolic Jacobi matrix was not constructed or used as a proxy for a deformation computation.

## JSON use

The schema identifier is e6_hydrodynamic_pva_modp_v1. The generator order is stored explicitly. A polynomial entry consists of its weighted degree and a coefficient list; the corresponding exponent vectors are in the monomial basis for that degree. Every exponent vector follows the generator order \((T,w5,w6,w8,w9,w12)\). Coefficients are canonical residues between 0 and \(p-1\).

The metric object uses degree-pair keys such as 5,6 and stores only \(i\leq j\); other entries follow by symmetry. The connection object stores every ordered degree-pair key. Each connection value is a list of six polynomial entries in generator order. Empty coefficient lists represent identically zero polynomials, including components of negative degree.

The construction metadata records the 27 integer linear forms, inverse metric, normalization, sample selection, interpolation certificates, and hashes of the builder and orbit source. This makes the table independently reproducible without an external data file.

Run the builder with the following command:

    uv run research/sixd-ade-chiral-algebra/work/e6-hydrodynamic-modp.py

The [builder](e6-hydrodynamic-modp.py) writes the JSON beside itself. It was executed successfully, and all stated polynomial checks passed.
