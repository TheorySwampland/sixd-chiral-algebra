# Holomorphic-topological product

Status: derived here, 2026-11-15; not independently reviewed. Within the ordinary local-operator/OPE framework of the specified unitary SCFT, the common harmonic projection gives a direct comparison of the holomorphic-topological product with the leading R-charge part of the chiral normal product. An additional assumption about flatness of an Omega deformation is unnecessary for this comparison.

## Statement

Let $\mathcal H$ be the harmonic local-operator space for

$$
\Delta_{\mathrm H}=H-\mathcal L_1-2R=2\widehat L_0.
$$

The specified chiral charge $\mathbb Q_\chi$ and the Poincaré charge

$$
q=Q_{\mathbf1,3}+Q_{\mathbf2,4}
$$

both have this Hodge operator, as calculated in [poincare-tensor-map.md](poincare-tensor-map.md). Their local cohomologies therefore identify with $\mathcal H$. Write $V$ for the chiral vertex algebra and $A_{\mathrm{HT}}$ for the $q$-cohomology equipped with the local product defined by transverse topological separation.

Every harmonic representative is an R-symmetry highest weight. Decompose $\mathcal H=\bigoplus_{R\geq0}\mathcal H_R$ and set

$$
F_pV=\bigoplus_{R\leq p}\mathcal H_R.
$$

Then the identity on homogeneous harmonic representatives induces an isomorphism of supercommutative differential algebras

$$
\operatorname{gr}_F V\cong A_{\mathrm{HT}},
$$

where the multiplication on the left is induced by the chiral normal product and the derivation on both sides is $P_{12}=\partial_z$. In particular, for arbitrary homogeneous harmonic representatives $A,B$,

$$
\operatorname{pr}_{R_A+R_B}(A_{(-1)}B)=A\mathbin{*_{\mathrm{HT}}}B.
$$

This applies to harmonic representatives of derivative composites as well as to primitive half-BPS operators.

## Harmonic projection

Let $\Pi$ denote orthogonal projection onto $\mathcal H$. It kills exact states for either differential and gives their unique harmonic representatives. Since $\Delta_{\mathrm H}$ commutes with the R Cartan, $\Pi$ preserves R charge. It also commutes with $P_{12}$, whose changes of $H$ and $\mathcal L_1$ cancel in $\Delta_{\mathrm H}$.

Although $q$ need not have R charge zero, it is homogeneous in R charge. Thus its kernel and image are R-stable, and its cohomology has an R grading. The ordinary product of operators in the undeformed SCFT conserves R charge. Consequently the holomorphic-topological product of $A$ and $B$ has R charge exactly $R_A+R_B$.

When needed, all assertions involving a separated product can be interpreted coefficientwise: pair it with a fixed harmonic state $C$ in radial quantization. This avoids assuming that an infinite OPE sum is an ordinary finite local operator.

## Regularity of the untwisted product

The Poincaré charge commutes with translations. Ordinary translates $A(z,\bar z,y)$ are therefore $q$-closed whenever $A$ is, where $y\in\mathbb R^4$ denotes a transverse separation. Antiholomorphic and transverse translations are $q$-exact, whereas $P_{12}$ is the retained holomorphic translation.

For a harmonic test state $C$, consider the projected OPE coefficient

$$
F_C(z,\bar z,y)=\langle C|A(z,\bar z,y)B(0)|0\rangle.
$$

The Ward identity for $q$ implies that this coefficient is independent of $\bar z$ and $y$ away from collisions: $q$ annihilates $B|0\rangle$, while $\langle C|q=0$ because $q^\dagger C=0$. Differentiation in an exact direction inserts a $q$-exact operator.

At any fixed nonzero $y$, locality implies that $F_C$ is nonsingular near $z=0$ because the physical insertions remain separated. Its antiholomorphic derivative vanishes, so it is holomorphic there. Independence of $y$ then excludes a negative-power singularity in the same coefficient when the insertions lie in the chiral plane. Thus

$$
\Pi\big(A(z,\bar z,0)B(0)\big)
=\sum_{m\geq0}z^m C_m
$$

has no singular holomorphic terms. The constant term $C_0$ is precisely the transverse-factorization product: it can be evaluated at $z=0$, $y\neq0$, and is independent of the nonzero transverse separation. This is the usual reason an undeformed holomorphic-topological twist has a commutative local product rather than a singular meromorphic OPE. Bobev–Bomans–Gautason discuss the same regularity mechanism in the introduction to [arXiv:2010.02267v2](https://arxiv.org/html/2010.02267v2).

This argument uses separated-point Ward identities and locality. It does not assume a Lagrangian description, a tensor-branch effective action, or the conjectured W algebra.

## Leading R term

The chiral construction uses the twisted translate

$$
A_\chi(z,\bar z)
=e^{zP_{12}+\bar z P_{34}}e^{\bar z R^-}A
=\sum_{\ell\geq0}\frac{\bar z^\ell}{\ell!}
e^{zP_{12}+\bar zP_{34}}(R^-)^\ell A.
$$

The sum is finite on each R-symmetry representation. This is the twisted translation in supplied BRvR [Section 2](../input/arxiv-1404.1079v2/source/sections/S2_chiral_symmetry.tex), equations labelled `eq:twisted_translation` and `eq:twisted_sl2_definition`.

Multiply by $B(0)$. The term with $\ell$ lowering operators has R charge $R_A+R_B-\ell$ before harmonic projection and the same charge afterward, because ordinary OPEs conserve R and $\Pi$ preserves it. Hence

$$
\operatorname{pr}_{R_A+R_B}\Pi\big(A_\chi(z,\bar z)B(0)\big)
=\Pi\big(A(z,\bar z)B(0)\big).
$$

There is no possible contribution with greater R charge. The left side is the top-R component of the chiral OPE; the right side is the regular holomorphic-topological OPE analyzed above. Taking the coefficient of $z^0$ proves

$$
\operatorname{pr}_{R_A+R_B}(A_{(-1)}B)=C_0=A\mathbin{*_{\mathrm{HT}}}B.
$$

Taking negative powers shows additionally that every singular chiral OPE coefficient has strictly smaller R charge than $R_A+R_B$.

## Filtration and derivative

The preceding calculation proves the good-filtration properties directly:

$$
A_{(n)}B\in
\begin{cases}
F_{R_A+R_B}V,&n<0,\\
F_{R_A+R_B-1}V,&n\geq0,
\end{cases}
$$

where the second line uses integral R charges of six-dimensional harmonic representatives. The normal product therefore induces a supercommutative associative multiplication on the associated graded. The harmonic decomposition identifies its vector space with $A_{\mathrm{HT}}$, and the leading-R calculation identifies its multiplication.

Holomorphic translation preserves R and commutes with the common harmonic projection, so both constructions give the same $\partial_z$. Applying the equality repeatedly proves the claim for all finite normal products of derivatives, with no assumption that the primitive operators already strongly generate.

At fixed holomorphic weight $h$, the filtration is bounded: a harmonic highest-weight state has $h=R+h_1$ with $h_1\geq0$, so $0\leq R\leq h$. Thus taking a highest-R component of a finite relation is well defined.

## Scope

This establishes the multiplication comparison within the physical SCFT axioms already used to define the problem: radial Hilbert space, positive Hodge decomposition, convergent separated-point OPE coefficients, and supersymmetry Ward identities. It does not construct the tensor-branch matching map. That separate operation must still carry this particular $q$-cohomological product into the completed tensor EFT and preserve exact relations. The result removes one of the two explicit missing operations listed in [poincare-tensor-map.md](poincare-tensor-map.md), without making a claim about the other.
