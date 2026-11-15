# Exceptional extension and transverse Schur spin

Research date: 2026-11-15. Status: initial exploration; the all-ADE proposition is not yet settled. The algebraic arguments below are new results of this exploration and await independent review.

## Result

The representation-only extension problem admits a much smaller spectral formulation:

> Under the unitary radial-quantization assumptions of the question, the prescribed smooth \(E(3|6)\) action exists if and only if every Schur operator is a singlet of the transverse \(SU(2)\).

The proof uses the established exceptional action on a free tensor multiplet as an auxiliary representation, the classification of six-dimensional short multiplets, and the exceptional induced-module degeneracy theorem. It does not identify an interacting theory with a free theory or a proposed holographic complex. It also does not assume the principal \(W\)-algebra identification.

For type \(A\), the fully refined Schur-index result of Beem–Rastelli–van Rees supplies the required singlet condition. Combined with the construction below, this gives an affirmative answer for the interacting \(A_n\) series, subject to the cited physical index input. The proof has not been independently reviewed.

For types \(D\) and \(E\), this exploration has not yet established the fully refined singlet condition. An unrefined Casimir-product index alone does not establish it. Thus the original universal quantifier over all simple ADE theories remains open in this record. No actual ADE counterexample has been found.

## Proof structure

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

## Physical scope

Beem–Rastelli–van Rees, [*W Symmetry in six dimensions*, Section 4.1 and Appendix D](https://arxiv.org/abs/1404.1079v2), explicitly establish transverse Schur neutrality for the type-A index, including removal of the free center-of-mass tensor. This is the input used for the type-A conclusion above. Only the symmetry refinement and its absence of cancellation are used; the detailed \(W\)-algebra product is unnecessary.

The same paper presents the D/E formulas as predictions. Later ADE index literature inspected in [the spectral route](../work/spectral-route.md) gives additional A/D calculations and exceptional checks, but the inspected unrefined expressions do not by themselves prove the required transverse neutrality. A separate [global-form route](../work/global-form-route.md) addresses the spinorial scalar obstruction and its limits; a center selection rule alone would not exclude every spinful B/C family.

The [action route](../work/action-route.md) remains a second possible route to the original goal: exact interacting Ward identities for regular exceptional modes would construct the representation directly. The available local-background algebra calculation and free quantum action do not alone supply those interacting identities.

## Continuation

The next decisive task is to establish or disprove transverse Schur neutrality for every D/E theory with the refinement retained. A proof would complete the representation-only problem by the reduction above. A verified nonzero spinful Schur sector in any simple ADE theory would refute it through an explicit residual-module obstruction.

The original input, topology, vacuum requirement, physical parity, and exact finite-energy state space have all been retained. Neither the all-ADE conclusion nor a full quantum current action is claimed here.
