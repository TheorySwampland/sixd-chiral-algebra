# The E6 AC row and a weight twelve projection

The complete singular OPE of the primary weight-five and weight-eight E6 generators is fixed by one mixed rational correlator and the already known seed data. The calculation also determines the weight-twelve overlap between the \(BC\) output and the \(AA\) composite, which is needed to isolate the remaining primitive generator. A second correlator supplies additional \(CC\) projection data. These are direct quantum calculations using the physical PBW spectrum and Virasoro Ward identities, with no principal-W structure constants as input. New deductions dated 2026-11-15 await independent review.

## Convention and complete channel list

Use the unit-normalized primary fields \(A,B,C,D\) of weights \(5,6,8,9\), at \(c=3750\), and the fixed couplings of [e6-quantum.md](e6-quantum.md):

\[
g=C_{AAB}>0,\qquad j=C_{AAC}>0,\qquad e=C_{ABD}>0,
\qquad a=C_{BBB},\qquad b=C_{BBC}.
\]

The odd primary spaces through weight twelve have weights \(5,9,11,12\), each with multiplicity one. Define unnormalized composite primaries

\[
P_h=\operatorname{pr}_{\mathrm{primary}}\bigl(A_{(10-h)}B\bigr),
\qquad h=11,12.
\]

The projection subtracts the already known lower Virasoro families. Thus \(P_{11}\) comes from \(:AB:\), while \(P_{12}\) comes from a first-derivative \(AB\) composite. The complete singular primary-channel list for \(AC\) is therefore

\[
A,\quad D,\quad P_{11},\quad P_{12}.
\]

The order in the definition of \(P_h\) matters at weight twelve. To avoid phase assumptions about composite primaries, the calculation retains ordered three-point contractions. In particular, the numbers extracted below from the \(ABBA\) block expansion are block coefficients, not an independently imposed positive Hermitian normalization of \(P_{12}\).

## Mixed rational reconstruction

Let \(k=C_{BCC}\), \(q=C_{ACD}\), and consider

\[
F(z)=\frac jg\langle B(\infty)C(1)A(z)A(0)\rangle.
\]

Its singular channels at zero are \(B,C\), with block coefficients \(jb\) and

\[
K=\frac{j^2k}{g}.
\]

At one, the channels are \(A,D,P_{11},P_{12}\), with coefficients \(j^2,Q,R_{11},R_{12}\), where

\[
Q=\frac{ejq}{g}.
\]

The \(R_h\) are the corresponding ordered composite contractions, including the common factor \(j/g\). This definition fixes their sign without selecting a phase for a unit composite field.

The smallest possible \(AB\) channel at infinity has weight five, so \(F(z)=O(z^{-4})\). Cancellation of the first three inverse powers at infinity gives

\[
\begin{aligned}
Q&=\frac98K+\frac{1289974920503469664}{179504433087475660125},\\
R_{11}&=\frac{171211494340784727485744}{6783067565139697962901875}-\frac{48635}{48304}K,\\
R_{12}&=\frac{395556}{207251}K-\frac{97276113657500512}{7268335893996328125}.
\end{aligned}
\]

Exchanging the two identical \(A\) fields requires

\[
F(z)=(1-z)^{-12}F\!\left(\frac z{z-1}\right).
\]

After the preceding substitutions its residual is exactly

\[
-\frac{z(31479019635375K+35361601792)(z-2)(7z^2-22z+22)}{251832157083000(z-1)^8}.
\]

It follows that

\[
K=-\frac{35361601792}{31479019635375},\qquad
\frac ka=-\frac{10511936419336}{11642524821165}.
\]

The remaining coefficients are

\[
\begin{aligned}
Q&=\frac{2718990036611072}{459090621707098875},\\
R_{11}&=\frac{11730827607642537856}{444820484303213191875},\\
R_{12}&=-\frac{1635642443898848}{105338201362265625}.
\end{aligned}
\]

The full identical-field crossing identity then holds, not only its expansion through a cutoff. The value of \(k/a\) also follows from the separate \(BCBC\) computation; no such value was supplied to this reconstruction.

## Complete AC singular OPE

The regular terms of the fixed \(ABBA\) correlator give the ordered primary-block coefficients

\[
n_{11}=\frac{1763222554522958144}{1643269762984305625},\qquad
n_{12}=\frac{500394254428992}{89802388203125}.
\]

Both are nonzero, so each one-dimensional composite channel is detected. The \(AC\) coefficient of \(P_h\), defined in the fixed \(AB\) order above, is \((g/j)R_h/n_h\). Indeed the two block coefficients have the same \(BA\) three-point factor on the left, so their ratio is the ratio of the \(AC\) and \(AB\) output coefficients. This argument also handles the odd interchange sign at weight twelve.

Consequently the complete primary coefficients of the singular \(AC\) OPE are

| Primary | Coefficient in \(A(z)C(0)\) |
| --- | --- |
| \(A\) | \(j\) |
| \(D\) | \(q=(g/(ej))Q\) |
| \(P_{11}\) | \((g/j)\,4238/172431\) |
| \(P_{12}\) | \(-(g/j)\,961/344862\) |

In particular,

\[
q^2=\frac{439381615935488}{120813321501868125}.
\]

Every descendant coefficient is fixed by Virasoro Ward identities. Since the channel list is exhaustive through the maximal singular-output weight twelve, this determines the entire singular row, not just its primitive projection. Conversion to the raw recursive field \(C=A_{(1)}A\) used in [the propagation argument](e6-seed-propagation.md) uses only its already known triangular lower-field correction.

## Projection needed for the BC row

The regular expansion of \(F\) at zero gives two useful additional contractions. After subtracting lower Virasoro families, the weight-ten and weight-twelve coefficients are

\[
Z_{10}=\frac{3705631407797937024}{122687435784958191875},\qquad
Z_{12}=\frac{8261564173999648315575052288}{157842969573958329296483534375}.
\]

Let \(S\) be the unit weight-ten \(AA\) primary and \(s=C_{AAS}\). Then

\[
Z_{10}=\frac jg\,sC_{BCS}.
\]

Let \(P_{AA}=\operatorname{pr}_{\mathrm{primary}}(A_{(-3)}A)\) and \(P_{BC}=\operatorname{pr}_{\mathrm{primary}}(B_{(1)}C)\), both at weight twelve. The second contraction is

\[
(P_{AA},P_{BC})=\frac gj Z_{12}.
\]

It is a contraction in the whole even weight-twelve primary space, rather than a chosen primitive coefficient. Combined with the previously known \(AA/BB\) Gram matrix and the independently computed \(BC\) norm and \(BC/BB\) overlap, it allows the primitive weight-twelve component to be isolated.

## Additional CC projection data

The completed \(AC\) row fixes the origin principal parts of

\[
G(z)=\langle A(\infty)C(1)C(z)A(0)\rangle.
\]

Its crossed channels are the vacuum and the full even primary spaces of weights \(6,8,10,12,14\). The weight-six product is already fixed by \(gk\). The remaining four coefficients are uniquely determined by the required \(O(z^{-8})\) decay:

\[
\begin{aligned}
jC_{CCC}&=\frac{7065090771663344}{2918558788423419375},\\
sC_{CCS}&=\frac{348982133863783926528}{13666273392136508365625},\\
p_{12}^{AA,CC}&=\frac{75872440457288482205991312929974423936}{803666834398626375685997454466688078125},\\
p_{14}^{AA,CC}&=\frac{205708294969402122383230182482459918201952}{1930266310178353169974254800326536097811875}.
\end{aligned}
\]

The last two quantities aggregate the entire same-weight primary spaces. The resulting rational function satisfies \(G(z)=z^{-16}G(1/z)\) identically. These projections are additional data for later row propagation; they are not presented as a complete independent \(CC\) OPE.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/e6-ac-row.py`. The [script](e6-ac-row.py) uses the existing exact Virasoro block routine, fixed seed constants, and the stated primary-channel lists. It solves the mixed rational constraints, extracts both composite channels and regular projections, and checks the full crossing identities. It was executed successfully. The reference principal-W constants are not an input.
