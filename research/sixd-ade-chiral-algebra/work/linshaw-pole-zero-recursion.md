# Exact simple-pole recursion

This note supplies an implementation form of the simple-pole stage in [Linshaw, arXiv:1710.02275v5, §5.2](https://arxiv.org/html/1710.02275v5#S5.SS2). It is an algebraic rearrangement of equations (5.10), (5.13), and the Jacobi relation preceding (5.18). It introduces no further physical assumption. The formulas were derived on 2026-11-15 for the finite weight-nine singular-lift calculation.

## Stage and notation

Let \(M\geq8\). Assume all generator products with total generator weight at most \(M-1\) are known, and all products with total weight \(M\) and mode index at least one have already been calculated. The remaining unknown products are

\[
X_i=W^i_{(0)}W^{M-i}.
\]

They have weight \(M-1\). Write \(d=\partial W^{M-2}\). For an old pair, define the known remainders

\[
\begin{aligned}
D_{ij}&=W^i_{(0)}W^j-b_{ij}\partial W^{i+j-2},\\
C_{ij}&=W^i_{(1)}W^j-a_{ij}W^{i+j-2}.
\end{aligned}
\]

The needed scalar coefficients are

\[
b_{3j}=\frac{2}{j+1},\qquad
b_{4j}=\frac{12}{(j+1)(j+2)},\qquad
a_{4j}=\frac4{j+1}.
\]

The formulas allow old pairs in either order. When necessary, calculate the reversed old product by skew symmetry before extracting its leading term.

## Three-product system

Set

\[
b=\frac2{M-3},\qquad
\beta=\frac{12}{(M-3)(M-4)},\qquad
\gamma=\frac2{M-4},
\qquad
B_4=W^4_{(1)}W^{M-4}.
\]

Here \(B_4\) is part of the already computed mode-one stage. Define

\[
\begin{aligned}
K_1={}&b\,d+W^3_{(1)}D_{3,M-4},\\
K_2={}&\beta\,d+W^3_{(1)}D_{4,M-5}
-(D_{34})_{(1)}W^{M-5},\\
K_3={}&(D_{34})_{(1)}W^{M-5}
+\gamma\partial B_4
+W^4_{(1)}D_{3,M-5}
-W^3_{(0)}C_{4,M-5}.
\end{aligned}
\]

Then the exact products \(X_3,X_4,X_5\) solve

\[
\begin{pmatrix}
\dfrac{M-5}{M-3}&\dfrac12&0\\[3pt]
-\dfrac{12}{(M-3)(M-4)}&1&\dfrac35\\[3pt]
\dfrac4{M-4}&-\dfrac2{M-4}&\dfrac25
\end{pmatrix}
\begin{pmatrix}X_3\\X_4\\X_5\end{pmatrix}
=
\begin{pmatrix}K_1\\K_2\\K_3\end{pmatrix}.
\]

Its determinant is

\[
\frac{2(M-2)(M-1)}{5(M-4)(M-3)},
\]

which is nonzero at every required stage. The scalar inverse is

\[
\begin{pmatrix}
\dfrac{M-3}{M-2}
&-\dfrac{(M-4)(M-3)}{2(M-2)(M-1)}
&\dfrac{3(M-4)(M-3)}{4(M-2)(M-1)}\\[4pt]
\dfrac6{M-2}
&\dfrac{(M-5)(M-4)}{(M-2)(M-1)}
&-\dfrac{3(M-5)(M-4)}{2(M-2)(M-1)}\\[4pt]
-\dfrac{10(M-6)}{(M-4)(M-2)}
&\dfrac{10(M-4)}{(M-2)(M-1)}
&\dfrac{5(M^2-9M+26)}{2(M-2)(M-1)}
\end{pmatrix}.
\]

All \(K_i\) use known products. The remainders have had their highest generator derivative removed; consequently their remaining generator factors lie strictly below the pair-weight boundary. Noncommutative Wick expansion therefore calls only total weights at most \(M-1\). The sole explicitly new product, \(B_4\), belongs to the already completed mode-one stage.

## Derivation and residual implementation

The first equation comes from

\[
W^3_{(1)}(W^3_{(0)}W^{M-4})
=W^4_{(0)}W^{M-4}
+W^3_{(0)}W^{M-3}
+(W^3_{(0)}W^3)_{(1)}W^{M-4}.
\]

Use \(W^3_{(0)}W^3=\frac12\partial W^4-\frac1{12}\partial^3L\), so the last term equals \(-X_4/2\), and

\[
W^3_{(1)}\partial W^{M-3}=X_3+\partial W^{M-2}.
\]

The second equation is the \(i=5\) instance of (5.13):

\[
W^3_{(1)}(W^4_{(0)}W^{M-5})
=X_5+X_4+(W^3_{(0)}W^4)_{(1)}W^{M-5}.
\]

The leading term \(W^3_{(0)}W^4=\frac25\partial W^5+D_{34}\) contributes \(-2X_5/5\).

The third equation is

\[
W^3_{(0)}(W^4_{(1)}W^{M-5})
=(W^3_{(0)}W^4)_{(1)}W^{M-5}
+W^4_{(1)}(W^3_{(0)}W^{M-5}).
\]

Use \(W^4_{(1)}W^{M-5}=4W^{M-3}/(M-4)+C_{4,M-5}\) and

\[
W^4_{(1)}\partial W^{M-4}=X_4+\partial B_4.
\]

An implementation can avoid explicitly constructing the \(D\) and \(C\) remainders. Temporarily assign zero to the current total-weight-\(M\) mode-zero products. Evaluate the three raw Jacobi residuals \(F_1,F_2,F_3\), always as left side minus right side, using this temporary table. Then

\[
(K_1,K_2,K_3)=(F_1(0),F_2(0),-F_3(0)).
\]

The known scalar matrix restores every omitted unknown contribution. The temporary zeros must be removed after this stage; they are an affine-linear evaluation device, not asserted OPE relations.

## Remaining product

For \(i\geq6\), let \(\beta_i=b_{i-1,M-i}\), read from the already known product of total weight \(M-1\). Equation (5.13) gives

\[
\begin{aligned}
X_i=\frac{i}{i-2}\Big(
&\beta_iX_3-X_{i-1}+\beta_i\partial W^{M-2}\\
&+W^3_{(1)}D_{i-1,M-i}
-(D_{3,i-1})_{(1)}W^{M-i}
\Big).
\end{aligned}
\]

Only \(i\leq\lfloor M/2\rfloor\) is needed if the OPE table stores one ordering. The Virasoro mode-zero product is translation, and the opposite ordering follows from skew symmetry using the now-known higher modes.

The determinant and inverse above were checked exactly with SymPy. No full weight-nine singular-lift result is claimed in this auxiliary note.
