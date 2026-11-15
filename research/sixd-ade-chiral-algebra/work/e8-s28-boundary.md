# E8 weight-twenty-six boundary reconstruction

The sole finite boundary left by [the middle-row mode calculation](e8-middle-row.md) is fixed by seven invariant pairings. Five follow from uniquely reconstructed four- and five-point functions. The two remaining pairings follow directly from the invariant adjoint and the noncommutative Wick formula, using higher poles that can be computed before this boundary. Thus the complete six initial rows imply the complete nine rows through total input weight thirty.

This comparison proof was derived on 2026-11-15 and awaits independent review. It uses the physical PBW and nondegenerate pairing inputs, the same regular regime in the principal candidate, and the completed initial rows. It does not identify the two algebras by their Cartan coordinates or by character alone.

## Input and frame

Use the primary generators and normalization of [the middle-row note](e8-middle-row.md):

\[
\operatorname{wt}(A,B,C,D,E,F,G)=(8,12,14,18,20,24,30),
\qquad c=29768.
\]

The complete pairs \(AA,AB,AC,BB,AD,BC\) agree, including their composite vectors. The high-mode calculation already fixes \(AE\) and \(CC\) at every \(n\geq2\). Their only possible remaining difference is

\[
K=\Delta(A_{(1)}E)\in\mathcal P_{26},
\qquad
\Delta(A_{(0)}E)=\frac7{26}\partial K.
\tag{1}
\]

Here \(\mathcal P_{26}\) is the full Virasoro-primary space of weight twenty-six. There is no primitive strong generator at this weight. Its seven composite directions are

\[
Q_1=[AA]^{(10)},\quad Q_2=[AB]^{(6)},\quad
Q_3=[AC]^{(4)},\quad Q_4=[AD]^{(0)},\quad
Q_5=[BB]^{(2)},\quad Q_6=[BC]^{(0)},\quad
Q_7=[AAA]^{(2)}.
\tag{2}
\]

Brackets mean Virasoro-primary projection of a nonzero relative-derivative class in the indicated normally ordered product. Distinct two-field multisets have independent leading PBW components. For two identical fields only the even derivative orders survive modulo total derivatives. The symmetric three-A sector has primary series

\[
\frac{q^{24}}{(1-q^2)(1-q^3)},
\]

so it contributes exactly one additional direction at weight twenty-six. No fourth non-Virasoro factor fits below weight thirty-two. Equivalently, multiplying the free PBW character by the Virasoro denominator gives primary multiplicity seven. The [small exact script](e8-s28-boundary.py) checks this count and the early-mode determinants below.

Primary projection is triangular in stress-tensor factors and lower field length. It preserves these independent leading classes. At this central charge the positive-weight Virasoro modules have no singular vectors. Their descendant spaces are nondegenerate, and the full invariant pairing has no radical. Consequently the Gram matrix of (2) is invertible. Its equality between the two algebras is established below; invertibility alone would not suffice for a comparison.

Choose the primary E orthogonal to the lower composite primary space at weight twenty. This is the same convention used to extract it from BB and AC in the initial reconstruction. In particular,

\[
C_{ABE}=0,
\tag{3}
\]

because \(:AB:\) has weight twenty and its lower descendant projection is also orthogonal to E. The AA singular row cannot contain E, and its regular weight-twenty primary is composite, so \(C_{AAE}=0\) as well. The nonzero AC-to-E coefficient is already normalized.

## Early higher-pole calculation

Two short calculations provide the needed BD and CD products without using K.

First apply the pole-two iterate for \(D=A_{(1)}B+\text{lower}\) to B. For \(q\geq4\), the BB inner coefficients have weight at most nineteen and therefore contain no E family. Their outer A actions use only the six completed rows. The explicit D family in \(A_{(0)}B\) gives the coefficient

\[
\epsilon_q+1-\frac{7(q+1)}{18},\qquad \epsilon_q=(-1)^{q+1}.
\tag{4}
\]

For even q this is negative; for odd q its root is \(29/7\). Thus every BD mode \(q\geq4\) agrees before the weight-twenty-six boundary is resolved.

Next apply the iterates for D and E to C and B. For \(q\geq6\), descending induction gives

\[
\epsilon_q\Delta(C_{(q)}D)=\frac{7q-13}{20}\Delta(B_{(q)}E),
\qquad
\epsilon_q\Delta(B_{(q)}E)=\frac{7q-11}{18}\Delta(C_{(q)}D).
\tag{5}
\]

Their determinant is

\[
1-\frac{(7q-13)(7q-11)}{360}
=\frac{7(q+1)(31-7q)}{360}\ne0.
\tag{6}
\]

The early bound matters: the BC inner coefficients now have weight at most nineteen, so their outer A actions contain neither AE nor AF boundary terms. The lower correction to \(A_{(0)}C\), apart from its explicit \((7/20)\partial E\), uses the earlier fields and AA or AB composites. Its potentially largest BD requirement is mode \(q-2\geq4\), supplied by (4). The corresponding CC requirement is mode \(q-4\geq2\), already fixed. Nested Wick terms can require AE only at output weight at most twenty-five, hence at a known pole \(n\geq2\). No unknown K is hidden in the remainders. This proves equality of every BE and CD mode \(q\geq6\), in particular the CD mode eleven used below.

The third iterate, for \(F=B_{(1)}C+\text{lower}\) on A, gives

\[
\epsilon_q\Delta(A_{(q)}F)=\frac{11q-7}{18}\Delta(C_{(q)}D),\qquad q\geq6.
\]

The same output bounds apply, so these AF modes also agree. This slightly larger early set fixes the F norm needed in the Gram comparison. Put \(u=9/7\), the already known coefficient in \(A_{(1)}D=uF+\text{lower}\). The two iterates for D on D and \(uF=A_{(1)}D+\text{lower}\) on B give, for \(q\geq21\),

\[
\Delta(D_{(q)}D)=u\frac{7q-17}{24}\Delta(B_{(q)}F),
\qquad
u\epsilon_q\Delta(B_{(q)}F)=\frac{7q-11}{18}\Delta(D_{(q)}D).
\]

At these modes the final output weight is at most fourteen, and the inner BD coefficients have weight at most eight. After extracting F and its derivative, the AD corrections of weight at most twenty-five contain only single earlier generators and the non-Virasoro multisets \(A^3,B^2,AC,AB,A^2\). Their B actions can require AF, BE, or CD only at modes at least seventeen, BD at modes at least fifteen, and AE or CC at modes at least thirteen. The lower AB correction has weight at most nineteen and contains only \(A^2\) or single A, B, C families; its D action can expose AF only at mode at least seventeen. These all lie inside the early ranges already established. Thus neither the AE boundary K nor a full middle row is required. The determinant

\[
\epsilon_q-\frac{(7q-11)(7q-17)}{432}
\]

has its only nonnegative integer zero at \(q=5\), outside this early range. Both rows therefore agree for \(q\geq21\). In a raw recursive coordinate \(F_{\mathrm{raw}}=B_{(1)}C\), invariance gives

\[
\langle F_{\mathrm{raw}},F_{\mathrm{raw}}\rangle
=\langle C,B_{(21)}F_{\mathrm{raw}}\rangle.
\]

The right side is now common. The derivative and lower-primary corrections to obtain the chosen F are fixed by the already matched BC row and lower composite projections. Consequently its norm is common as well. This step prevents treating equality of a BC vector coefficient as if it already supplied the norm of the new primitive family.

## Common Gram matrix

Pairings among the first six vectors of (2) are primary-projected coefficients of four-point functions with external multisets

\[
\begin{gathered}
AAAA,AAAB,AAAC,AAAD,AABB,AABC,AABD,ABBB,ABBC,AACC,\
AACD,ABCC,AADD,ABBD,ABCD,BBBB,BBBC,BBCC.
\end{gathered}
\tag{7}
\]

Most are already reconstructed in the initial six-row calculation. For completeness, the additional ones have orientations with known finite principal parts:

| Function, with its first field at infinity | Origin and one channels | Largest additional partner needed |
| --- | --- | --- |
| \(CBA C\) | AB and AC | CC through weight nineteen, hence mode at least eight |
| \(DADA\) | AD at both finite poles | AD through weight twenty-five |
| \(DABB\) | BB and AB | BD through weight nineteen, hence mode at least ten |
| \(DABC\) | BC and AB | CD through weight nineteen, hence mode at least twelve |
| \(CBBB\) | BB at both finite poles | BC through weight twenty-three |
| \(CBCB\) | BC at both finite poles | BC through weight twenty-five |

The notation in the table is the ordered correlator \(\langle I(\infty)J(1)K(z)L(0)\rangle\); for example the first row is \(\langle C(\infty)B(1)A(z)C(0)\rangle\). All listed extra partners are fixed either by the six initial rows, the high AE/CC calculation, or (4)–(6). The functions decay at infinity except for the identical-field infinity channels in DADA and CBCB. Those have a constant leading term fixed by the two known two-point norms. Thus their complete rational functions agree: subtracting their finite principal parts and that possible constant leaves no polynomial ambiguity. The remaining functions in (7) have the same direct reconstructions; AACD, for example, can be oriented DACA with two known AC channels partnered by AD through weight twenty-one.

The pairings with \(Q_7\) require the five-point multisets

\[
AAAAA,\quad BAAAA,\quad CAAAA,\quad DAAAA,\quad BBAAA,\quad BCAAA.
\tag{8}
\]

For IAAAA with \(I=A,B,C,D\) at infinity, move a finite A. Its only finite collision is AA. The AA primary families are the vacuum, A, B, and C; all residues are Ward derivatives of the four-point functions in (7). The infinity behavior decays for \(I=B,C,D\). For \(I=A\), the possible constant is fixed by the lower-point vacuum channel. This determines the entire five-point function, with the other positions treated as fixed parameters.

For BBAAA move the finite B and keep the other B at infinity. Its finite AB collisions involve the known AB row. The primitive channels give the four-point functions BIAA with \(I=A,B,C,D\); a two-A composite channel is obtained as a coincident, subtracted limit of the already fixed BAAAA function. The infinity constant is the known BB norm times the three-A correlator. The same argument for BCAAA moves B, keeps C at infinity, and gives CIAA or CAAAA; the infinity behavior decays. Derivative and stress descendants are fixed by Ward identities. These reductions decrease either the number of primitive insertions or their total undifferentiated weight, so the composite residues do not introduce a circular prescription.

Finally, the six-A function is determined by moving a finite A with another A at infinity. Its AA residues are the already fixed IAAAA functions for \(I=A,B,C\), with vacuum terms of lower point number. Its infinity constant is fixed by the four-A function. This supplies \(\langle Q_7,Q_7\rangle\).

Taking the required regular coefficients in (7)–(8) and the six-A function, then subtracting the common Virasoro descendant contributions, gives the same full seven-dimensional Gram matrix in both algebras. The subtractions are legitimate in this order: lower two-field primary vectors and the weight-twenty-four triple-A primary are supplied by the same correlators at lower coefficients, before the weight-twenty-six projection is taken.

## Five boundary pairings from rational functions

The pairings of \(A_{(1)}E\) with \(Q_1,Q_2,Q_3,Q_4\) follow from

\[
EAAA,\qquad EABA,\qquad EACA,\qquad EADA,
\tag{9}
\]

with E at infinity. The finite channels are respectively AA, AB, AC, and AD at both zero and one. Their partners are AE outputs through weights fifteen, nineteen, twenty-one, and twenty-five. All of these have already been fixed at modes \(n\geq2\). The infinity bounds for the moving A, B, C, D are at most \(z^{-2},z^{-4},z^{-2},z^{-6}\), respectively. For the first two bounds, the otherwise dangerous low E couplings vanish by (3) and its AA counterpart; the AC-to-E and BB-to-E coefficients are known. The other bounds follow from the smallest possible nonvacuum weight. Hence the functions in (9) agree completely, including the regular coefficients that supply the four pairings.

For \(Q_7\), use EAAAA with E at infinity. Moving any finite A gives only AA collisions; their residues are the already fixed EAAA, EABA, and EACA functions and their Ward descendants. The infinity bound is \(O(z^{-2})\), since the lowest possible nonzero AE family is C of weight fourteen. Thus EAAAA agrees as a meromorphic function. Its regular, primary-projected coefficient supplies the fifth pairing. No full CE row or independent five-point ansatz is assumed.

## The two Wick pairings

For any primary A of even weight eight, invariance of the bilinear form gives

\[
\langle A_{(1)}E,Q\rangle=\langle E,A_{(13)}Q\rangle,
\qquad \operatorname{wt}(Q)=26.
\tag{10}
\]

First use a representative of \(Q_5\) such as \(:\partial^2B\,B:\). The exact noncommutative Wick formula evaluates the right side. Direct normally ordered terms at the final weight twenty are orthogonal to the primitive E. The integral terms use the known AB row followed by a B action. The largest primitive in AB is D of weight eighteen; its resulting product with B at output weight twenty is precisely \(B_{(9)}D\). This is fixed by (4). All other primitive outputs are earlier fields; composite AB outputs are AA descendants and stress products, whose nested contractions reduce to the six known rows and the already fixed higher AE/CC poles. Thus the entire pairing agrees.

For \(Q_6\), use the representative \(:BC:\) and the ordered Wick identity

\[
[A_\lambda :BC:]
=:[A_\lambda B]C:+:B[A_\lambda C]:
+\int_0^\lambda [[A_\lambda B]_\mu C]\,d\mu.
\tag{11}
\]

Again the direct normally ordered terms at weight twenty have zero E projection. In the integral, the largest primitive of AB is D, and its C action at output weight twenty is \(C_{(11)}D\), fixed by (5)–(6). The lower terms use only the already fixed rows, including CC at mode seven and the high AE poles where required. The explicit derivative of D in the AB simple pole changes only known scalar coefficients in this same CD-to-E projection. Therefore this pairing agrees as well.

Replacing either representative by its Virasoro-primary projection subtracts descendants whose pairings with \(A_{(1)}E\) are determined by the known higher AE poles. Equation (10) and the full Wick integral therefore supply the desired pairings with the actual \(Q_5,Q_6\), rather than merely with unprojected normal products. No sign of an odd-weight scalar block or positivity of such a block is used.

## Closure

All seven pairings of K with the common frame (2) vanish. Its Gram matrix is invertible, so \(K=0\). Equation (1) then fixes the simple pole as well. The complete AE and CC rows agree, and [the middle-row argument](e8-middle-row.md) fixes every BD mode. The further [middle elimination](e8-middle-high.md) supplies AF, BE, CD, CE, BF, and DD, including its explicitly treated fifth-mode resonance.

These are precisely the fifteen lower pairs required by [the highest-row lemma](e8-high-row.md), which supplies the other thirteen pairs. The proof therefore closes the generating-OPE comparison once the six initial rows and the stated regular PBW framework are in place. Its finite Gram construction is a uniqueness argument for rational functions and invariant pairings; it does not claim that every large rational matrix has been printed numerically.
