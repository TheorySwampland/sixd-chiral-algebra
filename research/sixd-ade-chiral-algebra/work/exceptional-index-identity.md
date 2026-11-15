# Exceptional index identity from enhanced supersymmetry

The uncomputed high-charge elliptic genera are not all needed to obtain the exceptional Schur index. A two-sided supersymmetry pairing at a special mass would determine every charge sector from its known zero-momentum term. Together with a universal string Goldstino zero mode at the other special mass, this gives both identities used by Duan–Nahmgoong. The resulting all-charge reduction is explicit below. Its remaining physical hypothesis is validity of those pairings for the regulated exceptional-string index, including noncompact and singular sectors; that hypothesis is not established by the finite data in the source.

This is an exploratory result dated 2026-11-15, pending independent review. It strengthens the route to an exact exceptional character but does not identify the physical VOA or prove its strong generation.

## Convention and source

Use \(\epsilon_\pm=(\epsilon_1\pm\epsilon_2)/2\), \(q=e^{2\pi i\tau}\), and \(Q^{\mathbf n}=e^{-\mathbf n\cdot\mathbf v}\). Write

\[
Z_{\mathbb R^4\times T^2}=Z_0\sum_{\mathbf n\geq0}Z_{\mathbf n}Q^{\mathbf n},\qquad Z_{\mathbf0}=1.
\]

The relevant input is [Duan–Nahmgoong, arXiv:2009.03626v2](https://arxiv.org/html/2009.03626v2), Section 3.1, PDF equations (3.7)–(3.11), and Section 4.2, equations (4.26)–(4.31). In the HTML conversion these are equations (20)–(25) and (66)–(71). Their perturbative matching fixes every \(q^0\) coefficient for any ADE gauge algebra. Their computed exceptional genera test the special identities but do not prove them at all charges.

An earlier primary mechanism is [Haghighat–Iqbal–Kozcaz–Lockhart–Vafa, *M-Strings*, arXiv:1305.6322v2](https://arxiv.org/html/1305.6322v2), Section 2.3.1, PDF equations (2.17)–(2.20). It explicitly states that \(m=\pm\epsilon_-\) restores worldsheet \((2,2)\) supersymmetry and makes the genus independent of \(\tau\), while \(m=\pm\epsilon_+\) supplies a center-of-mass fermion zero mode and annihilates the unmodified genus. The explicit brane discussion is for the A-series. Section 2.4 describes an ADE quiver realization but explains that its full mass symmetry is not manifest. Extending the Ward identity to the physical exceptional index is therefore a substantive step, rather than an already-quoted all-ADE theorem from that paper.

## All-charge algebraic reduction

The known purely perturbative input is

\[
Z_0=\operatorname{PE}\left[r\,
\frac{\sinh\frac{m+\epsilon_-}{2}\sinh\frac{m-\epsilon_-}{2}}
{\sinh\frac{\epsilon_1}{2}\sinh\frac{\epsilon_2}{2}}
\frac{q}{1-q}\right],
\]

\[
Z_{\rm pert}=\operatorname{PE}\left[
\frac{\sinh\frac{m+\epsilon_+}{2}\sinh\frac{m-\epsilon_+}{2}}
{\sinh\frac{\epsilon_1}{2}\sinh\frac{\epsilon_2}{2}}
\sum_{\alpha>0}e^{-\alpha(\mathbf v)}\right],
\qquad
[Z_0Z_{\mathbf n}]_{q^0}=[Z_{\rm pert}]_{Q^{\mathbf n}}.
\]

At \(m=\epsilon_-\), the first numerator vanishes, while the second ratio equals \(-1\): \(m+\epsilon_+=\epsilon_1\) and \(m-\epsilon_+=-\epsilon_2\). Thus

\[
Z_0|_{m=\epsilon_-}=1,
\qquad
Z_{\rm pert}|_{m=\epsilon_-}
=\operatorname{PE}\left[-\sum_{\alpha>0}e^{-\alpha(\mathbf v)}\right]
=\prod_{\alpha>0}(1-e^{-\alpha(\mathbf v)}).
\]

**Conditional proposition.** If each specialized \(Z_{\mathbf n}|_{m=\epsilon_-}\) is independent of \(q\), and specialization commutes with its nonnegative \(q\) expansion at generic \(\epsilon_{1,2}\), then

\[
\sum_{\mathbf n\geq0}Z_{\mathbf n}|_{m=\epsilon_-}Q^{\mathbf n}
=\prod_{\alpha>0}(1-e^{-\alpha(\mathbf v)}).
\]

**Proof.** Each coefficient is its own \(q^0\) coefficient, which is fixed by the displayed perturbative matching. The argument works coefficientwise in the string fugacities and needs no truncation or exchange of an infinite charge sum. Symmetry under \(m\mapsto-m\) gives the other sign.

If the unmodified genus of every nonempty string sector vanishes at \(m=\pm\epsilon_+\), then the other identity follows directly:

\[
\sum_{\mathbf n\geq0}Z_{\mathbf n}|_{m=\pm\epsilon_+}Q^{\mathbf n}=1.
\]

These two conclusions are exactly the special identities inserted into the sphere-localization integral. Their proof needs only the special-mass Ward identities, not knowledge of arbitrary refined genera or a conjectured bound on all refined GV invariants.

## Supercharge mechanism

The half-BPS string preserves a \((4,4)\) algebra. In a convention where the mass rotation acts with opposite signs in the last two planes, the combined twist has weights

\[
t=(\epsilon_1,\epsilon_2,m-\epsilon_+,-m-\epsilon_+).
\]

The preserved supercharge with weight \((1,1,1,1)/2\) is neutral for generic parameters. The opposite worldsheet chirality has a preserved supercharge of weight \((1,-1,-1,1)/2\), whose twist charge is

\[
t\cdot(1,-1,-1,1)/2=\epsilon_--m.
\]

At \(m=\epsilon_-\), this additional supercharge and its adjoint commute with the equivariant trace. In a charge sector where the ordinary supersymmetric trace Ward identity holds, the original supercharge restricts to one chiral ground-state sector and the additional one pairs every positive excitation of the opposite chirality. With the physical zero-momentum normalization of the index, this removes all \(q^{k>0}\) coefficients. This is the two-sided index explanation of the \(\tau\)-independence used above.

The string also breaks supercharges of opposite transverse and R-symmetry chiralities. A broken supercharge with weight \((1,1,-1,1)/2\) has twist charge \(\epsilon_+-m\). At \(m=\epsilon_+\), its associated universal fermionic zero mode is neutral. Its two states contribute \(1-1=0\) to the unmodified trace in every nonempty string sector. Removing that zero mode or inserting a fermion-number factor defines a different index and would invalidate this particular vanishing argument.

These charge statements depend on the common half-BPS \((2,0)\) supersymmetry algebra rather than a choice of Dynkin diagram. The extension from A to D/E therefore has a uniform kinematic mechanism. What remains to be justified is that the regulator and the definition of the exceptional equivariant genus preserve these pairings on the complete physical sector. The formal Lie-superalgebra computation alone cannot rule out a contribution from a continuum or a singular boundary of a noncompact string moduli space.

## Instanton interpretation and mass shift

[Okuda–Pestun, arXiv:1004.1222v1](https://arxiv.org/html/1004.1222), around equations (5)–(8), gives the arbitrary-gauge-group Goldstino argument for vanishing nonzero instanton sectors at Nekrasov mass \(m_N=\epsilon_1\) or \(\epsilon_2\). Their notation uses \(\epsilon_+^{\rm OP}=\epsilon_1+\epsilon_2\), and the correct conversion is

\[
m_N=m+\frac{\epsilon_1+\epsilon_2}{2}=m+\epsilon_+.
\]

Thus these loci coincide with \(m=\pm\epsilon_-\) above. The paper introduces a finite-radius five-dimensional trace but explicitly takes its four-dimensional limit before completing the spinor argument. Its quoted conclusion should not silently be promoted to an established finite-radius exceptional instanton theorem. The neutral-supercharge explanation survives algebraically at finite radius; its exact action on the regulated five-dimensional/UV-completed index is the same physical issue identified above.

## An alternative regularity criterion

There is also a purely Jacobi-form reduction of the remaining special-mass statement. Let

\[
A(\mathbf n)=\tfrac12\mathbf n^TC\mathbf n-\sum_i n_i,
\]

where \(C\) is the ADE Cartan matrix. The known modular anomaly restricted to \(m=\epsilon_-\), in the normalized variables \(z_\pm=\epsilon_\pm/(2\pi i)\), has index polynomial

\[
A(\mathbf n)(z_+^2-z_-^2).
\]

Suppose that the specialized genus is a weight-zero weak Jacobi form holomorphic in both elliptic variables, not merely meromorphic. If \(A\ne0\), one of the two one-variable indices is negative. Fixing the other variable gives a holomorphic section of a negative-degree line bundle on an elliptic curve, which must vanish. If \(A=0\), the function is elliptic and holomorphic in each variable and hence independent of both; its weight-zero modular dependence, with no cusp pole, is constant. Therefore this pole-cancellation hypothesis also proves that every specialized genus is constant in \(q\) and hence gives the denominator identity by the proposition.

The actual general genus is meromorphic: its prescribed denominator contains \(\prod_i\prod_{k=1}^{n_i}\theta_1(k\epsilon_1)\theta_1(k\epsilon_2)\), with normalization factors suppressed. Proving cancellation of these poles at \(m=\epsilon_-\) is consequently a sufficient analytic target. Modularity alone is insufficient, and dropping this holomorphy hypothesis would make the argument false.

As an algebraic consistency check, the Weyl denominator has support \(\mathbf n=\rho-w\rho\), with coefficient \((-1)^{\ell(w)}\). Each such charge obeys \(A(\mathbf n)=0\), since \(\|\rho-w\rho\|^2=2(\rho,\rho-w\rho)\) and \((\rho,\alpha_i)=1\). This explains the vanishing anomaly of every surviving constant and the endpoint \(2\rho\), without computing charges near that endpoint.

## Consequence and remaining task

Under the sectorwise special-mass Ward identities and the existing physical sphere-localization prescription, the exceptional index follows at all charges by the same root-product evaluation as for A/D. The earlier finite-charge extrapolation can then be replaced by a symmetry argument. The best next task is to establish one of two narrower statements for the physical exceptional genus: a regulator-compatible two-sided supersymmetry pairing, or complete cancellation of the equivariant poles at \(m=\epsilon_-\). The full refined exceptional elliptic genus is not required.

Even an exact exceptional index would provide only ordinary graded dimensions, using the parity lemma in [physical completeness](physical-completeness.md). The physical OPE embedding or reconstruction needed for the original ADE conjecture remains separate.
