# Cubic normalization and the physical universal parameter

The physical Cartan-gradient comparison gives a more concrete parameter-selection target than general classification of free truncations. Let \(P_3\) be the cubic half-BPS operator whose vacuum function is the power sum \(p_3\), in the Cartan kinetic normalization used in the [secondary OPE comparison](secondary-ope-comparison.md). Write

\[
n_3=(P_3)_{(5)}P_3.
\]

Then the actual universal parameter is

\[
\boxed{\lambda_*=\frac{3c_N}{2Nn_3}.}
\]

Consequently principal-parameter selection is equivalent to the physical normalization identity

\[
\boxed{
n_3=\frac{6c_N(N-2)(N+1)^2}{N}.
}
\]

The identity for \(\lambda_*\) is derived below from the scalar second-pole comparison and a single universal seed. The boxed value for \(n_3\), originally isolated here as a target, now follows from [the all-rank Newton/Ward obstruction](a-principal-parameter.md). The direct physical branch-matching route remains distinct. This note is dated 2026-11-15; its new deductions await independent review and retain the physical inputs in the linked PBW and secondary-OPE notes.

## Scalar metric calculation

Use traceless Cartan coordinates \(x_1,\ldots,x_N\), and set

\[
p_s=\sum_{u=1}^{N}x_u^s,
\qquad
g(p_i,p_j)=\nabla p_i\cdot\nabla p_j
=ij\left(p_{i+j-2}-\frac{p_{i-1}p_{j-1}}N\right).
\]

For the Virasoro field, the Ward identity \(L_{(1)}P_s=sP_s\) fixes its vacuum function to \(f_2=p_2/2\). Normalize the universal cubic field by \(W^3_{(5)}W^3=c_N/3\), and write its highest-R vacuum function as \(f_3=a p_3\). Its primitive coefficient \(a\) is nonzero.

The recursive universal fields have highest-R scalar functions \(f_{j+1}=g(f_3,f_j)\). The first relevant terms are

\[
\begin{aligned}
f_4&=9a^2\left(p_4-\frac{p_2^2}{N}\right),\\
f_5&=108a^3\left(p_5-\frac{2p_2p_3}{N}\right),\\
f_6&=a^4\left(
1620p_6-\frac{3564}{N}p_2p_4-\frac{1296}{N}p_3^2
+\frac{1944}{N^2}p_2^3
\right).
\end{aligned}
\]

The second pole in the universal \(W^4W^4\) OPE, [Linshaw, Appendix A, equation (A.3)](https://arxiv.org/html/1710.02275v5#A1), has highest-R component

\[
g(f_4,f_4)
=\frac45 f_6+\frac{64\lambda_*}{5}f_2f_4
-\frac{288\lambda_*}{5}f_3^2.
\]

Every other term in that pole contains derivatives and has R degree below six. Although \(W^4\) itself need not be a pure half-BPS lift, its lower-R pieces cannot contribute to this R-six component. Thus the established scalar comparison applies without assuming a full hydrodynamic Poisson-vertex bracket.

Direct differentiation gives

\[
g(f_4,f_4)-\frac45f_6
=\frac{1296a^4}{5N}
\left(p_2p_4-p_3^2-\frac{p_2^3}{N}\right),
\]

while

\[
\frac{64\lambda_*}{5}f_2f_4
-\frac{288\lambda_*}{5}f_3^2
=\frac{288\lambda_*a^2}{5}
\left(p_2p_4-p_3^2-\frac{p_2^3}{N}\right).
\]

For \(N\geq4\), the common polynomial is nonzero in the Casimir ring, so

\[
\boxed{\lambda_*=\frac{9a^2}{2N}.}
\]

The calculation also works at \(N=3\), where \(p_4=p_2^2/2\) and the common polynomial becomes \(p_2^3/6-p_3^2\), again nonzero. The present general-rank application only needs \(N\geq7\).

This is stronger than a statement about arbitrary freely generated algebras: it uses the physical Cartan metric and the physical identification of each highest-R Casimir symbol. It does not yet fix \(a\). The coefficient \(c_N\) appears only in lower-R pieces of the displayed universal seed.

## Physical normalization

The physical degree-three half-BPS space is one-dimensional. Since \(P_3\) and the normalized \(W^3\) are primaries, they obey \(W^3=aP_3\), and hence

\[
a^2n_3=\frac{c_N}{3}.
\]

Combining this with the metric identity proves \(\lambda_*=3c_N/(2Nn_3)\).

The normalization of \(P_3\) is fixed by its vacuum function and the Cartan kinetic metric. Thus \(n_3\) is a meaningful physical datum; rescaling the cubic operator does not remove this condition. The tensor-branch linking response determines gradient contractions of vacuum functions, but does not by itself identify that response with the ultraviolet cubic two-point coefficient. The [subsequent partial-branch calculation](cubic-branch-recursion.md) obtains the required norm recursively if a specified improved stress/cubic matching preserves the physical pairings; that physical comparison remains unproved. The [Dunkl/Fischer scalar ansatz](dunkl-normalization.md) fails after its parameter is fixed by the stress norm.

The principal parameter from the [universal reduction](free-a-identification.md) is \(1/[4(N-2)(N+1)^2]\). Substitution gives the target in the opening paragraph. There is a useful exact comparison with the free Cartan theory:

\[
n_3^{\mathrm{free}}=\frac{6(N-1)(N-2)}N,
\qquad
c_N=(N-1)(2N+1)^2,
\]

so the required interacting norm is

\[
n_3=n_3^{\mathrm{free}}\bigl[(N+1)(2N+1)\bigr]^2.
\]

The free expression follows by three Wick contractions of the traceless Gaussian power sum: for \(\Pi_{ab}=\delta_{ab}-1/N\), one has \(n_3^{\mathrm{free}}=6\sum_{a,b}\Pi_{ab}^3\). This comparison exhibits the precise enhancement that a protected normalization argument would need to derive; replacing the ultraviolet norm by its free infrared value would give the wrong answer.

If the chosen real power-sum normalization has positive chiral two-point coefficient \(n_3\), the same formula gives \(\lambda_*>0\). This is a conditional sign consequence; the full relation between the physical Hermitian pairing, the chosen real Cartan coordinate, and the chiral bilinear pairing must be retained when using it. In particular it would exclude Linshaw's known negative-rank curve \(\lambda=-1/16\), without a character computation.

## Prescribed first truncation

There is a second consequence independent of fixing \(n_3\). The [first-relation theorem](free-a-identification.md) gives a unique monic kernel vector at weight \(N+1\). Its highest-R symbol is not arbitrary: it is the Newton relation for \(N\) traceless Cartan eigenvalues, written in the recursive functions \(f_2,\ldots,f_N\).

Let \(e_j\) be the elementary symmetric polynomials, with \(e_1=p_1=0\). Then

\[
p_{N+1}
=\sum_{j=2}^{N-1}(-1)^{j+1}e_jp_{N+1-j},
\qquad
ke_k=\sum_{j=1}^{k}(-1)^{j-1}e_{k-j}p_j.
\]

Substitute this into \(f_{N+1}=g(f_3,f_N)\), and use the triangular inverse from \(p_2,\ldots,p_N\) to \(f_2,\ldots,f_N\). This determines a polynomial \(F_{N+1}^{\mathrm{top}}\) with

\[
\sigma_R(S)=f_{N+1}-F_{N+1}^{\mathrm{top}}(f_2,\ldots,f_N).
\]

For \(j\geq2\), \(f_j\) is homogeneous of degree \(j-2\) in \(a\). A term with \(k\) generator factors in this relation therefore has coefficient proportional to

\[
a^{2k-2}
=\left(\frac{2N\lambda_*}{9}\right)^{k-1}.
\]

The entire prescribed symbol is polynomial in \(\lambda_*\), with no square-root choice and no \(c_N\) dependence. Any correction to its lift in the universal algebra must contain derivatives. The parity \(W^j\mapsto(-1)^jW^j\) makes their total derivative count even, so corrections begin at two derivatives.

This gives a narrower mathematical target than classification of all truncation curves: determine whether the prescribed Cartan Newton relation admits a quantum singular lift at \((c_N,\lambda_*)\). The principal specialization supplies one such lift. The subsequent [primitive Ward obstruction](a-principal-parameter.md) proves that its parameter is the only possible one, without solving every derivative coefficient of the lift.

For \(N=8\), the first relation has weight nine. In the universal recursive basis, its required derivative-free part is

\[
\begin{aligned}
W^9={}&464\lambda_*:LW^7:
+4680\lambda_*:W^3W^6:
+7896\lambda_*:W^4W^5:\\
&-62464\lambda_*^2:L^2W^5:
-850944\lambda_*^2:LW^3W^4:
-714240\lambda_*^2:(W^3)^3:\\
&+2359296\lambda_*^3:L^3W^3:
+\text{terms containing at least two derivatives}.
\end{aligned}
\]

Fix an ordering and bracketing for these normal products; changing it affects only the derivative correction. The displayed polynomial is a concrete starting ansatz for a weight-nine singular-lift calculation.

## Alternative cohomological target

A deformation-theoretic route can be stated precisely without assuming a classification of truncation curves. [Butson–Nair, arXiv:2606.27341v1, Corollary 7.32](https://arxiv.org/html/2606.27341v1#S7) proves that, when the negative graded coisson \(H^1\) is concentrated in one degree and a graded chiral quantization exists, its quantization stack is a torsor for that remaining cohomology group. Corollary 5.45 identifies coisson cohomology with variational Poisson cohomology when the underlying differential algebra is very smooth, including differential polynomial algebras.

Here the prospective input is the global Cartan hydrodynamic Poisson vertex algebra on

\[
A=\mathbb C[p_s,\partial p_s,\partial^2p_s,\ldots\mid 2\leq s\leq N].
\]

Its metric is the \(g(p_i,p_j)\) above. In the flat Cartan realization its simple-pole coefficient is

\[
B_{ij}
=ij\left(
\frac{i-1}{i+j-2}\,\partial p_{i+j-2}
-\frac{p_{j-1}}N\,\partial p_{i-1}
\right).
\]

The full first-order bracket is \(g(p_i,p_j)\lambda+B_{ij}\), with higher power sums eliminated by Newton identities. Establishing that this is the complete leading-R bracket requires the usual filtered-PVA construction and identification of the simple pole; the scalar second-pole argument used earlier does not by itself assert this additional step.

After making that bridge, a sufficient new computation would be that the conformal-equivariant, negative-R part of coisson \(H^1(A)\) is one-dimensional in a single degree, with the central-charge direction of the principal family spanning it. The physical PBW quantization and the principal quantization would then have the same parameter at fixed central charge. One must also match the graded Rees convention and pass from formal quantizations to the weightwise finite filtered algebra.

No such global cohomology computation has been supplied here. Passing to the regular Cartan locus alone is insufficient because the metric degenerates on the Weyl discriminant, and the global polynomial deformation problem can retain classes lost after localization. The source's symplectic de Rham theorem does not remove this issue: its induced bracket on jets of a symplectic variety is not this hydrodynamic bracket.

## Reproducible calculation and finite limit

[a-newton-symbol.py](a-newton-symbol.py) verifies the seed residual symbolically and computes the prescribed first symbol for any chosen \(N\):

~~~sh
uv run research/sixd-ade-chiral-algebra/work/a-newton-symbol.py 8
~~~

The \(N=8\) execution gives a zero residual after \(\lambda=9a^2/(2N)\) and the displayed seven-term polynomial. No quantum singular-lift calculation is claimed.

The inspected determinant table in [Procházka, arXiv:1411.7697, §4.2](https://arxiv.org/html/1411.7697#S4.SS2) stops at weight eight. Its equation (195) has a \(q^9\) coefficient for a normalization-prefactor generating function, not a weight-nine determinant. Thus that source does not by itself exhaust the possible first-null curves needed for an \(A_7\) extension.
