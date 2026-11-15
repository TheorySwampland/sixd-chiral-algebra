# E8 primary Gram matrix at weight twenty-five

The actual weight-twenty-five primary projections of \(AB\) and \(AC\) are independent. Their exact two-by-two Gram matrix has positive first principal minor and positive determinant, so they give a basis of the full two-dimensional primary space. This is a direct coefficient calculation from the fixed \(AABB,AABC,ACCA\) correlators, not an inference from the character alone.

The calculation is dated 2026-11-15 and awaits independent review. It retains the physical PBW and correlator inputs already established in the unit. No new correlator or principal-W coefficient is used.

## Basis and normalization

Let \(A=w_8\), \(B=w_{12}\), \(C=w_{14}\), with

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},
\qquad A_2=a^2,\quad X_2=x^2,\quad Y=y^2.
\]

All three normalization factors are nonzero. Define

\[
U=\frac{\Pi_{25}(A_{(-6)}B)}{ax},
\qquad
V=\frac{\Pi_{25}(A_{(-4)}C)}{ay},
\]

where \(\Pi_{25}\) subtracts every lower Virasoro family. The defining negative products are respectively \(:\partial^5A\,B:/5!\) and \(:\partial^3A\,C:/3!\).

The PBW primary count at weight twenty-five is two. The \(AB\) and \(AC\) sectors contribute one direction each, through

\[
\frac{q^{20}}{1-q},\qquad \frac{q^{22}}{1-q}.
\]

The identical \(AA\) and \(BB\) sectors have only even relative-primary levels. The triple-\(A\) contribution begins \(q^{24}/[(1-q^2)(1-q^3)]\), so it has no relative-level-one primary. There is no primitive generator of weight twenty-five. This establishes the dimension but does not assume that the specific vectors \(U,V\) are nonzero or independent.

## Complete lower-family subtraction

The three matrix entries come from the following zero-channel expansions.

| Pairing | Fixed correlator | Ward pairs | Zero-channel exponent |
| --- | --- | --- | --- |
| \(AB\)-\(AB\) | \(AABB\) | \((12,8),(12,8)\) | \(h-20\) |
| \(AC\)-\(AC\) | \(ACCA\) | \((14,8),(14,8)\) | \(h-22\) |
| \(AB\)-\(AC\), divided by \(xy\) | \(AABC/(xy)\) | \((8,12),(8,14)\) | \(h-22\) |

The already established primary data through weight twenty-two are accepted from [e8-weight20-gram-result.json](e8-weight20-gram-result.json), [e8-aabc-result.json](e8-aabc-result.json), and [e8-acca-result.json](e8-acca-result.json). Only the new weights twenty-three, twenty-four, and twenty-five are extracted recursively.

For each channel, if \(R_h\) is its raw Laurent coefficient, the aggregate primary coefficient is

\[
S_h=R_h-\sum_{\Delta<h}
S_\Delta\,\mathcal B_{\Delta,h-\Delta}.
\]

At a weight with several primaries, \(S_\Delta\) is their complete spectral pairing. Since those primaries have the same Virasoro block, this aggregate is exactly what descendant subtraction requires; no basis choice inside the multiplicity space is needed.

The computation includes the odd weight-twenty-one primary, the entire weight-twenty-three aggregate, and the entire weight-twenty-four aggregate before extracting weight twenty-five. In particular, it does not replace the latter by only one previously named composite.

For regular \(AABB\) coefficients, only the known one-channel principal part contributes:

\[
R_w^{AB,AB}
=\sum_{p<24}b_p
\binom{24-p+(w-20)-1}{w-20}.
\]

The analogous \(AABC\) formula uses the AA bound sixteen and \(w-22\). For \(ACCA\), the script extracts the same coefficients directly from its fixed rational function using the binomial expansion of its \((1-z)^{-28}\) denominator. This avoids rebuilding a large vacuum Gram matrix or performing a symbolic infinite series.

The final normalization is

\[
g_{11}=\frac{S_{25}^{AB,AB}}{A_2X_2},
\qquad
g_{22}=\frac{S_{25}^{AC,AC}}{A_2Y},
\qquad
g_{12}=\frac{S_{25}^{AB,AC}/(xy)}{A_2}.
\]

The oriented mixed coefficient is retained with its sign.

## Exact certificate

The resulting matrix has

\[
g_{11}=
\frac{
25430796012376198036051422393041017301688432674517531817283587108158732645711869114946483728384
}{
5874171793360371760950858085305499296262520278627482917040174581955691179656982421875
},
\]

\[
g_{12}=
-\frac{
372946873945127772919952638084026661950027378071046719126338696362634417731584
}{
6322685063091443658298318024881600827738820166709678282025510406494140625
},
\]

\[
g_{22}=
\frac{
4215772130730439354406149060228760579001020162753459439812292489571075279861884023124992
}{
12786997592484624092434248800890148401248677673724191991729143946295928955078125
}.
\]

Its determinant is the strictly positive rational number

\[
\boxed{
\det G_{25}=
\frac{
3995565862735404777074122442930829556269174382427521649907219738769914706019054227189709417510394965960131472332413093640326278006341822840832
}{
2799345087580114494975611232763914541581719011612180447357025663162142896395450764106841144029368367917708785533905029296875
}>0.
}
\]

The Schur complement is also explicitly positive:

\[
g_{22}-\frac{g_{12}^2}{g_{11}}
=
\frac{
68806897220991349627417017839107830548599966304738559622726082647594790178700990087168
}{
208700471461066636511803468834916443481008602158610554311133991916912756659375
}>0.
\]

The identity \(\det G_{25}=g_{11}(g_{22}-g_{12}^2/g_{11})\) holds exactly. Thus \(U,V\) are nonzero and independent. Together with the physical primary count, they span the entire primary space at weight twenty-five.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-boundary25-gram.py
~~~

The [script](e8-boundary25-gram.py) uses the common exact [fast Ward-block helper](virasoro-block-fast.py) for all three channels. It accepts the unchanged lower data, computes only the new primary coefficients at twenty-three through twenty-five, checks the positive determinant and Schur identity, and writes [e8-boundary25-gram-result.json](e8-boundary25-gram-result.json).

The JSON includes the full matrix, determinant, Schur complement, and all three channels' intermediate primary coefficients at weights twenty-three and twenty-four, so the lower-family subtraction is traceable. The executed calculation completed in approximately \(1.73\) seconds. No further weight extension is included.
