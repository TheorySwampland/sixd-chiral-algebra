# E7 degree twelve field and boundary projection

The selected E7 low-coupling data determine the complete rational functions with external fields \(DAAA\) and \(DAAB\), where \(D\) is the normalized primitive field of weight twelve orthogonal to the \(AA\) composite. These functions fix the projections of the \(AD\) boundary coefficients onto the \(AA\) relative-four-derivative direction at weight sixteen and the \(AB\) relative-two- and three-derivative directions at weights sixteen and seventeen. They also determine \(C_{ADD}\).

This calculation retains the inputs of [e7-parameter-selection.md](e7-parameter-selection.md) and the finite Jacobi contraction in [e7-jacobi-low.json](e7-jacobi-low.json). It uses no principal-W OPE coefficient. New deductions dated 2026-11-15 await independent review.

## Unit primitive convention

The fields \(A,B,C\) have weights \(6,8,10\), unit two-point functions, and the selected real couplings \(x=C_{AAB}>0\), \(y=C_{AAC}>0\), \(u=C_{ABB}>0\). Let

\[
g=C_{ABD}>0,\qquad h=C_{ACD},\qquad
i=C_{BBD},\qquad j=C_{BCD}.
\]

At weight twelve, let \(e_1=v_{AA}\) and \(e_2=(u/x)v_{AB}\), with Gram entries \(G_{11},G_{12},G_{22}\) as in the parameter-selection note. Set

\[
K=G_{22}-G_{12}^2/G_{11}>0,
\qquad D=\frac{e_2-(G_{12}/G_{11})e_1}{\sqrt K}.
\]

Then \(C_{AAD}=0\) and

\[
g^2=\frac XU K
=\frac{1746375686755703993548407073865728}{717178735878417708074435133633711375}.
\]

The \(AC\) column of the same Gram space fixes \(h\); the \(BB\) column fixes \(i\). The regular weight-twelve coefficient of \(AABC\), together with the \(AB/BC\) contraction fixed in the finite Jacobi calculation, fixes \(j\). Thus none of these four couplings requires an uncomputed higher OPE.

All radical factors are isolated in \(x,y,u,g\). The [JSON record](e7-degree-twelve.json), under `low_coupling`, gives the rational quantities \(g^2\), \(yh/(xg)\), \(xui/g\), and \(yuj/g\). The implementation also preserves the Gram projections used to obtain them.

## Three sextic insertions

For

\[
H(z)=\langle D(\infty)A(1)A(z)A(0)\rangle,
\]

the only singular primary families are \(B\) and \(C\), with coefficients \(xg\) and \(yh\). The weight-six family vanishes because \(C_{AAD}=0\); the vacuum family vanishes for the same two-point reason. The known Gram data give

\[
\frac{yh}{xg}=\frac{3697245}{5374444}.
\]

The sum of the principal parts at zero and one therefore fixes the whole rational function. Its covariance \(H(z)=z^{-6}H(1/z)\) holds exactly. This covariance is automatic for arbitrary values of the two displayed channel products, so it is not used to determine their ratio.

After subtracting all lower Virasoro families, the primary-channel coefficients of \(H/(xg)\) are

| Weight | Coefficient |
| --- | --- |
| 12 | \(1448247517032591/450810528037051\) |
| 14 | \(440610248001211102013392868393/168388083416885236549055674018\) |
| 16 | \(21111408983156685744512003863859412930711/18141874348463158698689024972785262926280\) |

At weight sixteen this gives the pairing of the \(AD\) coefficient with the primary projection of the regular \(AA\) coefficient \(A_{(-5)}A\). Its leading composite is the relative-four-derivative \(AA\) direction. The displayed quantity is a projection against that mode-defined vector, not a coefficient against an independently unit-normalized composite.

## Two sextic insertions and one octic

For

\[
J(z)=\langle D(\infty)B(1)A(z)A(0)\rangle,
\]

the origin channels are \(6,8,10\), with products \(ag,xi,yj\). At one the complete singular \(AB\) channels are weights \(8,10,12\), with products \(ug,vh\), and the full weight-twelve \(AB/AD\) contraction. The omitted weight-six channel would contain \(C_{AAD}=0\).

The known low products and

\[
J(z)=(1-z)^{-8}J\left(\frac z{z-1}\right)
\]

fix the weight-twelve contraction uniquely. The entire covariance identity then holds exactly. In the normalization \(J/(g/u)\), the weight-twelve coefficient is

\[
\frac{159168511032790448719013196546099008}{862370869870677550047451429718433841875}.
\]

Subtracting the known \(AA\) composite contribution from this contraction determines

\[
uC_{ADD}
=\frac{8323298084636819620387099118231633222528}{43450088752459094771989063159436005453108125}.
\]

For the regular \(AB\) channel, use \(w=1-z\), so that the ordered correlation function is \(\langle D(\infty)A(1)A(w)B(0)\rangle\). Its weight-fourteen and fifteen primary families are subtracted before extracting weights sixteen and seventeen. The resulting ordered block coefficients, still divided by \(g/u\), are

\[
q_{16}=-\frac{596952411157314745343701444042390757267591478055738684306}{213629780955080025351835117724545225729049543810271020234375},
\]

\[
q_{17}=-\frac{3707585824953991156020650915105999643}{955257824443755771890440121882938734500}.
\]

These are the projections against the primary parts of \(A_{(-3)}B\) and \(A_{(-4)}B\), respectively, with the ordering and phase convention specified next. All intervening primary coefficients and the exact rational function are stored in the JSON record.

## Odd-primary phase

The raw weight-seventeen number above is an ordered Virasoro-block coefficient. To convert it to a Gram pairing using the two-point matrix \(N_{PQ}=\langle P(\infty)Q(0)\rangle\) and OPE vectors defined by \(A(z)B(0)\) and \(A(z)D(0)\), exchange the first and third entries of the corresponding three-point function. The factor is

\[
(-1)^{h_A+h_D+h}=(-1)^h.
\]

Thus the two-point Gram pairing at weight sixteen equals \((g/u)q_{16}\), while at weight seventeen it equals \(-(g/u)q_{17}\). Keeping the ordered block convention throughout gives the same result without a separate sign change. This phase does not affect the even-weight Gram calculations used for parameter selection.

## Scope and reproduction

These projections supply the indicated composite directions in the boundary rows. They do not assert that those directions alone exhaust the weight-sixteen or seventeen primary spaces. The companion propagation argument must combine them with its other available projections and mode relations.

Run `uv run research/sixd-ade-chiral-algebra/work/e7-degree-twelve.py`. It reconstructs the unit primitive data from the stored Gram and Jacobi inputs, verifies both rational covariance identities, subtracts every lower primary family recursively, and regenerates [e7-degree-twelve.json](e7-degree-twelve.json). The script was executed successfully; no principal E7 structure constant is an input.
