# E8 AD and BC row completion

The completed \(AA,AB,AC,BB\) OPEs determine the next two E8 rows \(AD\) and \(BC\). Their higher poles follow from a nonresonant Jacobi loop, their double poles are fixed after choosing the raw weight-twenty-four generator, and their simple poles are resolved by the actual weight-twenty-five composite Gram matrix and the \(AABD,DAAC\) correlators.

This is a new deduction dated 2026-11-15, pending independent review. It uses the same physical PBW and nonzero-gradient inputs as the preceding E8 calculations. It does not assume a principal E8 OPE table.

## Initial row and raw generator

The [mixed-correlator calculations](e8-abbc.md) and [composite Gram inversion](e8-ac-composite-gram.md) determine the complete singular rows \(AA,AB,AC,BB\) in a specified primary-composite basis. Here the unit primary fields have weights \(8,12,14\), and the necessary primitive fields of weights eighteen and twenty have already been isolated with nonzero norms.

For the mode argument, make the known triangular change to raw generators

\[
C=A_{(1)}A,\qquad
D=A_{(1)}B,\qquad
E=A_{(1)}C,\qquad
F=B_{(1)}C.
\]

Their weights are \(14,18,20,24\). The primitive coefficient in each definition is nonzero by the established gradient graph. The unit-primary calculations and the raw calculations are related by known lower normal products and descendants. The base field \(B\) can remain primary; its proportionality to the primitive part of \(A_{(3)}A\) is already fixed.

Compare two such PBW OPE tables with the same initial four rows and stress tensor. Differences below are taken after identifying their ordered PBW bases and raw recursive fields.

## Higher pole

Set

\[
X_n=\Delta(A_{(n)}D),\qquad
Y_n=\Delta(B_{(n)}C),\qquad
\epsilon_n=(-1)^{n+1}.
\]

Both products have total input weight twenty-six. All smaller non-Virasoro pairs are among the four fixed rows.

The coefficient of the primitive derivative in \(A_{(0)}B\) is

\[
\beta=\frac{18+8-12}{2\cdot18}=\frac7{18}.
\]

The \(p=1\) iterate identities for \(D,C\), skew symmetry, and downward induction in \(n\) give, for \(n\geq2\),

\[
\epsilon_nY_n=(\beta(n+1)-1)X_n,
\qquad
\epsilon_nX_n=\frac{n-1}{2}Y_n.
\]

Derivatives of higher differences have already vanished. The remaining terms reduce to smaller elementary pairs by the exact Wick argument in [the propagation lemma](e6-seed-propagation.md). Terms involving \(BB\), including those coming from the third derivative of the fourth-pole field in \(A_{(0)}A\), are known because the \(BB\) row is now matched.

The determinant is

\[
1-\frac{n-1}{2}\left(\frac7{18}(n+1)-1\right)
=-\frac{(n+1)(7n-25)}{36}.
\]

It has no integer zero for \(n\geq2\). Hence every product \(A_{(n)}D,B_{(n)}C\) with \(n\geq2\) agrees. These are exactly their singular outputs through weight twenty-three.

## Double pole

At \(n=1\), the extra terms in the iterate identity give the boundary relation

\[
Y_1=2\beta X_1.
\]

Choose the raw generator \(F=B_{(1)}C\) in both algebras. Its identification sets \(Y_1=0\), and \(\beta\ne0\) then sets \(X_1=0\). Equivalently, the primitive part of \(A_{(1)}D\) is \(9/7\) times the primitive part of \(F\), with the other terms fixed by the initial rows.

This uses the legitimate freedom to choose a new strong generator with nonzero primitive coefficient. It does not assume a normalization of its presently unevaluated self-OPE.

## Simple pole and its two-dimensional space

After the higher poles agree, \(X_0,Y_0\) are Virasoro-primary states of weight twenty-five. Virasoro covariance proves this directly: every positive Virasoro mode of either difference reduces to higher products already matched and the known stress rows of the raw fields.

The homogeneous boundary equation is

\[
Y_0=2(1-\beta)X_0=\frac{11}{9}X_0.
\]

Thus it suffices to determine \(X_0\).

The physical primary space at weight twenty-five has dimension two, entirely composite. Its two sectors are the five-derivative \(AB\) sector and the three-derivative \(AC\) sector. Identical \(AA,BB\) products supply no odd-weight primary; the weight-twenty-four triple-\(A\) sector and primitive \(F\) contribute only translation descendants at twenty-five.

Define

\[
P_{25}=\frac{\Pi_{25}(A_{(-6)}B)}{ax},
\qquad
Q_{25}=\frac{\Pi_{25}(A_{(-4)}C)}{ay},
\]

where \(a=C_{AAA},x=C_{AAB},y=C_{AAC}\), and \(\Pi_{25}\) removes the lower Virasoro families. The [actual weight-twenty-five Gram calculation](e8-boundary25-gram.md), using \(AABB,AABC,ACCA\), proves that these two vectors form a basis. Its determinant is nonzero and all aggregate subtractions through weights twenty-three and twenty-four, including odd channels, are retained.

## Actual boundary pairings

The \(AABD\) correlator determines the \(AD\)-\(AB\) primary pairing at weight twenty-five. The additional [\(DAAC\) calculation](e8-daac.md) determines the \(AD\)-\(AC\) pairing. The latter is especially small once the previous rows are available.

In unit-primary notation, let \(d=C_{ACD}\) and consider

\[
K(z)=\frac{\langle D(\infty)A(1)A(z)C(0)\rangle}{ad}.
\]

Its zero channel contains \(AC\) paired with \(AD\), at weights below twenty-two. Every coefficient is known: the primitive \(AD\) directions are fixed by \(AAAD,AABD,AABE\); its two weight-twenty composite coordinates follow from the already nondegenerate \(AA,AB\) Gram matrix; its odd weight-twenty-one direction follows from \(AABD\).

The one channel has only the \(AA\) families \(8,12,14\). The first two products are known, and the third is the single unknown

\[
w=\frac{y\,C_{CCD}}{ad}.
\]

The infinity behavior is \(K(z)=O(z^{-2})\). The coefficient of \(z^{-1}\) depends on \(w\) with nonzero coefficient \(-5\), so it fixes \(w\) uniquely. The executed calculation gives

\[
w=
-\frac{193467961231801532354907879312602382}
{2507553533013759471091441261749963625},
\]

and verifies the full identity \(K(z)=z^{-12}K(1/z)\).

Sequential regular-channel subtraction through weight twenty-five gives both pairings of the normalized \(AD\) primary projection with \(P_{25},Q_{25}\). The exact Gram inverse then fixes its two coordinates; the matrix equation has zero residual. These actual coordinates and all lower-channel subtractions are stored in [e8-daac-result.json](e8-daac-result.json).

For a comparison argument, the same result says that \(X_0\) is orthogonal to both \(P_{25}\) and \(Q_{25}\). Their nondegenerate Gram matrix implies \(X_0=0\), and then \(Y_0=0\).

No unknown norm of the new primitive \(F_{24}\) enters these pairings. That primitive is chosen orthogonal to lower-generator composites, so its leading coefficient in the regular \(AB\) and \(AC\) products is zero. Its descendant contribution therefore vanishes in the two relevant four-point functions.

## Completed scope

Every singular coefficient in the \(AD\) and \(BC\) rows now agrees once the initial four rows agree. The procedure is constructive: the nonzero Jacobi determinants solve the higher poles; the raw \(F\) definition fixes the double pole; and the two computed primary pairings and Gram inverse fix the simple pole.

The executed ingredients are

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-boundary25-gram.py
uv run research/sixd-ade-chiral-algebra/work/e8-daac.py
~~~

The next lower rows are \(AE,CC,BD,AF,BE,CD,CE,BF,DD\), of total input weights twenty-eight through thirty-six. The [highest-row argument](e8-high-row.md) handles the remaining tail after those rows are matched. The present note establishes the total-weight-twenty-six step and does not substitute it for the unfinished middle range.
