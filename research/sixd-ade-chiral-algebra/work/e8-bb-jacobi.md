# E8 fourth-pole Jacobi loop

The definition of the weight-twelve field by a fourth pole gives an exact reduction of the missing \(BB\) row. It determines its poles of order at least three simultaneously with higher \(AD\) and \(BC\) poles once the lower \(AC\) row is fixed. It leaves a genuine double-pole boundary direction. Treating regular \(BB\) products as known does not remove the other boundary resonances: those fourth-pole identities reduce to the already available pole-two identities.

This calculation is dated 2026-11-15 and awaits independent review. Actual new E8 quantum coefficients are in [the \(ABBB/BBBB\) reconstruction](e8-abbb.md), [its composite Gram calculation](e8-weight20-gram.md), and [the \(AABD\) calculation](e8-aabd.md). This note records the mode reduction and its precise limit.

## Raw field and comparison

Use raw recursive fields

\[
\operatorname{wt}(A)=8,\qquad
B=A_{(3)}A,\quad C=A_{(1)}A,\quad D=A_{(1)}B,
\]

of weights \(12,14,18\). Their transformations from normalized primary fields involve known nonzero scales and lower composites. The coefficient of the primitive \(\partial D\) in \(A_{(0)}B\) is

\[
\beta=\frac{18+8-12}{2\cdot18}=\frac7{18}.
\]

The lower nonprimary corrections to raw \(B\) do not change this primitive coefficient. Identical-field skew symmetry gives

\[
A_{(0)}A
=\frac12\partial C-\frac1{24}\partial^3B
+\text{terms from fifth and higher poles of }AA.
\]

The remaining terms use only \(T,A\) and their derivatives and products.

Compare two OPE tables in the same ordered PBW basis, with the same \(AA,AB,AC\) and stress rows. Proceed downwards in pole number. For \(n\geq4\), suppose all higher poles under consideration agree, and write

\[
X_n=\Delta(A_{(n)}D),\qquad
Y_n=\Delta(B_{(n)}C),\qquad
Z_{n-2}=\Delta(B_{(n-2)}B).
\]

All three have weight \(25-n\). Derivatives of higher differences vanish at this induction step.

## Homogeneous loop

The \(p=1\) iterate identities for \(C,D\), followed by skew symmetry, give

\[
\epsilon_nY_n=\bigl(\beta(n+1)-1\bigr)X_n,
\tag{1}
\]

\[
\epsilon_nX_n
=\frac{n-1}{2}Y_n
-\frac{n(n^2-1)}{24}Z_{n-2},
\qquad \epsilon_n=(-1)^{n+1}.
\tag{2}
\]

The \(Z\) term in (2) comes from \(-\partial^3B/24\) in \(A_{(0)}A\). Dropping it would silently assume the \(BB\) row already matched.

For \(B=A_{(3)}A\), the exact iterate identity is

\[
\begin{aligned}
B_{(q)}B
={}&A_{(3)}(A_{(q)}B)-3A_{(2)}(A_{(q+1)}B)
+3A_{(1)}(A_{(q+2)}B)-A_{(0)}(A_{(q+3)}B)\\
&+A_{(q+3)}(A_{(0)}B)-3A_{(q+2)}(A_{(1)}B)
+3A_{(q+1)}(A_{(2)}B)-A_{(q)}(A_{(3)}B).
\end{aligned}
\tag{3}
\]

Put \(q=n-2\). For \(n\geq4\), the first four inner \(AB\) products contain no primitive \(D\). Their outer products and the lower terms in the remaining inner products reduce to the known lower rows or higher differences. The two exposed \(D\) terms give

\[
Z_{n-2}=\bigl(\beta(n+1)-3\bigr)X_n.
\tag{4}
\]

Thus (1)–(4) contain every unresolved term at this pole.

If \(n\) is even, self-skew symmetry forces \(Z_{n-2}=0\). Equation (4) then gives \(X_n=0\), since \(\beta(n+1)=3\) would require \(n=47/7\); equation (1) gives \(Y_n=0\).

If \(n\) is odd, elimination gives

\[
\frac{(n+1)(7n^3-54n^2-37n+300)}{432}\,X_n=0.
\]

This coefficient is nonzero for every odd integer \(n\geq5\). Its cubic is negative at \(n=5,7\), positive at \(n=9\), and strictly increasing for \(n\geq7\). Thus \(X_n=Y_n=Z_{n-2}=0\). The factorization was also checked by exact symbolic algebra.

The loop determines every \(B_{(q)}B\), \(q\geq2\), alongside the corresponding \(AD,BC\) poles, from the stated lower rows. This includes the primitive \(BB\) channels at weights eighteen and twenty.

## Double-pole resonance

At \(n=3\), the first term of (3) contains the additional \(A_{(3)}D\). The correct relation is

\[
Z_1=(4\beta-2)X_3,
\]

whereas (1),(2) give \(Y_3=(4\beta-1)X_3\) and \(Z_1=Y_3-X_3\). These are dependent. For E8,

\[
Y_3=\frac59X_3,\qquad Z_1=-\frac49X_3.
\]

Thus the \(BB\) double pole at weight twenty-two is not fixed by this loop. Its remaining direction is composite: the physical primary space there has dimension three and no new strong generator. The fixed correlators supply its norm and its pairings with the \(AA\) and \(AB\) projections, but its pairing with the \(AC\) composite direction must still be supplied in a fixed lower-generator basis.

The \(BB\) simple pole follows from self-skew symmetry once the double pole and higher poles are known.

## Regular-product boundary

Continuing (3) to \(n=1,0\) makes \(Z_{n-2}\) a regular \(BB\) normal product fixed by the PBW convention. Additional Wick terms prevent a new constraint.

At \(n=1\), the variation of \(A_{(3)}:AB:\) is \(2Y_1\). The other terms give

\[
0=2Y_1-4\beta X_1,
\]

exactly the \(p=1\) boundary relation \(Y_1=2\beta X_1\).

At \(n=0\), the first two normal-product terms contribute

\[
\frac52(-Y_0+\partial Y_1)
-\frac92(-Y_0+\partial Y_1).
\]

The exposed \(D\) terms then give

\[
0=2Y_0-2\partial Y_1+(4\beta-4)X_0+4\beta\partial X_1.
\]

Using \(Y_1=2\beta X_1\) reduces this to \(Y_0=2(1-\beta)X_0\), again the \(p=1\) boundary relation. These calculations retain the noncommutative Wick terms. The same cancellation applies to the analogous E7 weights with \(\beta=5/12\).

## Quantum data obtained separately

The new \(ABBB\) correlator fixes the signed \(BB\to D_{18}\) coupling. The \(BBBB\) correlator and the weight-twenty composite Gram matrix fix the nonzero \(BB\to E_{20}\) coupling. These are actual calculations, rather than assumptions in the loop.

The subsequent \(AABD\) correlator resolves the primitive \(AC\to D_{18}\) resonance:

\[
\frac{y\,C_{ACD}}{x\,C_{ABD}}
=\frac{78746633}{112517388}.
\]

It also fixes the signed \(ADD,BCD\) ratios. The weight-twenty resonance is treated by \(AAAE/AABE\). Resolving the remaining composite directions requires their actual mixed pairings; the regular-product boundary does not replace those calculations.
