# Holomorphic source construction

Status: new physical derivation, 2026-11-15; independent review pending. A contour source built from four supersymmetry descendants bypasses the need to realize nonconstant tensor profiles as quantum boundary conditions. Its action is defined in the exact ultraviolet theory, while its constant-vacuum response reduces to a free-tensor calculation at large contour radius. The proposed conclusion uses the ordinary supersymmetry descent/factorization framework and the standard regular tensor-branch effective theory; neither a full ultraviolet-to-infrared ring map nor a construction of the six-dimensional theory is assumed.

## Source boundary

Let $A=A_{\mathrm{HT}}$ be the physical local cohomology for

$$
q=Q_{\mathbf1,3}+Q_{\mathbf2,4}.
$$

Its multiplication has already been identified with $\operatorname{gr}_R V$ in [holomorphic-topological-product.md](holomorphic-topological-product.md). The present argument only needs derivations of this commutative algebra. It does not require proving that a secondary bracket equals the R-degree-two part of the vertex-algebra bracket.

Write $z$ for the retained holomorphic coordinate, $y\in\mathbb R^4$ for the transverse coordinates, and

$$
d_{\mathrm{HT}}=d\bar z\,\partial_{\bar z}+\sum_{a=1}^4dy^a\,\partial_{y^a}.
$$

Choose the five Poincaré homotopies $G_\mu$ for these exact translations. They can be chosen among $Q_{\mathbf3,b}$ and $Q_{\mathbf4,b}$; their mutual anticommutators vanish because $\Omega_{33}=\Omega_{34}=\Omega_{44}=0$. Each lowers the R charge by $1/2$. Thus ordinary supersymmetry descent gives forms $O^{(k)}$ obeying

$$
qO^{(k)}=-d_{\mathrm{HT}}O^{(k-1)}
$$

for closed $O$, with the harmless sign fixed by the descent convention. This construction uses global Poincaré generators and applies to local operators without a Lagrangian.

The relevant link is a five-sphere around the target insertion in the full six-dimensional space, not a transverse three-sphere times a holomorphic circle. Define

$$
\delta_{O,n}(B)=\mathcal N
\left[\int_{S^5_\rho}z^n\,dz\wedge O^{(4)}(x)B(0)\right]_q,
\qquad n\geq0.
$$

There are four descendants and five form degrees after including $dz$. Consequently this is an even operation lowering the total R charge by two. The descent identity implies $q$-closure of the integral: $dz\wedge d_{\mathrm{HT}}$ is the full exterior differential after wedging with $dz$. The same observation makes deformations of the linking sphere exact. An exact input gives an exact output.

Locality and the OPE identify the linking integral with a local cohomology class. The construction is a probe operation on the vacuum local algebra, not the addition of a defect sector to that algebra. The general holomorphic-topological descent framework and its local operations are described in [Gaiotto–Kulp–Wu, arXiv:2403.13049](https://arxiv.org/abs/2403.13049), Sections 1.1, 3.1, and 4.2; their binary operation shifts total cohomological degree by $1-H-T=-4$ for $(H,T)=(1,4)$, consistently with the four-descendant construction here.

## Derivation identity

To apply the source to the HT product $BC$, represent $B$ and $C$ at distinct transverse positions with the same holomorphic coordinate. A linking sphere enclosing both is homologous to the union of two small linking spheres, one around each insertion. Its integral therefore splits into

$$
\delta_{O,n}(BC)=\delta_{O,n}(B)C+B\delta_{O,n}(C).
$$

This is the usual contour proof of the secondary-operation Leibniz rule. Since the four-descendant operation is even, there is no additional parity sign in this formula. It follows that every $\delta_{O,n}$ is an actual derivation of the physical HT ring. Jacobi identities for a full Poisson vertex algebra are not needed for the source argument.

Translation of the target and integration by parts in the holomorphic coordinate give

$$
[\delta_{O,n},D]=n\delta_{O,n-1},\qquad D=\partial_z,
$$

with $\delta_{O,-1}=0$. The contour-movement terms are exact. Equivalently, the generating bracket $\sum_n\lambda^n\delta_{O,n}/n!$ has the usual translation sesquilinearity.

## Constant-vacuum character

Choose an ordinary supersymmetric vacuum on the regular tensor branch, with Cartan value $a$. It preserves all Poincaré supercharges, including $q$ and the descent homotopies. Vacuum expectation therefore descends to a functional

$$
\varepsilon_a:A\longrightarrow\mathbb C.
$$

The transverse Ward identity makes an HT product independent of the transverse separation; clustering in this fixed vacuum then implies

$$
\varepsilon_a(BC)=\varepsilon_a(B)\varepsilon_a(C),\qquad
\varepsilon_a(DB)=0.
$$

No nonconstant background or new boundary condition is involved here. The supplied half-BPS assignment gives $\varepsilon_a(w_i)=f_i(a)$.

## Free link residue

The nonzero free-tensor normalization can be seen directly. Let

$$
s=|z|^2+|y|^2,\qquad \operatorname{vol}_4=dy^1\wedge\cdots\wedge dy^4,
\qquad Y=\sum_a y^a\partial_{y^a}.
$$

The four-form

$$
\omega_4=
\frac{\bar z\,\operatorname{vol}_4-\frac12d\bar z\wedge\iota_Y\operatorname{vol}_4}{s^3}
$$

obeys $d_{\mathrm{HT}}\omega_4=0$ away from the origin. Its residue is nonzero. On a sphere, $dz\wedge\omega_4$ is a nonzero constant multiple of the standard angular volume five-form, so

$$
\int_{S^5}dz\wedge\omega_4\neq0.
$$

For a free highest-weight tensor scalar $\phi_+$, the four transverse descent charges may be taken proportional to

$$
Q_{\mathbf3,1},\ Q_{\mathbf3,2},\ Q_{\mathbf4,1},\ Q_{\mathbf4,2}.
$$

Their product sends $\phi_+$ to a nonzero multiple of $\partial_z^2\phi_-$. Nonvanishing follows without an Omega deformation: at complex null momentum with only $p_{12}\neq0$, the four positive-R supercharges have a nondegenerate Clifford pairing with these four negative-R charges. The positive-R charges annihilate $\phi_+$. If the product of the four negative-R charges vanished, applying their four positive-R partners would give a nonzero multiple of $p_{12}^4\phi_+=0$, a contradiction. Quantum numbers and the free tensor field content identify the resulting top state with $p_{12}^2\phi_-$.

Since $\langle\phi_-(x)\phi_+(0)\rangle\propto s^{-2}$, the four-descendant two-point form is consequently proportional, up to exact forms and a nonzero normalization, to $\partial_z\omega_4$. The transverse four-form component agrees explicitly:

$$
\partial_z^2s^{-2}=6\bar z^2s^{-4},
\qquad
\partial_z\omega_4\big|_{dy^1\wedge\cdots\wedge dy^4}
=-3\bar z^2s^{-4}\operatorname{vol}_4.
$$

Integration by parts on the closed link gives

$$
\int_{S^5}z\,dz\wedge\partial_z\omega_4
=-\int_{S^5}dz\wedge\omega_4\neq0.
$$

Thus, after a common source normalization, the free response has the form

$$
\delta_{\phi^a,1}(\phi^b)=\kappa\delta^{ab},\qquad\kappa\neq0.
$$

Its generating bracket is proportional to $\lambda$. The precise nonzero value of $\kappa$ does not affect the independence argument.

## Large-radius response

Define the primitive response matrix in the exact theory by

$$
g_{ij}(a)=\varepsilon_a\big(\delta_{w_i,1}w_j\big).
$$

The linking radius can be increased without changing this number, by the descent Ward identity in the ordinary supersymmetric vacuum. On a regular tensor branch, the long-distance theory consists of $r$ free tensors with higher-derivative irrelevant interactions. This standard description, including the flat two-derivative moduli metric, is developed in [Córdova–Dumitrescu–Yin, arXiv:1505.03850](https://arxiv.org/abs/1505.03850). It is the physical input used in taking the large-radius limit.

For an individual primitive insertion, the zero-momentum scalar matching is fixed by its vacuum function:

$$
w_i=f_i(a)+\partial_af_i(a)\,\delta\phi_+^a+
\text{higher fluctuation terms and derivative terms}.
$$

The linear coefficient is the response of the vacuum expectation value to a constant massless scalar displacement. Supersymmetry fixes the corresponding descendant coupling. This is matching of an individual protected operator at zero momentum, rather than the unproved multiplicative matching of arbitrary derivative composites considered in earlier routes.

The large link with kernel $z$ has measure scaling $L^6$. One massless scalar contraction scales $L^{-4}$; four supercharge descendants raise its dimension by two, giving $L^{-6}$. Therefore the single-contraction contribution survives and equals the free residue times the two linear scalar couplings. A term with $k\geq2$ massless contractions scales at least as $L^{-4k-2}$ and vanishes after multiplication by $L^6$. Extra derivatives in operator matching or irrelevant interactions give additional suppression; logarithms multiplying positive inverse powers do not change this limit. The descendant expectation value itself vanishes by preserved supersymmetry, so there is no disconnected contribution. Local contact terms at the central insertion do not lie on the large linking sphere.

Radius independence therefore yields

$$
g_{ij}(a)=\kappa\sum_{b=1}^{r}\partial_b f_i(a)\,\partial_b f_j(a).
$$

At a regular point, the Chevalley Jacobian $J=(\partial_b f_i)$ is invertible. Hence

$$
\det g(a)=\kappa^r(\det J(a))^2\neq0.
$$

For primitive scalar inputs, the link output with kernel $z^n$ has plane spin $1-n$. Harmonic local operators have nonnegative plane spin, so $n>1$ gives no harmonic output; $n=0$ has spin one and its expectation in a Lorentz-invariant vacuum vanishes. Consequently

$$
\varepsilon_a(\delta_{w_i,n}w_j)=\delta_{n,1}g_{ij}(a).
$$

## Formal source functional

Because the link modes are exact quantum derivations of $A$, the expression

$$
\mathcal E_{a,t}=
\varepsilon_a\circ
\exp\left(\sum_{i,m=0}^{M}t_{i,m}\delta_{w_i,m+1}\right)
$$

is a well-defined formal character of $A$ for any finite $M$. Its expansion is interpreted coefficientwise in the source variables. It automatically annihilates exact operators, is multiplicative, and starts at the ordinary constant vacuum. It is not obtained by substituting a classical profile into quantum operators.

Repeated use of the translation commutator gives

$$
\left.\frac{\partial}{\partial t_{i,m}}
\mathcal E_{a,t}(D^k w_j)\right|_{t=0}
=\delta_{m,k}(k+1)!\,g_{ij}(a).
$$

The finite-jet Jacobian is therefore block diagonal and invertible. The formal inverse function theorem shows that the images of any finite set of Casimir jets are algebraically independent. Thus a polynomial relation among those jets in $A$ is impossible. The parent exploration records this abstract Hamiltonian-jet implication separately.

Combined with the previously derived product comparison, this gives physical independence of all normally ordered derivative monomials under the stated inputs. The [global index derivation](exceptional-global-index.md) supplies the matching upper bound across ADE on the physical-block factorization framework, proving strong generation. Higher-spin quantum OPE identification remains separate.

## Earlier source attempt

For completeness, ordinary state-operator methods do give exact $q$-closed linear probes: $X\mapsto\langle C|X|B\rangle$ with $qB=q^\dagger C=0$. Taking $C$ and $B$ to be harmonic projections of half-BPS source states requires no new ultraviolet boundary condition. However these functionals need not cluster or be multiplicative. Even in the free tensor theory, the bra $\langle0|+u\langle\phi_+^2|$ with vacuum ket gives zero on $\phi_+$ and a nonzero value on $\phi_+^2$. Thus Ward identities alone do not provide arbitrary-jet characters. The descendant-source construction avoids that obstruction by exponentiating derivations of a known constant-vacuum character.

## Review point

The conclusion is strongest when the link operation is defined directly by physical supersymmetry descent and its large-radius limit is evaluated using the exact regular tensor-branch low-energy description. The critical physical points to review are the local identification of the five-sphere link operation, the nonzero free descendant residue, and the exclusion of unsuppressed large-radius contributions beyond the linear massless tensor exchange. No claim here relies on an unproved equality between the secondary operation and a particular vertex-algebra Poisson bracket.
