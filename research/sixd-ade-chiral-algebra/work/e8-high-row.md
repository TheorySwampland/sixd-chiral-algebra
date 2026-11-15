# E8 elimination above total input weight thirty-six

Agreement of all generating singular pairs with total input weight at most thirty-six is sufficient to identify every remaining E8 pair. The two highest base rows are determined by nonresonant mode systems; the general pole-two propagation lemma supplies the rest. This is a comparison lemma, not an assertion that all its lower-row premises have already been calculated. It was derived on 2026-11-15 and awaits independent review.

## Basis and premise

Use primary strong generators

\[
T,A,B,C,D,E,F,G,
\qquad \operatorname{wt}(A,B,C,D,E,F,G)=(8,12,14,18,20,24,30).
\]

Normalize their nonzero primitive coefficients so that, modulo known lower composites and derivatives,

\[
C=A_{(1)}A,\quad D=A_{(1)}B,\quad E=A_{(1)}C,
\quad F=B_{(1)}C,\quad G=A_{(1)}F.
\tag{1}
\]

The first four nonzero coefficients follow from the original gradient graph. The last follows from the additional \((8,24)\to30\) certificate in [e8-extra-gradient.json](e8-extra-gradient.json), replayed by [e8-extra-gradient.py](e8-extra-gradient.py): its twenty-column evaluation determinant is \(458158\) modulo \(1000003\). The alternative \((12,20)\to30\) determinant is \(5273\). Thus the choices in (1) are legitimate for the physical algebra under its established gradient/PBW input, and for the standard principal Miura comparison. When comparing two algebras, the lower corrections in (1) belong to the already matched lower rows.

The fifteen required initial pairs are

\[
AA,AB,AC,BB,AD,BC,AE,CC,BD,AF,BE,CD,CE,BF,DD.
\tag{2}
\]

Their total input weights range from sixteen to thirty-six. Assume all singular products in (2) agree in a common PBW basis, including the composite coefficients. The stress row is fixed by primarity, the central charge, and the chosen triangular changes of generator. Every strong-generator weight is even, so a zero product has odd weight and lies in \(C_1=\partial V+\operatorname{span}:V_{>0}V_{>0}:\).

## Alternate production of the highest field

Write the primitive coefficients in \(B_{(1)}E\) and \(C_{(1)}D\) as \(v,w\), respectively. The primitive \(G\) projection of the \((A,B,C)\) Jacobi identity gives

\[
\frac{11}{24}=\frac{11}{18}w,\qquad
\frac7{20}v=\frac7{18}w,
\]

and hence

\[
\boxed{v=\frac56,\qquad w=\frac34.}
\tag{3}
\]

The derivative coefficients in the same families are fixed by Ward identities:

\[
\begin{aligned}
B_{(0)}A&=\frac{11}{18}\partial D+\cdots,&
A_{(0)}B&=\frac7{18}\partial D+\cdots,\\
B_{(0)}E&=v\frac{11}{30}\partial G+\cdots,&
C_{(0)}D&=w\frac{13}{30}\partial G+\cdots.
\end{aligned}
\tag{4}
\]

The omitted terms contain no new primitive family. Projecting the full Jacobi polynomial, including its derivative part, verifies (3); [the script](e8-high-row.py) performs this exact check. The primitive projection removes lower products by the same highest-R argument used for the gradient graph, not by assuming their numerical coefficients.

## AG and DE

Set \(X_n=A_{(n)}G\), \(Z_n=D_{(n)}E\), and proceed downward from the largest possible pole. Higher-mode derivatives are already known. Apply the exact iterate identity

\[
(a_{(1)}b)_{(n)}z
=a_{(1)}(b_{(n)}z)-a_{(0)}(b_{(n+1)}z)
+b_{(n+1)}(a_{(0)}z)-b_{(n)}(a_{(1)}z)
\tag{5}
\]

first to \(D=A_{(1)}B+\cdots\), with target \(E\). The only unknown primitive family in the first two terms is the \(G\) family of \(BE\), so

\[
Z_n=\text{known}\ (n\geq2),\qquad
Z_1=vX_1+\text{known},\qquad
Z_0=-\frac{19v}{30}X_0+\text{known}.
\tag{6}
\]

Next use \(vG=B_{(1)}E+\cdots\), with target \(A\). Skewing both sides cancels the same sign, giving

\[
vX_n=\frac{11n-7}{18}Z_n+\text{known}.
\tag{7}
\]

For \(n\geq2\), the coefficient \(v\) is nonzero. At the two boundary modes the scalar elimination coefficients, after dividing by \(v\), are

\[
d_1=\frac79,\qquad d_0=\frac{407}{540}.
\tag{8}
\]

Thus both full rows are fixed. The remaining nonbase pairs below total input weight forty-two, namely \(CF\) and \(EE\), now follow by the ordinary propagation induction: all base-field rows at those smaller total weights are already known.

## BG and DF

Let \(U_n=B_{(n)}G\) and \(V_n=F_{(n)}D\). Use \(F=B_{(1)}C+\cdots\), with target \(D\). The only exposed new family comes from \(CD\), giving

\[
V_n=\text{known}\ (n\geq2),\qquad
V_1=wU_1+\text{known},\qquad
V_0=-\frac{17w}{30}U_0+\text{known}.
\tag{9}
\]

Using \(G=A_{(1)}F+\cdots\), with target \(B\), gives

\[
(-1)^{n+1}U_n=\frac{7n-11}{18}V_n+\text{known}.
\tag{10}
\]

The coefficient on \(U_n\) is nonzero for \(n\geq2\). The boundary elimination coefficients are

\[
e_1=\frac76,\qquad e_0=-\frac{907}{720}.
\tag{11}
\]

Hence \(BG\) and \(DF\) are fixed at every pole, including the simple pole.

## Remainder control

In the first stage, \(AE\) has no \(G\) family because its largest singular output weight is twenty-seven. Its largest possible lower generator is \(F_{24}\), whose product with \(B\) is already in (2). The lower correction to \(vG=B_{(1)}E+\cdots\) has weight thirty and contains neither \(G\) nor a product of two generators with weights summing above thirty. Its action by \(A\) reduces to matched pairs of total input at most thirty-six; the potentially largest ones come from \(:BD:\) and are \(DD\) or \(BF\). No \(AG\) or \(DE\) coefficient is concealed there.

In the second stage, \(BD\) has largest singular output weight twenty-nine and thus no \(G\). Its coefficients may contain \(F\), but \(CF\) has already been propagated after the first stage. The lower correction to \(F=B_{(1)}C+\cdots\) has weight twenty-four; acting with \(D\) requires at most \(AG,DE,CF,EE\), all now known, in addition to (2). The lower correction to \(G=A_{(1)}F+\cdots\), acting with \(B\), likewise involves only smaller pairs. The explicitly extracted \(D\) family in \(AB\) is the only source of the tracked \(DF\) term.

For derivative and longer composite terms, the triangular Wick lemma in [e6-seed-propagation.md](e6-seed-propagation.md) applies. At a simple-pole boundary an inner zero product lies in \(C_1\), so its possible same-total-weight elementary products belong to the displayed already known base row. This retains the Wick integral terms and excludes an implicit commutative-normal-ordering approximation.

After (6)–(11), every pair involving \(A\) or \(B\) is known. Applying the general pole-two propagation lemma to the construction order \(C,D,E,F,G\) determines \(CG,EF,DG,FF,EG,FG,GG\), and hence all twenty-eight non-Virasoro pairs. Equality of that full table, together with the established physical PBW character and a regular principal comparison, is sufficient for the specified vertex-algebra identification.

The complete comparison of the fifteen lower pairs in (2) is supplied subsequently by [the boundary reconstruction](e8-s28-boundary.md) and [the middle-row elimination](e8-middle-high.md), as assembled in [the E8 identification](e8-identification.md). The highest-row lemma itself does not assert that four initial pairs alone supply its premise.
