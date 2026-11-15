# Exceptional action on exact holomorphic cohomology

Research date: 2026-11-15. Status: an affirmative argument for all simple interacting ADE theories has been obtained. The result and the new arguments below await independent review.

## Result

The proposition in [Physics Atlas #92](../input/92-sixd-exceptional-cohomology-symmetry.md) holds under the exact unitary SCFT and radial-quantization framework specified there. For every simple ADE theory, regular holomorphic modes of the physical stress multiplet give a parity-preserving action of the polynomial exceptional algebra on the exact \(Q_{\mathrm{hol}}\)-cohomology. It extends uniquely to a smooth action of the formal \(E(3|6)\), restricts to the specified residual action, and annihilates the vacuum.

The argument uses published stress-multiplet OPE selection rules, the uniqueness of its superspace three-point structure, and the actual free exceptional current realization. Its new step is a grading bound that makes those inputs sufficient for the **binary regular-mode action** on every physical cohomology class. No all-ADE index formula, tensor-branch comparison, interacting holographic complex, or principal \(W\)-algebra identification is assumed.

The earlier representation-theoretic route also establishes the criterion

> Under the unitary radial-quantization assumptions of the question, the prescribed smooth \(E(3|6)\) action exists if and only if every Schur operator is a singlet of the transverse \(SU(2)\).

This criterion now gives transverse Schur neutrality as a consequence of the direct construction, rather than leaving it as an unresolved premise for types D and E. Its separate proof and the type-A index comparison remain useful independent descriptions of the result; neither is needed to close the direct all-ADE argument.

The conclusion concerns the representation-only statement. A full interacting quantum current or factorization-algebra map requires additional higher identities and is not proved here.

## Direct construction

### Physical mode

The stress multiplet has holomorphic cohomology generators \(J,\Psi,T\) of grading \(D=3,7/2,4\), with respectively three even, six odd, and three even components. Use the original Poincaré supercharges to form their antiholomorphic descendants. For a holomorphic polynomial \(f\), the two-step descendant defines a mode on an arbitrary physical class:

\[
\mathsf M_f(A)[B]
=\left[\oint_{S^5}d^3z\,f(z)A^{(0,2)}(z)B(0)\right].
\]

The residue normalization and component identification are fixed to the Ward-normalized free exceptional realization. This includes the standard half-density convention. A monomial mode has grading

\[
D\bigl(\mathsf M_{z^\alpha}(A)B\bigr)
=D_A+D_B-3-|\alpha|.
\tag{1}
\]

Descent makes the operation well-defined on exact \(Q\)-cohomology. Applying descent and Stokes to the nested linking cycles of three separated points gives the binary super-Jacobi identity with **any** third physical operator. Extracting its coefficients gives the ordinary mode commutator formula. Thus closure of the current brackets determines an action on the whole cohomology, without assuming that the stress subspace generates all operators. [The stress-mode derivation](../work/stress-mode-route.md) includes the mixed identity, its signs, and finite-energy control.

### Closed binary bracket

Equation (1) restricts a bracket of basic stress generators to \(D\leq5\). The exact stress self-OPE selection rule allows, beyond identity and stress, only multiplets whose lowest harmonic degree is at least six; long multiplets have no holomorphic cohomology. Its additional low-degree higher-spin tower is absent in an interacting theory. Hence the exact binary bracket closes on the stress multiplet and identity. The complete degree table and the use of the selection rule for all superdescendants are in [stress OPE closure](../work/stress-ope-closure.md).

The superspace three-point function of three stress multiplets has one structure. Physical stress and R-current Ward normalization fixes its coefficient relative to the stress two-point function. Therefore the stress projection of every secondary bracket is universal and equals the corresponding free-tensor projection.

The free quantum current map identifies this field-valued bracket with the exceptional bracket, modulo exact terms and the identity. This is stronger than an equality of selected charges on a free Fock space: preservation of the binary product by the current map excludes an independent higher-spin field contribution. The [current identification](../work/stress-current-identification.md) gives the actual \(J,\Psi,T\) images, shows that \(T\) is a supersymmetry descendant of \(J\), and treats possible quantum corrections. It supplies the precise bridge used in the free-to-interacting comparison.

### Representation and formal completion

Combine the universal exact bracket with the mixed Jacobi identity. Smearing its vector, current, and odd components defines

\[
\rho_{\mathfrak g,\mathrm{pol}}:
E(3|6)_{\mathrm{pol}}\longrightarrow
\operatorname{End}_{\mathbb C}(H_{\mathfrak g}).
\]

Identity-valued field-bracket terms give no projective correction: every regular secondary mode of the identity is zero. The constant translations, constant R currents, projective vector fields, and specified constant and antisymmetric linear odd modes are the physical residual Ward charges. Thus the restriction is the fixed \(\rho_{\mathrm{res}}\), with the required normalization and physical parity.

Positivity gives \(D\geq3H/4\geq0\), and each fixed \(D\) sector is finite-dimensional. Formula (1) therefore maps each finite-energy vector into the same algebraic direct sum. Every Taylor tail of order \(m\) annihilates a vector of largest occupied degree \(d\) when \(m-1>d\). The polynomial action consequently extends uniquely to formal Taylor series, with no completion of the state space. Regular modes fix the vacuum. The full argument is in [topology reduction](../work/topology-reduction.md).

The construction uses only stress data and exact original supersymmetry. It is uniform across simple ADE theories and requires no assumption on their unknown cohomology multiplicities.

## Representation-theoretic criterion

### Grading and decomposition

Set \(D=(3H+J_1+J_2+J_3)/4\). Weyl-related supercharge positivity on harmonic representatives gives \(D\geq3H/4\geq0\). This grading is discrete and has finite-dimensional eigenspaces on the state space in the question. The formal Euler field acts by \(-D\).

Consequently every polynomial exceptional action extends uniquely to formal Taylor series, satisfies the required smoothness bound, and annihilates the vacuum. For a vector with largest occupied degree \(d\), \(F^mE\) annihilates it whenever \(m-1>d\). Even an initially discontinuous algebraic representation of the formal algebra is forced to satisfy this bound: on a sufficiently high Taylor tail, \(\operatorname{ad}e-(d-b)\) is invertible for every possible target degree \(b\geq0\).

The radial inner product and adjoint-closed residual algebra give an algebraic orthogonal decomposition into irreducible residual modules. A filtration by their smallest primary degrees then proves that an exceptional extension of the whole state space exists exactly when each occurring residual irreducible admits one. Additional exceptional generators cannot evade a constituent obstruction by mixing it with other residual modules. Full proofs are in [topology reduction](../work/topology-reduction.md) and [algebraic extension](../work/algebra-extension.md).

### Generic module

The embedded \(\mathfrak{osp}(6|2)\) and \(E(3|6)\) have the same negative part and degree-zero algebra. PBW therefore identifies the restriction of an exceptional generalized Verma module with the corresponding residual generalized Verma module. Every residual irreducible that is already such a Verma module extends immediately.

The [residual shortening calculation](../work/residual-shortening.md), using the parabolic determinant formula, gives the complete list of exceptions to this generic construction. Comparing that list with Kac–Rudakov exceptional degeneracy singles out the following incompatible six-dimensional multiplets, in Buican–Hayling–Papageorgakis notation:

\[
\mathcal B[c_1>0,c_2,0;d_1,0],\qquad
\mathcal C[c_1,0,0;d_1,0],\qquad
\mathcal C[c_1,0,0;d_1,1],\qquad
\mathcal D[0,0,0;d_1,1].
\]

In each case the exceptional induced module is simple, whereas the physical residual module is its proper quotient as a residual module. That quotient cannot carry an exceptional action with the same top. The constituent reduction makes this an obstruction on the full physical state space.

The scalar case has an especially explicit witness. At compact top \(F(0,0;r;-r-1)\), the residual null vector \(d_1^+d_2^+v\) is mapped by an extra symmetric odd exceptional generator to the surviving vector \(d_3^+v\). Thus setting the physical null to zero is incompatible with that exceptional bracket.

### Allowed shortened module

The remaining shortened modules have compact tops

\[
F(0,0;r;-r),\qquad
F(0,q;r;-2q/3-r-2),\qquad r,q\geq0.
\]

The first family is realized in tensor powers of the free-tensor linear module. For the second family, the [free tensor construction](../work/free-tensor-construction.md) produces a nonzero residual highest vector for every \(q\) in the tensor product of two distinguishable free-tensor linear modules. It gives explicit scalar and fermion coefficients whose lowering-generator actions cancel. The constituent reduction extracts an exceptional extension of the irreducible residual module. Tensoring its top with free scalar highest states supplies every \(r\). The same construction treats the scalar \(q=0\) case by the antisymmetric doublet product.

These constructions establish actual module extensions, not merely equality of supercharacters. They fill the gap that exceptional degeneracy-locus membership alone would leave.

### Schur criterion

The four incompatible families have nonzero transverse \(SU(2)\) highest weights \(c_1,c_1+2,c_1+1,1\), respectively. The allowed shortened families have transverse spin zero, and the generic residual modules have no Schur states. The complete Schur-multiplet classification therefore identifies absence of incompatible residual types with transverse Schur neutrality.

At fixed transverse \(SU(2)\) type, spin statistics fixes the physical parity. Consequently opposite parities cannot cancel that type out of the refined Schur index. Independence of the transverse fugacity is sufficient to establish neutrality. This is why the fully refined index can be used here even though a general unrefined index does not determine the exact cohomology module. The [spectral route](../work/spectral-route.md) supplies the charge dictionary, source locators, and the correction of a source typo in the B-family character.

## Source and alternative route

The direct proof uses Beem–Lemos–Rastelli–van Rees, [*The (2,0) superconformal bootstrap*, Sections 2.3–2.4](https://arxiv.org/abs/1507.05637v1), for superspace uniqueness and stress self-OPE selection. It uses Saberi–Williams, [*Exceptional symmetry in six-dimensional superconformal quantum field theory*, Section 4.4 and Proposition 5.5](https://brianrwilliams.github.io/papers-for-website/e36.pdf), for the actual abelian field-valued current map. Neither reference is claimed to state the all-ADE conclusion proved by combining them here.

Beem–Rastelli–van Rees, [*W Symmetry in six dimensions*, Section 4.1 and Appendix D](https://arxiv.org/abs/1404.1079v2), independently establishes transverse Schur neutrality for the type-A index, including removal of the free center-of-mass tensor. The earlier type-A argument used only that refinement and absence of cancellation, without needing the detailed \(W\)-algebra product.

The same paper presents the D/E formulas as predictions. The [type-D calculation](../work/type-d-index.md) retains the transverse refinement through the sphere integral and isolates the additional instanton premise of that index route. The [tensor-branch route](../work/tensor-branch-route.md) proves useful conditional comparison lemmas but does not produce a faithful comparison for the exact theory. The [locality route](../work/locality-route.md) gives an explicit VOA countermodel to a weaker absence-of-currents argument, and [the spin-charge route](../work/spin-charge-route.md) explains why a center condition alone removes only part of the obstruction. These are preserved as alternative or unsuccessful routes, not as missing premises of the direct proof.

The original [action-route note](../work/action-route.md) correctly identifies the missing implication in an argument based only on background covariance. The direct construction supplies the required binary Ward action through separated-point descent, stress OPE closure, and universal normalization; it does not assume the stronger interacting background coupling.

## Requirement check

| Requirement in the question | Evidence in the construction |
| --- | --- |
| Every simple ADE theory | The exact interacting stress selection rule and Ward normalization are independent of ADE type. |
| Exact physical cohomology, with nulls removed | The action is defined by descendants and OPEs of physical operators and passes to their exact \(Q\)-cohomology. |
| Algebraic finite-energy direct sum | The nonnegative discrete \(D\) grading, finite degree sectors, and (1) keep every image in that sum. |
| Parity-preserving Lie-superalgebra representation | Two-step descent is even, and the mixed super-Jacobi identity yields the mode commutator on arbitrary classes. |
| Specified residual restriction | The low polynomial modes are the Ward-normalized residual charges in the fixed free-current coordinate convention. |
| Vacuum annihilation | Regular residue modes of a current acting on the vacuum have no singular insertion; equivalently use the nonnegative grading and residual invariance. |
| Smooth formal Taylor action | \(F^mE\,v=0\) for \(m>1+d_{\max}(v)\); formal action is the unique finite truncation on each vector. |
| No unintended stronger claim | Higher current identities, a punctured-mode extension, and a full interacting factorization-algebra map are not asserted. |

All requested representation properties are accounted for. The resulting affirmative proof is ready for the separately assigned independent review contemplated by the research entry.
