# Stress OPE closure below degree six

Status: direct derivation, 2026-11-15; awaiting independent review. This note supplies the spectrum and universality part of the regular stress-mode construction. The contour identity and identification of the abelian current are treated separately.

## Input and convention

Let \(\mathcal S=\mathcal D[2,0]\) be the unique physical stress multiplet of a simple interacting \((2,0)\) theory. We use the two-label R-symmetry notation and Lorentz-spin subscript of Beem–Lemos–Rastelli–van Rees, [*The (2,0) superconformal bootstrap*, arXiv:1507.05637v1](https://arxiv.org/abs/1507.05637v1). The required published facts are the single superspace three-point structure in Section 2.3 and the stress-multiplet OPE selection rule (2.13) in Section 2.4. They do not depend on a principal \(W\)-algebra identification.

The physical grading is \(D=(3H+J_1+J_2+J_3)/4\). The holomorphic cohomology of \(\mathcal S\) is generated over the three retained translations by the following components:

| Component | \(D\) | Physical parity | Compact type in the Kac–Rudakov convention |
| --- | --- | --- | --- |
| \(J\) | \(3\) | Even | \((0,0;2)\) |
| \(\Psi\) | \(7/2\) | Odd | \((1,0;1)\) |
| \(T\) | \(4\) | Even | \((0,1;0)\) |

These are the \(3+6+3\) holomorphic current components; the symbol \(T\) here denotes the cohomological current representative whose descent contains the ordinary stress tensor. It is not an assertion that a six-dimensional dimension-six stress tensor is itself a dimension-five scalar primary. The same components appear in the actual free exceptional current realization. See [the current identification](stress-current-identification.md).

## Residue grading

Choose anticommuting antiholomorphic descent operators \(G_i\) with \(\{Q_{\mathrm{hol}},G_i\}=\partial_{\bar z_i}\). For a cohomology class \(A\), let \(A^{(0,2)}\) be its two-step descent. A regular secondary mode is

\[
A_{\boldsymbol n}B
=\int_{S^5} dz_1\,dz_2\,dz_3\;
z_1^{n_1}z_2^{n_2}z_3^{n_3}
A^{(0,2)}(z)B(0),
\qquad n_i\geq0.
\]

The universal normalization of the residue is fixed once and used in both the free and interacting theories. Each \(G_i\) has \(D\)-charge \(1/2\); its antiholomorphic one-form has charge \(-1/2\). Their contributions cancel. The holomorphic volume has charge \(-3\), and the monomial has charge \(-|\boldsymbol n|\). Thus

\[
D(A_{\boldsymbol n}B)=D(A)+D(B)-3-|\boldsymbol n|.
\tag{1}
\]

In particular, a binary mode bracket between any two of the three basic stress generators takes values only in degrees \(D\leq5\). Translation covariance reduces brackets of translated generators to these basic brackets by integration by parts. No negative Taylor powers are used.

## Selection rule

The published selection rule allows identity, \(\mathcal S\), \(\mathcal D[4,0]\), \(\mathcal D[0,4]\), the towers \(\mathcal B[2,0]_\ell\) and \(\mathcal B[0,2]_{\ell+1}\) for nonnegative even \(\ell\), and long multiplets. The additional tower \(\mathcal B[0,0]_\ell\) contains higher-spin conserved currents and is absent in an interacting theory. This is the same interacting assumption used in that source; no index formula is invoked.

Using the exact primary dictionary in [the spectral route](spectral-route.md), the smallest harmonic grading in every allowed family is

| OPE family | Smallest harmonic \(D\) |
| --- | --- |
| Identity | \(0\) |
| \(\mathcal S=\mathcal D[2,0]\) | \(3\) |
| \(\mathcal D[4,0]\) | \(6\) |
| \(\mathcal D[0,4]\) | \(6\) |
| \(\mathcal B[2,0]_\ell\) | \(\ell+7\) |
| \(\mathcal B[0,2]_{\ell+1}\) | \(\ell+8\) |
| Long multiplet | No holomorphic cohomology |

For example, a \(\mathcal B[d_1,d_2]_j\) multiplet in this selection rule has spatial orthogonal weights \((a,b,c)=(j,0,0)\), \(k=(d_1+d_2)/2\), and residual primary degree \(j+3k+4\). This gives the two B entries. A scalar D multiplet has degree \(3(d_1+d_2)/2\).

Retained translations raise \(D\) by one, and retained odd raising generators by one-half. No descendant lowers a module's smallest harmonic degree. Equation (1) therefore proves

\[
\text{binary regular bracket of stress generators}
\ \in\ \mathbb C\mathbf1\oplus H_{Q_{\mathrm{hol}}}(\mathcal S).
\tag{2}
\]

This is a statement on exact physical cohomology, using exact multiplet selection and the removal of physical null states. It does not assume a classical complex computes that cohomology. The bound applies to the OPE multiplets of all stress descendants because the cited superspace selection rule applies to their entire supermultiplets.

## Universal stress coefficient

Two half-BPS multiplets and a third stress multiplet have a single superspace three-point structure. Hence the projection of every separated-point stress-component OPE onto \(\mathcal S\), including all descendant coefficients, is fixed by one overall constant. The stress tensor and R-current Ward identities fix that constant when the currents are normalized to generate the specified physical superconformal transformations.

Equivalently, the two-point and three-point stress normalizations both carry the theory's stress coefficient, and their ratio in the Ward-normalized stress OPE is theory-independent. A nonzero lowest R-current mode suffices to fix the common normalization. Supersymmetry fixes the relative normalization of \(J,\Psi,T\). Consequently the noncentral stress projection of the secondary brackets in (2) equals the corresponding projection in the Ward-normalized free tensor theory.

Separated-point uniqueness is sufficient here: the residue sphere never passes through the second insertion, so a contact distribution supported only at coincidence does not change its integral. The mixed commutator is treated with disjoint nested contours, not by multiplying coincident distributional contact terms.

The free tensor OPE also permits the higher-spin tower absent in an interacting theory. Therefore the comparison must use the actual free current statement that its field-valued secondary brackets close modulo exact and identity terms, not just equality of some charges acting on a chosen vector. The [current identification](stress-current-identification.md) isolates this requirement and its source. Once that free field-valued closure is supplied, (2) and the universal stress projection transfer its noncentral exceptional bracket to the interacting theory.

## Representation consequence

The contour proof in [the stress-mode route](stress-mode-route.md) supplies the binary Jacobi identity with an arbitrary spectator class. This means that the regular modes act by the mode algebra defined by their field-valued secondary bracket on the entire physical cohomology, not merely on the stress subspace.

An identity-valued field bracket acts trivially in this representation: every regular secondary mode of \(\mathbf1\) is zero. Thus the identity channel creates no projective central term in this action. This statement concerns regular modes and does not discard a possible higher or punctured-mode anomaly.

With the noncentral free-current identification, the mode algebra is the polynomial exceptional algebra with the specified projective residual embedding. Its action preserves physical parity. The grading bound gives an action on the algebraic finite-energy direct sum, and [topology reduction](topology-reduction.md) extends it uniquely and smoothly to the full formal algebra while fixing the vacuum.

This route uses no transverse Schur-neutrality premise. The completed [free-current identification](stress-current-identification.md) supplies the field-valued bridge just stated. Together with [the mixed contour identity](stress-mode-route.md), it proves the original representation-only target for all simple interacting ADE theories at once. The earlier Schur criterion becomes a spectral consequence. The combined affirmative argument and its requirement check are in [the report](../output/report.md); the result awaits independent review.
