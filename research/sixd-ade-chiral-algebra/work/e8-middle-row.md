# E8 middle-row closure and its weight-twenty-six boundary

Assume that the complete singular pairs \(AA,AB,AC,BB,AD,BC\) agree in a common PBW basis, as supplied by the initial reconstruction and [the degree-eighteen boundary calculation](e8-ad-bc-row.md). The middle comparison has one additional finite boundary problem: the weight-twenty-six primary component of \(A_{(1)}E\). Once that vector agrees, \(AE,CC,BD\) follow by the explicit mode argument below, and the remaining rows through total input weight thirty-six follow from nonresonant finite systems. The [higher-row lemma](e8-high-row.md) then covers the rest.

This is a comparison argument dated 2026-11-15, pending independent review. The boundary vector is not declared fixed by a determinant that only covers higher poles. Its completed finite reconstruction is in [e8-s28-boundary.md](e8-s28-boundary.md).

## Basis

Use primary generators of weights

\[
\operatorname{wt}(A,B,C,D,E,F,G)=(8,12,14,18,20,24,30).
\]

The chosen nonzero primitive coefficients allow

\[
C=A_{(1)}A+\text{lower},\quad D=A_{(1)}B+\text{lower},\quad
E=A_{(1)}C+\text{lower},\quad F=B_{(1)}C+\text{lower}.
\tag{1}
\]

The lower corrections are fixed derivatives or composites of smaller strong generators. Primary projection gives

\[
A_{(0)}C=\frac7{20}\partial E+\text{lower},\qquad
C_{(0)}A=\frac{13}{20}\partial E+\text{lower},
\]

\[
A_{(0)}B=\frac7{18}\partial D+\text{lower}.
\tag{2}
\]

Identical-field skew symmetry starts with \(A_{(0)}A=\frac12\partial C+\cdots\); the remaining terms, including the third derivative of the fourth-pole \(B\) field, are retained in the known lower expressions. Every generator weight is even, so every zero product has odd weight and lies in \(C_1\).

All subsequent calculations use the exact iterate identity

\[
(a_{(1)}b)_{(n)}z
=a_{(1)}(b_{(n)}z)-a_{(0)}(b_{(n+1)}z)
+b_{(n+1)}(a_{(0)}z)-b_{(n)}(a_{(1)}z),
\tag{3}
\]

with the triangular Wick and simple-pole control in [the propagation proof](e6-seed-propagation.md). No commutative replacement of normal ordering is made.

## AE and CC above the boundary

At total input weight twenty-eight put

\[
X_n=\Delta(A_{(n)}E),\qquad Z_n=\Delta(C_{(n)}C),\qquad
\epsilon_n=(-1)^{n+1}.
\]

Work downward from the largest pole, so derivatives of higher differences vanish at each step. For \(n\geq2\), the iterates for \(C=A_{(1)}A+\text{lower}\) and \(E=A_{(1)}C+\text{lower}\) give

\[
Z_n=\frac{7n-13}{20}X_n,
\qquad
\epsilon_nX_n=\frac{n-1}{2}Z_n.
\tag{4}
\]

Their determinant is

\[
d_n=\epsilon_n-\frac{(n-1)(7n-13)}{40}.
\]

For even \(n\geq2\), both terms make it strictly negative. For odd \(n\geq3\), it factors as

\[
d_n=-\frac{(n+1)(7n-27)}{40}.
\]

There is no integer root in either range. Thus every \(AE,CC\) pole \(n\geq2\) agrees. In deriving (4), the initial \(AC\) row contains no primitive \(F\), since its maximal singular output weight is twenty-one. Every outer product therefore reduces to the already matched rows through total weight twenty-six, apart from the two exposed unknowns.

## One boundary vector, not two

At the double pole let \(K=X_1\). At the simple pole let \(J=X_0\). Including the first and second iterate terms that change at the boundary gives

\[
Z_1=\frac7{10}K,
\qquad
Z_0=-\frac{13}{10}J+\frac7{10}\partial K.
\tag{5}
\]

The higher \(CC\) poles already agree. Its self-skew symmetry consequently imposes \(Z_0=\frac12\partial Z_1\), so

\[
J=\frac7{26}\partial K.
\tag{6}
\]

The remaining double-pole difference is Virasoro primary of weight twenty-six: its positive Virasoro modes are fixed by the already matched higher \(AE\) poles. Formula (6) is also its required global descendant coefficient. Thus there is no independent weight-twenty-seven primary ambiguity to reconstruct.

The weight-twenty-six primary space is entirely composite. Its seven two- and three-field directions are

\[
[AA]^{(10)},\ [AB]^{(6)},\ [AC]^{(4)},\ [AD]^{(0)},\
[BB]^{(2)},\ [BC]^{(0)},\ [AAA]^{(2)}.
\tag{7}
\]

The last direction cannot be dropped from a common-Gram argument. The symmetric three-\(A\) derivative sector has primary generating series \(q^{24}/((1-q^2)(1-q^3))\), giving one new direction at weight twenty-six. A six-direction frame of pair products alone is not exhaustive.

The separately reconstructed \(BB\) fourth-pole \(E\) coefficient does not remove this boundary through a new iterate equation. If \(B_{(3)}B=tE+\text{lower}\), the \(BD\) mode at output weight twenty-six gives \(\Delta(B_{(3)}D)=9tK/4\). The alternate fourth-pole expression for \(E\) gives exactly its inverse equation. This is a tautology, not a second constraint on \(K\).

Once the common finite primary pairing fixes \(K=0\), equations (5)–(6) fix both full rows \(AE,CC\). The reconstruction needs only the frame (7), not an additional weight-twenty-seven Gram matrix.

## BD at total input weight thirty

With \(AE,CC\) matched, apply (3) to \(D=A_{(1)}B+\text{lower}\), with target \(B\), and skew the left side. The homogeneous coefficient on \(\Delta(B_{(n)}D)\) is

\[
(-1)^{n+1}+1-\frac{7(n+1)}{18}.
\tag{8}
\]

For even \(n\) it is \(-7(n+1)/18\); for odd \(n\) its only zero would have \(n=29/7\). Therefore every integer mode \(n\geq0\), including both boundary modes, is fixed.

The remainder assertion uses the actual weight bounds. The \(BB\) singular coefficients have weight at most twenty-three and contain no \(F\) or \(G\). Their outer \(A\) actions can require \(AE\) or \(CC\), now matched, but cannot require a later base row. In \(A_{(0)}B\), the explicit \((7/18)\partial D\) is the only new elementary source of \(BD\); its lower remainder involves the earlier primary families and two-\(A\) composites. Their actions reduce to \(AA,AB,AC,AD,BC\) and the just matched rows. Thus (8) does not suppress an unresolved high-generator coefficient.

## Remaining middle row

The finite systems for \(AF,BE,CD\) at total weight thirty-two, \(CE\) at thirty-four, and \(BF,DD\) at thirty-six are recorded in [e8-middle-high.md](e8-middle-high.md). Their input is exactly the nine pairs now matched through total weight thirty. The \(AF\) double pole defines the last primitive generator \(G\); the residual primary coordinate freedom is removed by an allowed lower-primary shift. An extra expression for \(F\) then fixes the simple pole. No additional composite Gram matrix is needed at that stage.

At weight thirty-six, one of the coupled \(BF/DD\) determinants has an integer resonance at \(n=5\). The independent iterate for \(F=B_{(1)}C+\text{lower}\) has nonzero coefficient there and removes it. The separately treated \(n=1,0\) coefficients are nonzero. Thus the fifteen pairs listed in [e8-high-row.md](e8-high-row.md) all agree once the single weight-twenty-six boundary vector above has been fixed.

The [scalar script](e8-middle-row.py) checks the exact factors in (4), the simple-pole relation (6), and (8). It was executed successfully. The all-mode assertions follow from the displayed factorizations and weight induction; they are not conclusions from sampling a finite range of integer modes.
