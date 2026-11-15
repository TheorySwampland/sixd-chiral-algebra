# Secondary OPE comparison

Status: derived here, 2026-11-15; independent review pending. The first mode of the five-sphere descendant operation determines the maximal-R component of the second-order pole between half-BPS images. The comparison follows from uniqueness of half-BPS superconformal three-point structures and can be calibrated in one free tensor theory. For type A, it gives a nonvanishing chain of primitive couplings and, once physical strong generation is available, weak generation by the stress tensor and the degree-three field.

## Three-point structure

Let $A_i,B_j,C_k$ be half-BPS scalar primaries of R degrees $i,j,k$, with $k=i+j-2$. Allow arbitrary multiplicities of each representation; the argument is linear in their operator labels. Write $Y_a$ for null $SO(5)$ polarizations. Up to its theory-dependent coefficient, the bottom-component three-point function is

$$
\frac{(Y_1\!\cdot\!Y_2)
(Y_1\!\cdot\!Y_3)^{i-1}
(Y_2\!\cdot\!Y_3)^{j-1}}
{(x_{12}^2)^2(x_{13}^2)^{2(i-1)}(x_{23}^2)^{2(j-1)}}.
$$

Eden–Ferrara–Sokatchev, [*$(2,0)$ Superconformal OPEs in $D=6$, Selection Rules and Non-renormalization Theorems*, hep-th/0107084v2](https://arxiv.org/html/hep-th/0107084), Section 3, equations (33)–(48), establish that the full supercorrelator with two half-BPS insertions is determined by its bottom component: there are no independent nilpotent three-point invariants. Their R-symmetry Dynkin-label convention differs from BRvR, but the symmetric traceless representations considered here are the same.

Both of the following are therefore linear functionals of the same single superconformal tensor structure:

* Pair the five-sphere operation $\delta_{A_i,1}B_j$ with the radial conjugate of $C_k$.
* Twist the three scalar insertions and extract the coefficient pairing $C_k$ with the $z^{-2}$ term in the chiral OPE $A_i(z)B_j(0)$.

The ratio between these two functionals is representation-theoretic. It is independent of the SCFT and of the particular operator labels within repeated representations. The issue is whether the ratio vanishes and whether it depends on $i,j$.

For the chiral functional, the standard polarization twist obeys $Y_a\cdot Y_b=\bar z_{ab}^{,2}$, up to a fixed convention. The factor involving points 1 and 2 then becomes $\bar z_{12}^2/(z_{12}\bar z_{12})^2=z_{12}^{-2}$. Thus the second functional extracts the expected one-contraction channel without a zero kinematic factor. The supplied BRvR [Section 4.2](../input/arxiv-1404.1079v2/source/sections/S42_large_n.tex) describes this relation between half-BPS and chiral three-point coefficients independently of its subsequent large-rank application.

## Free calibration

Use a single free tensor multiplet, with highest scalar $\phi_+$, and choose

$$
A_i=\phi_+^i,\qquad B_j=\phi_+^j,\qquad C_k=\phi_+^k.
$$

These are half-BPS superconformal primaries for every positive degree. Under the chiral twist they map to $:J^i:$, $:J^j:$ and $:J^k:$, with $J(z)J(0)\sim z^{-2}$. The part of the second-order pole with R degree $k=i+j-2$ comes from exactly one Wick contraction:

$$
\operatorname{pr}_{R=k}\big((:J^i:)_{(1)}:J^j:\big)=ij:J^k:.
$$

Terms with more contractions have smaller R degree. Taylor expansions of an uncontracted field cannot contribute to this maximal-R second-order pole.

The free five-sphere operation has been calculated in [holomorphic-source-construction.md](holomorphic-source-construction.md). With its common normalization $\kappa\neq0$, its first mode on the same scalar polynomials is

$$
\delta_{\phi_+^i,1}(\phi_+^j)=\kappa\,ij\phi_+^k.
$$

This follows either by the single contracted free multiplet in the descendant correlator, or by the free response $\kappa\,\partial f\,\partial g$. All normalizations of the three external composite operators cancel from the ratio. Thus the universal ratio is the same nonzero $\kappa$ for all $i,j$ in this one-contraction channel.

## Operator equality

Let $w_i,w_j$ now be any physical half-BPS images. The link output $\delta_{w_i,1}w_j$ has R degree and holomorphic weight both equal to $k=i+j-2$. It is therefore a half-BPS scalar class. The maximal-R part of $w_i{}_{(1)}w_j$ has the same property.

Pair the two classes with every degree-$k$ half-BPS state. Three-point uniqueness and the free calibration give the same pairing after the factor $\kappa$ is removed. Positivity and null removal make the physical pairing on this space nondegenerate. Hence

$$
\boxed{\quad
\operatorname{pr}_{R=i+j-2}\big(w_i{}_{(1)}w_j\big)
=\kappa^{-1}\delta_{w_i,1}w_j.
\quad}
$$

This is a comparison of one specified component of two operations. It does not require an equality of their full Poisson vertex structures, does not assume the target W algebra, and does not confuse a three-point coefficient with a full OPE determination.

Combining with the previously derived constant-vacuum response gives

$$
\varepsilon_a\!\left(
\operatorname{pr}_{R=i+j-2}(w_i{}_{(1)}w_j)
\right)
=\nabla f_i(a)\cdot\nabla f_j(a).
$$

Whenever the physical half-BPS ring is identified with the Casimir polynomial ring, this fixes the whole maximal-R pole-two component as a polynomial in physical half-BPS operators. In particular, after the type-A PBW lower bound and exact character have established strong generation, that ring identification follows as well: the states with $R=h$ are precisely the derivative-free Casimir monomials. No independent assumption excluding extra half-BPS states is then necessary.

## Type-A primitive chain

For $A_{N-1}$, use coordinates $x_1,\ldots,x_N$ with $\sum_a x_a=0$ and the induced Euclidean Cartan metric. Choose homogeneous Casimir generators

$$
p_s=\sum_{a=1}^{N}x_a^s,\qquad s=2,\ldots,N.
$$

The tangential gradient is

$$
(\nabla p_s)_a=s\left(x_a^{s-1}-\frac{p_{s-1}}{N}\right),
$$

so

$$
\nabla p_i\cdot\nabla p_j
=ij\left(p_{i+j-2}-\frac{p_{i-1}p_{j-1}}{N}\right).
$$

Take the physical generators $w_s$ with these vacuum functions. The comparison yields

$$
\operatorname{pr}_{R=s+1}(w_3{}_{(1)}w_s)
\longleftrightarrow
3s\left(p_{s+1}-\frac{p_2p_{s-1}}{N}\right).
$$

For $3\leq s\leq N-1$, its image in the indecomposable quotient of the half-BPS ring is

$$
3s[p_{s+1}]\neq0.
$$

This is the desired nonzero primitive coupling. It is insensitive to adding lower-degree products to $w_s$: the gradient operation obeys Leibniz, and acting with $p_3$ on a decomposable polynomial of degree $s$ remains decomposable of degree $s+1$. Virasoro-primary redefinitions by derivative composites have smaller R degree and likewise cannot change the maximal-R primitive coefficient.

The numerical $3s$ refers to the chosen power-sum normalization. Normalized primary-basis OPE constants include the corresponding two-point normalization factors; the invariant conclusion is nonvanishing.

## Weak generation

Assume the type-A physical strong-generation result by $w_2,\ldots,w_N$ obtained from the PBW and character arguments. The degree-two field is the stress tensor up to normalization. Begin with the vertex subalgebra generated by $T$ and $w_3$.

Suppose inductively that it contains $w_2,\ldots,w_s$. The element $w_3{}_{(1)}w_s$ has weight $s+1$. Its PBW expansion contains $w_{s+1}$ with nonzero coefficient, by the primitive-chain calculation. Every other PBW monomial at that weight uses only generators of degree at most $s$ and their derivatives. Subtracting these known terms and dividing by the nonzero coefficient puts $w_{s+1}$ in the same vertex subalgebra.

Therefore, for $N\geq3$,

$$
V_{A_{N-1}}=\langle T,w_3\rangle_{\mathrm{vertex}}.
$$

Here “vertex generation” includes singular OPE products. It is weaker than strong generation by just $T,w_3$, which would incorrectly omit the independent higher-spin generators. The statement supplies the input needed to compare the physical algebra to universal two-parameter $\mathcal W(c,\lambda)$ constructions. It does not by itself select the principal truncation parameter or determine all higher OPE coefficients.
