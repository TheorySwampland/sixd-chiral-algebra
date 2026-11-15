# The E6 BD row from composite projections

The singular OPE of the primary fields \(B=w_6\) and \(D=w_9\) is completely determined. Its two-dimensional primary spaces at weights thirteen and fourteen are resolved by exact Gram matrices of the \(AB\) and \(AC\) composite directions. The same calculation determines the primitive coupling \(C_{CDD}\). These direct quantum data use the completed \(AC\), \(AD\), and \(BC\) rows and the physical PBW spectrum; no principal-W coefficient is inserted. New deductions dated 2026-11-15 await independent review.

## Basis and complete channel

Use the unit primary fields \(A,B,C,D\) of weights \(5,6,8,9\), with

\[
g=C_{AAB}>0,\qquad j=C_{AAC}>0,\qquad e=C_{ABD}>0,\qquad q=C_{ACD}>0.
\]

The values and signs are fixed in [the seed calculation](e6-quantum.md) and [the AC row](e6-ac-row.md). Define ordered composite primary states

\[
P_h=\operatorname{pr}_{\mathrm{primary}}(A_{(10-h)}B),\qquad
Q_h=\operatorname{pr}_{\mathrm{primary}}(A_{(12-h)}C).
\]

The odd primary spaces relevant to the singular \(BD\) OPE have dimensions one at weights \(5,9,11,12\) and two at weights \(13,14\). Thus a complete primary-channel basis is

\[
A,\ D,\ P_{11},\ P_{12},\ (P_{13},Q_{13}),\ (P_{14},Q_{14}).
\]

The last two pairs are genuine bases, as shown by the nonzero Gram determinants below. There is no new primitive generator in these weights. The ordering in \(P_h,Q_h\) is retained so that odd interchange signs cannot be mistaken for independent normalization choices.

## One additional mixed function

Consider

\[
H(z)=\frac{\langle D(\infty)C(1)B(z)A(0)\rangle}{gq}.
\]

Its origin singular channels are \(A,D\), with normalized coefficients \(1,\Lambda\), where

\[
\Lambda=\frac{eC_{CDD}}{gq}.
\]

Its channels at one are the complete \(BC/AD\) contractions of weights \(6,8,10,12\). The lower two are fixed by \(eb/(gq)\) and \(k/g\), where \(b=C_{BBC}\), \(k=C_{BCC}\). The higher two, computed from the completed rows, are

\[
p_{10}=\frac{42419197234638257}{577901104800831000},\qquad
p_{12}=\frac{161188603152510499548378037844922797}{82596040105935983367822921069750000}.
\]

The weight-twelve contraction includes both composite directions and the primitive \(E_{12}\) direction. It is evaluated by the exact Gram matrix and the primitive ratio \(C_{ADE}=9jC_{BCE}/(8e)\), so no channel is omitted.

The smallest \(BD\) channel at infinity is \(A\), giving \(H(z)=O(z^{-2})\). This fixes

\[
\Lambda=-\frac{85778873231179236611299601}{596221119370785201439536000}.
\]

Equivalently \(C_{CDD}=(gq/e)\Lambda\). The resulting function reproduces all already known \(BD\) coefficients through weight ten in the infinity expansion. The script also reconstructs \(p_{10},p_{12}\) by temporarily treating them as unknowns and verifies their exact equality with the completed \(BC\) and \(AD\) rows.

Under inversion,

\[
z^{-12}H(1/z)=\frac{\langle A(\infty)C(1)B(z)D(0)\rangle}{gq}.
\]

Its regular primary coefficients supply the missing \(AC/BD\) pairings at weights thirteen and fourteen. The \(AB/BD\) pairings are obtained from the already known \(DABB\) function of [the AD calculation](e6-ad-row.md).

## Resolving the composite space

The \(AB/AB\), \(AB/AC\), and \(AC/AC\) contractions are extracted from the fixed \(ABBA\), \(BCAA\), and \(ACCA\) rational functions. At weights thirteen and fourteen, subtract every lower Virasoro family before extracting the new primary coefficient. All fields of the same primary weight share the same Virasoro block, so these coefficients determine the full two-by-two Gram matrix in the basis

\[
\left(P_h,\frac jg Q_h\right).
\]

For ordered block contractions, the matrix is \((-1)^{11-h}\) times the invariant bilinear Gram matrix. This common sign is included when solving for the \(BD\) coefficient vector. It matters at weight fourteen; it does not affect either determinant. The determinants are

\[
\begin{aligned}
\det G_{13}&=\frac{539323448124294081414646914440030846976}{30310069009156191971730546431680015625},\\
\det G_{14}&=\frac{1145969437443939384514527019788288}{5755202106163908345187631828125}.
\end{aligned}
\]

Both are nonzero. The script retains every matrix entry and both projection vectors as exact rational numbers. The corresponding one-dimensional projections at weights eleven and twelve are treated with the same ordering convention. Their values agree between the two independent mixed functions, using the already determined \(AC\) composite ratios.

## Complete singular coefficients

The primary part of \(B(z)D(0)\) is fixed by the following table. Each field of weight \(h\) appears at pole order \(15-h\).

| Primary | Coefficient |
| --- | --- |
| \(A\) | \(e\) |
| \(D\) | \(g\,1865890223338449947/6114408774202696500\) |
| \(P_{11}\) | \(ge\,2412263009/898133103\) |
| \(P_{12}\) | \(ge\,50793516943/86220777888\) |
| \(P_{13}\) | \(ge\,1350017720800255/3972703087632384\) |
| \(Q_{13}\) | \(ej\,3131052833467/725740425216\) |
| \(P_{14}\) | \(ge\,76636690/531548163\) |
| \(Q_{14}\) | \(0\) |

Virasoro Ward identities determine every descendant coefficient, completing the entire singular \(BD\) row. The vanishing \(Q_{14}\) coefficient is a result of the exact two-dimensional projection, not an omitted primary channel. Conversion to the raw recursive strong generators uses the known triangular corrections.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/e6-bd-row.py`. The [script](e6-bd-row.py) reconstructs the new mixed function, checks its crossed contractions against the completed rows, extracts the primary Gram matrices and projection vectors, and prints the exact coefficient table above. It reuses the existing exact Virasoro block routine and fixed earlier correlators. It was executed successfully.

This closes one of the six additional base-row comparisons in [the propagation criterion](e6-seed-propagation.md). The primitive \(C_{CDD}\) and the explicit composite coefficients are also available for the remaining \(AE\) and \(BE\) calculations. Full E6 identification still requires those remaining rows and the stated propagation argument.
