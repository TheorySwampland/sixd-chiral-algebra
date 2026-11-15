# Free tensor construction

Status: constructive extension argument, 2026-11-15. Conditional only on the standard cited exceptional action for the free tensor and its usual unitary residual representation. The construction below supplies all good scalar A and p-zero C residual modules. The bilinear primary formula is derived here; no character equality or conjectural interacting spectrum is used. Result awaiting independent review.

## Input

Let \(T\) be the linear holomorphic cohomology of one free \((2,0)\) tensor multiplet. Its compact top is

\[
F(0,0;1;-1),\qquad D=\frac32,
\]

in the Kac–Rudakov convention \(D=-3Y/2\). We use the known abelian exceptional realization discussed in the problem's references. If that realization is formulated on the full free local-operator module rather than its linear subspace, the [semisimple filtration](algebra-extension.md#semisimple-reduction) extracts an exceptional extension of the same residual irreducible \(T\) from its first nonvacuum layer. Preservation of the linear subspace by the initially given action is unnecessary.

The source's free-tensor character and its relation to the exceptional module are discussed in [Raghavendran–Williams, §6.1](../input/arxiv-2210.07910v1/source/finite.tex). The actual abelian quantum action is constructed in Saberi–Williams, [*Exceptional symmetry in six-dimensional superconformal quantum field theory*](https://brianrwilliams.github.io/papers-for-website/e36.pdf), Proposition 5.5 and Section 5.4; see [the action route](action-route.md) for its scope. The representation argument here needs that actual abelian action, not only a character formula.

Choose bosonic top vectors \(\phi_+,\phi_-\), the standard \(\mathfrak{sl}_2\) doublet, and normalize

\[
d_i^+\phi_-=\psi_i,\quad
d_i^-\phi_+=-\psi_i,\quad
d_i^+\phi_+=d_i^-\phi_-=0.
\]

The odd vectors \(\psi_i\) have compact labels \((1,0;0)\) and \(D=2\). These relations follow by lowering the free-tensor scalar shortening relation under \(\mathfrak{sl}_3\oplus\mathfrak{sl}_2\). In particular, \(\psi_i\) is an \(\mathfrak{sl}_2\) singlet.

Write \(P_i=\partial_i\in E_{-2}\). The \(P_i\) transform as \((0,1)\), and \(P_3\) is compact highest. The scalar holomorphic jets \(P_3^n\phi_\pm\) are nonzero and linearly independent in their distinct charge sectors.

## Lowering action

Use the same five-coordinate convention as in [the quotient obstruction](algebra-extension.md#explicit-quotient-obstruction):

\[
e_0=x_3d_{25}-x_2d_{35}+2x_5d_{23},\qquad
d_i^+=d_{i4},\qquad d_i^-=d_{i5}.
\]

The needed brackets are

\[
[e_0,P_3]=-d_2^-,\qquad
[e_0,d_1^+]=h_0,\qquad
[e_0,d_2^+]=f_1,
\]

\[
h_0=\frac23h_1+\frac13h_2-h_3-Y,
\qquad
\{d_2^-,d_1^+\}=-P_3.
\]

Since the \(\phi\) top is scalar under \(\mathfrak{sl}_3\), \(Y=-1\), and \(h_3\phi_-=-\phi_-\), these give

\[
e_0\phi_\pm=0,\quad
e_0\psi_1=2\phi_-,\quad
e_0\psi_2=0,\quad
d_2^-\psi_1=-P_3\phi_-,\quad
d_2^-\psi_2=0.
\]

Commuting \(e_0\) through powers of \(P_3\), with \([P_3,d_i^\pm]=0\), yields

\[
\begin{aligned}
e_0 P_3^n\phi_+&=nP_3^{n-1}\psi_2,&
e_0 P_3^n\phi_-&=0,\\
e_0 P_3^n\psi_1&=(n+2)P_3^n\phi_-,&
e_0 P_3^n\psi_2&=0.
\end{aligned}
\]

These four formulas suffice for the construction.

## Bilinear primary

Work in the full tensor product \(T\otimes T\) of two distinguishable copies. There is no exchange projection. Let \(u\) denote \(P_3\) acting on the first factor, and \(v\) denote \(P_3\) acting on the second factor.

For every integer \(q\geq0\), define

\[
\begin{aligned}
S_a^{(q)}={}&
u^a\phi_+\otimes v^{q-a}\phi_-
-u^a\phi_-\otimes v^{q-a}\phi_+,
&&0\leq a\leq q,\\
F_b^{(q)}={}&
u^b\psi_1\otimes v^{q-1-b}\psi_2
-u^b\psi_2\otimes v^{q-1-b}\psi_1,
&&0\leq b\leq q-1.
\end{aligned}
\]

The second family is empty when \(q=0\). Every vector in either family is compact highest of type \((0,q;0)\). For the fermionic term, \(\psi_1\otimes\psi_2-\psi_2\otimes\psi_1\) is the highest vector of \(\Lambda^2\mathbb C^3\), and the remaining \(q-1\) highest translations supply \((0,q-1)\). Every term is even and has

\[
D=q+3,\qquad Y=-\frac23q-2.
\]

Set

\[
V_q=\sum_{a=0}^q A_aS_a^{(q)}+\sum_{b=0}^{q-1}B_bF_b^{(q)},
\]

with

\[
A_a=(-1)^a\frac{q!(q+1)!}{(q-a)!(q+1-a)!\,a!(a+1)!},
\qquad
B_b=\frac{q-b}{b+2}A_b.
\]

In particular, \(A_0=1\). The first scalar coefficient lists are \((1)\), \((1,-1)\), \((1,-3,1)\), and \((1,-6,6,-1)\).

The tensor-product action of odd \(e_0\) includes the sign of the first factor. Using that sign and the four lowering formulas above,

\[
\begin{aligned}
e_0S_a^{(q)}={}&
a\,u^{a-1}\psi_2\otimes v^{q-a}\phi_-
-(q-a)u^a\phi_-\otimes v^{q-a-1}\psi_2,\\
e_0F_b^{(q)}={}&
(b+2)u^b\phi_-\otimes v^{q-1-b}\psi_2
+(q+1-b)u^b\psi_2\otimes v^{q-1-b}\phi_-.
\end{aligned}
\]

Thus \(e_0V_q=0\) is equivalent to

\[
-(q-b)A_b+(b+2)B_b=0,
\qquad
(b+1)A_{b+1}+(q+1-b)B_b=0,
\]

for \(0\leq b<q\). The displayed coefficients solve these equations because

\[
\frac{A_{b+1}}{A_b}
=-\frac{(q+1-b)(q-b)}{(b+1)(b+2)}.
\]

Since \(V_q\) is compact highest, the vanishing of the compact-lowest generator \(e_0\) implies that its entire compact orbit \(\mathfrak s_1\) annihilates \(V_q\). Odd brackets then imply \(\mathfrak s_2V_q=0\). Therefore \(V_q\) is a residual superconformal primary.

It is nonzero: its scalar-scalar component includes \(\phi_+\otimes P_3^q\phi_-\) with coefficient one, and this cannot cancel a different derivative allocation, scalar component, or fermion-fermion term. For \(q=0\), it is simply the nonzero scalar \(\mathfrak{sl}_2\) singlet.

This proves the occurrence in \(T\otimes T\) of the residual irreducible with top

\[
F\left(0,q;0;-\frac23q-2\right)
\]

for every \(q\geq0\). Unitarity and complete reducibility identify the residual cyclic module generated by this compact irreducible top with its unique irreducible highest-weight quotient.

The constructed \(V_q\) is asserted to be \(\mathfrak s\)-primary, not exceptional-primary in the original tensor product. Higher exceptional modes may map it into lower residual summands. Applying the semisimple filtration to the smooth exceptional module \(T\otimes T\) extracts an exceptional extension on the same residual irreducible. This is sufficient for the representation-only question.

## Scalar A family

For \(r\geq1\), the vector \(\phi_+^{\otimes r}\in T^{\otimes r}\) is exceptional-primary. Indeed, each singleton top lies in the minimal \(D\)-level of its extracted exceptional module, so every strictly positive-degree mode kills it. Its compact type and charges are

\[
F(0,0;r;-r),\qquad D=\frac32r.
\]

PBW gives equality of its exceptional and residual cyclic modules, because the two algebras share their negative part. Residual unitarity makes this cyclic module irreducible. It is therefore the required exceptional extension of the physical scalar A quotient, not merely an exceptional module with the same top or character. For \(r=0\), take the trivial vacuum representation.

## C family with arbitrary R weight

Let \(C_q\) denote the extracted exceptional extension of the residual irreducible constructed above, with top \(F(0,q;0;-2q/3-2)\). In

\[
C_q\otimes T^{\otimes r},
\]

tensor a compact highest vector in the top of \(C_q\) with \(\phi_+^{\otimes r}\). The resulting compact top is

\[
F\left(0,q;r;-\frac23q-r-2\right),\qquad D=q+\frac32r+3.
\]

All positive-degree exceptional modes annihilate it, as they annihilate each individual top. Its exceptional cyclic module again equals its residual cyclic module by PBW and is irreducible by residual unitarity. This gives the exact required residual quotient for every \(q,r\geq0\).

All tensor products here are finite algebraic tensor products of smooth modules. For each elementary tensor, a sufficiently high Taylor tail kills every factor, and thus kills the tensor; finite sums retain smoothness. Passing to submodules and quotient layers preserves smoothness. The construction uses no Hilbert completion.

## Consequence

All scalar A modules \(F(0,0;r;-r)\) and all p-zero C modules \(F(0,q;r;-2q/3-r-2)\), understood as their physical irreducible residual quotients, admit parity-preserving smooth exceptional extensions. Combined with the generic generalized-Verma extension and the physical shortening classification, this closes the extension-existence side for every residual type placed in those classes. Deciding whether obstructed residual types occur in exact interacting ADE cohomology remains a separate physical question.
