# Stress mode route

Status: constructive route, 2026-11-15. The mixed binary Jacobi identity follows from ordinary supersymmetric descent and a configuration-space contour relation. It does not require an exceptional symmetry action as input. Identifying the closed stress-current bracket with the exceptional bracket is a separate input to the sufficient theorem below. The complete interacting conclusion is not claimed in this note alone.

## Question

Suppose the holomorphic cohomology of the stress multiplet supplies current classes \(J,\Psi,T\) with twisted charges \(D=3,7/2,4\). Can their regular spherical modes act as \(E(3|6)\) on every local cohomology class, once their binary stress-current bracket is known to close with the exceptional structure constants?

The answer is yes under the standard exact-QFT assumptions of supersymmetric Ward identities at distinct insertions, radial OPE factorization, and the state-operator correspondence. The reason is a mixed identity with an arbitrary third operator, rather than an assumption about higher current operations.

## Descent

Let \(Q=Q_{\mathrm{hol}}\). Choose three odd Poincaré generators \(G_i\) satisfying

\[
\{Q,G_i\}=\overline P_i,\qquad \{G_i,G_j\}=0.
\]

Such a choice uses the anti-holomorphic translations in the image of the minimal supercharge. For a \(Q\)-closed local operator \(A\), its descendants assemble into

\[
\mathcal A(z,\bar z)=\sum_{k=0}^{3}A^{(0,k)}(z,\bar z),
\qquad
A^{(0,k)}=\frac1{k!}\,d\bar z^{i_1}\cdots d\bar z^{i_k}
G_{i_1}\cdots G_{i_k}A,
\]

with signs chosen so that \(Q\mathcal A=\bar\partial\mathcal A\). The exact sign convention can equivalently be fixed by requiring \((Q-\bar\partial)\mathcal A=0\); none of the conclusions depends on this choice.

At separated insertions, supersymmetric Ward identities imply the same descent equation for ordered products of these superfields. This is the only symmetry input here: it uses the original Poincaré supercharges, not exceptional generators.

For a holomorphic polynomial \(f\), define the regular mode on cohomology by

\[
T_f(A)[B]
=\left[
\oint_{S^5_\epsilon} \frac{d^3z}{(2\pi i)^3}
f(z)\,A^{(0,2)}(z,\bar z)B(0)
\right].
\tag{1}
\]

The normalization can be absorbed into the currents. The cycle lies away from the insertion at zero. The integrand has form degree \((3,2)\), so it can be integrated over the real five-sphere. Holomorphic top degree ensures

\[
d\bigl(d^3z\,f(z)\mathcal A\bigr)
=\bar\partial\bigl(d^3z\,f(z)\mathcal A\bigr)
\]

up to the fixed exterior-sign convention: every holomorphic derivative wedges to zero. Descent therefore makes changes of the integration sphere \(Q\)-exact. It also shows that replacing \(A\) or \(B\) by a cohomologous representative changes (1) by a boundary. Thus (1) is a well-defined cohomological operation.

## Charge and locality

For a monomial \(f=z^\alpha\), the operation has charge

\[
D\bigl(T_{z^\alpha}(A)B\bigr)
=D_A+D_B-3-|\alpha|.
\tag{2}
\]

One way to see the shift is to assign the descent superfield the same total twisted charge as its zero-form component. The factors \(G_i\) and \(d\bar z^i\) compensate, while \(d^3z\) has charge \(-3\) and \(z^\alpha\) has charge \(-|\alpha|\). This also gives the expected physical checks: the constant modes of \(J,\Psi,T\) have charges \(0,1/2,1\), matching the residual R-symmetry, supertranslations, and translations.

The parity shift of a binary holomorphic secondary operation in complex dimension three is \(3-1=2\), hence even. Accordingly, its induced bracket has the ordinary Lie-superalgebra sign convention, without an additional parity reversal.

Since the physical \(D\)-spectrum is bounded below, (2) implies that for fixed homogeneous \(A,B\), only finitely many \(\alpha\) can contribute. Thus

\[
[A_\lambda B]
=\sum_{\alpha\geq0}\frac{\lambda^\alpha}{\alpha!}\,T_{z^\alpha}(A)B
\tag{3}
\]

is polynomial for fixed inputs. Together with the [physical charge bound](topology-reduction.md), this keeps the output inside the algebraic finite-energy state space. No formal product of infinitely many energy sectors is used.

## Mixed Jacobi identity

Take any three \(Q\)-closed local operators \(A,B,C\), with no condition that \(C\) is a current. Their two integrated relative positions lie in

\[
\operatorname{Conf}^{0}_{3}(\mathbb C^3)
=\{(z,w):z\neq0,\ w\neq0,\ z\neq w\}.
\]

On this configuration space, form the product of the three descent superfields and multiply it by

\[
d^3z\,d^3w\,e^{\lambda\cdot z+\mu\cdot w}.
\]

The resulting operator-valued form is de Rham closed modulo a \(Q\)-boundary, because it is holomorphic top degree in both relative variables and satisfies descent at separated insertions.

The three iterated binary operations are represented by the standard nested linking cycles of dimension ten: first surround the \(B,C\) collision and then that pair with \(A\); exchange the roles of \(A\) and \(B\); or first surround the \(A,B\) collision and then that pair with \(C\). Their oriented combination is the Arnold/Jacobi boundary relation in the configuration space of three points in \(\mathbb R^6\). A compact chain realizing this relation can be chosen entirely away from all three collision diagonals. Applying Stokes and descent gives a \(Q\)-exact Jacobiator.

For the collision channel set \(z=w+\xi\). The test function becomes

\[
e^{\lambda\cdot\xi+(\lambda+\mu)\cdot w},
\]

which supplies the usual shifted formal parameter. The result on cohomology is

\[
[A_\lambda[B_\mu C]]
-(-1)^{|A||B|}[B_\mu[A_\lambda C]]
=[[A_\lambda B]_{\lambda+\mu}C].
\tag{4}
\]

The exterior orientation signs and the descendant Koszul signs combine into the even-bracket super sign in (4). Equivalently, this is the usual holomorphic secondary-bracket sign with degree \(1-d=-2\).

The argument does not require crossing a collision diagonal, defining a simultaneous three-operator collision, or discarding a possible nontrivial higher bracket. Ordinary radially ordered products at separated insertions and their nested binary OPEs suffice. Higher operations may retain additional protected information; they do not change (4) on cohomology.

Extracting coefficients yields the regular-mode identity

\[
[T_{z^\alpha}(A),T_{z^\beta}(B)]
=\sum_{\gamma\leq\alpha}\binom{\alpha}{\gamma}
T_{z^{\alpha+\beta-\gamma}}
\bigl(T_{z^\gamma}(A)B\bigr).
\tag{5}
\]

Every sum in (5) is finite. This identity acts on an arbitrary physical cohomology class \([C]\), and is precisely the missing mixed Ward identity needed to turn closed current brackets into an action.

## Central contribution

For the identity operator,

\[
G_i\mathbf1=0\quad\Longrightarrow\quad
\mathbf1^{(0,2)}=0
\quad\Longrightarrow\quad T_f(\mathbf1)=0
\]

for every regular holomorphic polynomial \(f\). Consequently, any identity-valued term in the binary current bracket drops out of (5). For this regular-mode representation it is enough to identify the current bracket modulo the identity center. Proving the vanishing of every identity coefficient in the local binary bracket would be stronger than needed.

This observation concerns the regular modes in the question. It does not assert that the full punctured algebra or its higher central operations are trivial.

## Sufficient stress statement

The preceding derivation gives the following precise sufficient theorem.

Assume that the exact physical holomorphic stress-current classes \(J,\Psi,T\), with their holomorphic descendants, have binary secondary brackets equal modulo the identity to the standard current brackets whose regular modes are \(E(3|6)_{\mathrm{pol}}\). Assume that the constant, projective, and specified linear odd modes are normalized to the physical residual \(\mathfrak{osp}(6|2)\) Ward operators. Then assigning each polynomial exceptional mode its integral (1) is a parity-preserving Lie-superalgebra representation on the same exact physical cohomology.

Equation (5) proves the representation identity, including its action on arbitrary noncurrent operators. Equation (2) supplies finite-energy control. The topology reduction then supplies the unique smooth formal extension and vacuum invariance.

The remaining substantive step is therefore the identification of the **exact binary stress bracket**. The proposed route uses the stress-multiplet self-OPE selection rule and its low \(D\)-weight cutoff, followed by universal stress three-point normalization and comparison with the actual abelian stress-current realization. That step must establish closure of the relevant secondary coefficients, not merely closure of a convenient classical complex.

## Literature comparison

The binary contour construction has an explicit four-dimensional analogue in [Bomans–Garner–Williams–Wu, arXiv:2509.16737v1](https://arxiv.org/html/2509.16737v1), §2.2 and Appendix C. Their equation (C.10) states the cohomological binary Jacobi identity, while higher brackets obey additional identities. Their caution about nonperturbative definitions of general higher collision operations does not remove the separated-insertion contour argument above.

[Bomans–Wu, arXiv:2311.04304v2](https://arxiv.org/html/2311.04304v2), §2, gives the earlier current-mode formulation. Descriptions there of homotopical Jacobi should not be interpreted as a failure of the induced binary Lie identity on \(Q\)-cohomology.

The six-dimensional exceptional manuscript and [*Local superconformal algebras*](../input/arxiv-2410.08176v2/source/conformalsugra.tex) supply geometric current models and abelian realizations. The contour argument here isolates the weaker binary-action conclusion needed by #92, while leaving the exact interacting bracket identification explicit.
