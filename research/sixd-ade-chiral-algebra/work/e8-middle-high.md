# E8 middle-row elimination

Agreement of all generating singular pairs through total input weight thirty is sufficient to force the six remaining pairs through weight thirty-six, after using the allowed primary-coordinate freedom for the new weight-thirty generator. The higher comparison then follows from [e8-high-row.md](e8-high-row.md). This lemma does not assert that the lower-row premise has already been established physically.

The deduction is dated 2026-11-15 and awaits independent review. It gives exact mode coefficients, treats both boundary poles, and resolves the sole integer resonance by an independent iterate identity. No principal-W coefficient is used.

## Basis and premise

Use primary fields of weights

\[
\operatorname{wt}(A,B,C,D,E,F,G)=(8,12,14,18,20,24,30),
\]

with primitive coefficients normalized to one in

\[
C=A_{(1)}A+\cdots,\quad D=A_{(1)}B+\cdots,
\quad E=A_{(1)}C+\cdots,\quad F=B_{(1)}C+\cdots,
\quad G=A_{(1)}F+\cdots.
\tag{1}
\]

Every omitted term is a derivative or lower composite. The stipulated nonzero primitive couplings make these triangular changes legitimate. Assume complete agreement of

\[
AA,AB,AC,BB,AD,BC,AE,CC,BD.
\tag{2}
\]

These are exactly the pairs of total input weight at most thirty. In particular, every lower correction in the first four definitions in (1) is fixed. The last definition introduces the first occurrence of \(G\), so its lower primary shift remains a coordinate choice.

The primitive \(F\) projection of \((A,A,B)\) Jacobi gives

\[
A_{(1)}D=uF+Q_{24},\qquad u=\frac97,
\tag{3}
\]

because the coefficient of \((\lambda^2-\mu^2)F\) is \((7/18)u\) on the left and \(1/2\) on the right. The corresponding Ward coefficients are

\[
\begin{aligned}
A_{(0)}B&=\frac7{18}\partial D+\cdots,& B_{(0)}A&=\frac{11}{18}\partial D+\cdots,\\
A_{(0)}C&=\frac7{20}\partial E+\cdots,& C_{(0)}A&=\frac{13}{20}\partial E+\cdots,\\
B_{(0)}C&=\frac{11}{24}\partial F+\cdots,& C_{(0)}B&=\frac{13}{24}\partial F+\cdots,\\
A_{(0)}D&=\frac{7u}{24}\partial F+\cdots,& D_{(0)}A&=\frac{17u}{24}\partial F+\cdots.
\end{aligned}
\tag{4}
\]

The following argument concerns differences of brackets in two algebras with the common lower data (2). All displayed known terms disappear in such a difference. Higher-pole derivatives are handled by descending induction, beginning at a common locality bound. Write \(\epsilon_n=(-1)^{n+1}\).

## AF, BE, and CD above the boundary

Set

\[
X_n=\Delta(A_{(n)}F),\qquad
Y_n=\Delta(B_{(n)}E),\qquad
Z_n=\Delta(C_{(n)}D).
\]

Use the exact identity

\[
(a_{(1)}b)_{(n)}z
=a_{(1)}(b_{(n)}z)-a_{(0)}(b_{(n+1)}z)
+b_{(n+1)}(a_{(0)}z)-b_{(n)}(a_{(1)}z).
\tag{5}
\]

Apply it successively to \(D=A_{(1)}B+\cdots\) on \(C\), \(E=A_{(1)}C+\cdots\) on \(B\), and \(F=B_{(1)}C+\cdots\) on \(A\). For \(n\geq2\), once higher poles are matched, these yield

\[
\epsilon_nZ_n=\frac{7n-13}{20}Y_n,
\qquad
\epsilon_nY_n=\frac{7n-11}{18}Z_n,
\qquad
\epsilon_nX_n=\frac{11n-7}{18}Z_n.
\tag{6}
\]

The first two equations have determinant

\[
1-\frac{(7n-13)(7n-11)}{360}
=\frac{7(n+1)(31-7n)}{360}.
\tag{7}
\]

Its only roots are \(-1\) and \(31/7\); therefore every integer \(n\geq2\) is nonresonant. All three differences vanish at those modes.

## The second-pole coordinate

At \(n=1\), the exposed first terms of (5) also contribute. The equations become

\[
Z_1=X_1-\frac3{10}Y_1,
\qquad
Y_1=X_1-\frac29Z_1,
\qquad
X_1=Y_1+\frac29Z_1.
\tag{8}
\]

Their rank is two and their null direction is

\[
(X_1,Y_1,Z_1)=\left(1,\frac56,\frac34\right)H_{30}.
\tag{9}
\]

This is the allowed coordinate freedom in the new field \(G\), rather than an additional interaction parameter. Since \(A,F\) are primary, the already matched higher poles imply, for every \(m>0\),

\[
L_mH_{30}=(7m+6)\,\Delta(A_{(m+1)}F)=0.
\]

Thus \(H_{30}\) is a primary. The primitive \(G\) coefficients are both normalized to one, so \(H_{30}\) contains only lower composite primary directions. Shift one choice of \(G\) by this primary. Such a shift leaves all pairs in (2) unchanged because no singular output there reaches weight thirty. It makes \(X_1=0\), and (8) then gives \(Y_1=Z_1=0\).

In this comparison gauge, \(G\) need not be orthogonal to the lower primary space. Imposing that extra convention would retain an unnecessary finite primary-frame comparison. The strong-generator assignment allows the triangular change, and the higher-row lemma only uses primarity and primitive coefficients, both preserved here.

## The simple-pole supplement

With every higher pole fixed, the three \(n=0\) equations are

\[
Z_0=\frac{13}{24}X_0+\frac{13}{20}Y_0,
\qquad
Y_0=\frac{11}{24}X_0+\frac{11}{18}Z_0,
\qquad
X_0=\frac7{20}Y_0+\frac7{18}Z_0.
\tag{10}
\]

They again have rank two, with

\[
X_0=\frac{28}{39}Z_0,
\qquad Y_0=\frac{110}{117}Z_0.
\]

Use the independent expression (3), applying (5) to \(uF=A_{(1)}D-Q_{24}\) with target \(A\). Its boundary terms give the additional homogeneous equation

\[
-\frac{17u}{24}X_0-\frac12 Z_0=0.
\tag{11}
\]

Substitution of \(u=9/7\) and the null vector in (10) gives \(-15Z_0/13=0\). Hence all simple-pole differences vanish. This completes the three total-weight-thirty-two rows, including every composite channel.

The \(CE\) row at total weight thirty-four now follows from \(C=A_{(1)}A+\cdots\), since the relevant \(A\) rows are matched. The largest singular output of \(AE\) has weight twenty-seven, so this step cannot expose the still higher \(AG\) row.

## BF and DD

Set \(U_n=\Delta(B_{(n)}F)\), \(V_n=\Delta(D_{(n)}D)\). Apply (5) first to \(D=A_{(1)}B+\cdots\) on \(D\), and next to \(uF=A_{(1)}D+\cdots\) on \(B\). Equations (3)–(4) yield, at every mode,

\[
V_n=u\frac{7n-17}{24}U_n,
\qquad
u\epsilon_n U_n=\frac{7n-11}{18}V_n.
\tag{12}
\]

The determinant after canceling \(u\ne0\) is

\[
d_n=\epsilon_n-\frac{(7n-11)(7n-17)}{432}.
\tag{13}
\]

For odd \(n\),

\[
d_n=-\frac{49(n-5)(n+1)}{432}.
\]

For even \(n\), the determinant is nonzero: the product in (13) is nonnegative except at \(n=2\), where \(d_2=-47/48\). Thus the only nonnegative integer resonance is \(n=5\). The two boundary values are \(d_1=49/54\) and \(d_0=-619/432\).

Resolve the fifth mode using the third expression \(F=B_{(1)}C+\cdots\), now with target \(B\). For every \(n\geq2\), its first two inner \(CB\) coefficients have weight at most twenty-three and contain no \(F\). The \(BB\) row likewise has no \(F\) family. Consequently all terms on the right of (5) are already known, so its homogeneous equation is simply

\[
\epsilon_nU_n=0\qquad(n\geq2).
\tag{14}
\]

In particular the resonant mode has coefficient \(\epsilon_5=1\). Equation (12) then fixes \(V_5\). The remaining modes use (13), including both boundary values. Therefore the whole \(BF\) and \(DD\) rows agree.

## Composite-frame control

No new independent composite Gram matrix is required by this schedule. At total weight thirty-two, the highest non-Virasoro monomials in the lower corrections are \(:AB:\) at weight twenty and \(:BB:\), \(:AAA:\), or \(:AC:\) with stress factors at weight twenty-four. Their required actions reduce to the lower pairs in (2): the largest nested outputs use \(BD,CC,AE\). They do not hide another unknown row from (6).

For the \(CE\) step, the potentially largest composite terms in the \(AE\) row are \(:AD:\) and \(:BC:\), both of weight twenty-six. Applying \(A\) uses the just matched \(AF,BE,CD\) rows. For (12), the \(BD\) row can contain \(:AE:\) or \(:CC:\) at weight twenty-eight; their actions require \(CE\), which has already been propagated. In (14), the \(BB\) outputs have weight at most twenty-three. The largest relevant composite \(:AC:\) uses \(CE\) or \(AF\) after nested contraction; a \(:BB:\) term has weight twenty-four and cannot occur there. This is why (14) contains no hidden \(BF\) term.

Derivatives and longer products follow the exact triangular Wick lemma in [e6-seed-propagation.md](e6-seed-propagation.md). Every generator weight is even, so its zero product has odd weight and belongs to \(C_1\), which controls the simple-pole boundary terms. Normal-ordering corrections and Wick integrals have not been discarded.

The six rows \(AF,BE,CD,CE,BF,DD\) now supplement (2), supplying exactly the fifteen-row premise of [the highest-row lemma](e8-high-row.md). That lemma then gives the complete generating OPE table. The [script](e8-middle-high.py) checks the scalar determinants, null vectors, and boundary supplement exactly; the vector-valued induction is the argument above.
