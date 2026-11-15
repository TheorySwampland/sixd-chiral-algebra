# E8 AAAC correlator and weight-twenty projection

The complete correlator with three weight-eight fields and one weight-fourteen field is now fixed by the previously determined \(AA\) and \(AB\) data. It determines \(C_{8,14}^{14}\) and the projections of the \(AC\) OPE onto the \(AA\) composite directions at weights sixteen, eighteen, and twenty. No new free parameter survives in this correlator. Other directions of the full \(AC\) OPE remain unmeasured.

This is a new exact calculation dated 2026-11-15, pending independent review. It retains the physical PBW spectrum, Virasoro Ward identities, and primitive normalization used in [the self reconstruction](e8-direct-self.md), [AAAB calculation](e8-aaab.md), and the fixed [AABB result](e8-aabb-result.json). No principal W-algebra OPE coefficient is an input.

## Complete common channel

Let \(A,B,C\) be the unit-normalized primitive Virasoro primaries of weights \(8,12,14\), at central charge \(29768\). Set

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC}.
\]

The previously established primitive couplings are nonzero. Consider

\[
G(z)=\langle A(\infty)A(1)A(z)C(0)\rangle.
\]

The singular \(AC\) channel at zero has maximal output weight twenty-one. Its common primary directions with the \(AA\) pair occur at weights

\[
8,\ 12,\ 14,\ 16,\ 18,\ 20.
\]

For the last three weights, let \(S_h\) denote the Virasoro-primary projection of the \(AA\) OPE coefficient at weight \(h\), after removing every lower primary family, and let \(P_h=S_h/\sqrt{n_h}\), where \(n_h=\langle S_h,S_h\rangle\). These directions are chosen first in their respective primary spaces. The primitive fields at weights eighteen and twenty can be chosen orthogonal to lower normal-product states and hence have zero \(AA\) coefficient. At weight twenty, any other composite direction can likewise be chosen orthogonal to \(S_{20}\). Odd-spin primary exchange vanishes in an identical \(AA\) OPE. Thus these additional directions do not enlarge the common channel list.

Divide all spectral products by \(ay\), and write

\[
r_h=\frac{C_{AA}^{h}C_{AC}^{h}}{ay}.
\]

Then \(r_8=1\). Cyclicity and the already fixed signed \(AB\to C\) coefficient give

\[
r_{12}=v:=\frac{x\,C_{AC}^{B}}{ay}
=\frac{x\,C_{AB}^{C}}{ay}
=\frac{296617117444518209260916807}
{787069005584171911405520625}.
\]

The unknown products are \(r_{14},r_{16},r_{18},r_{20}\). In particular \(r_{14}=C_{ACC}/a\).

## Rational reconstruction

The zero-channel Ward blocks use external pairs \((8,8)\) and \((8,14)\), and pole exponents \(h-22\). The one-channel blocks use pairs \((14,8)\) and \((8,8)\), and pole exponents \(h-16\). There is no polynomial ambiguity because the smallest shared infinity family has weight eight, so \(G(z)=O(z^{-8})\).

Canceling the seven possible coefficients \(z^{-1},\ldots,z^{-7}\) gives a rank-four exact linear system for the four unknown products. It has a unique solution for any input \(v\). The resulting compact formula is

\[
\boxed{
\frac{G(z)}{ay}
=
\frac{
\sigma^7-\frac{912569}{126750}\sigma^4\delta
+\left(v+\frac{20962117135768732}{2673595466056125}\right)\sigma\delta^2
}{
z^{14}(1-z)^8
},
\qquad
\sigma=z^2-z+1,\quad\delta=z^2(1-z)^2.
}
\]

The exact rational identities

\[
G(z)=z^{-22}G(1/z),
\qquad
G(z)=(z-1)^{-16}G\!\left(\frac{z}{z-1}\right)
\]

both hold identically, including before the fixed value of \(v\) is substituted. These checks concern the complete meromorphic functions.

At the fixed input, the products are

\[
\begin{aligned}
r_{14}&=
\frac{32044452630541475975929520861721}
{140574086877346302186710987627500},\\
r_{16}&=
\frac{504577338959681960434174539269800552448}
{80335945412228884320021356314202221875},\\
r_{18}&=
\frac{110121705799220082167057374196479279285847772017270156817408}
{5818533443291575562979838964770486711291903179314397603125},\\
r_{20}&=
\frac{24025201240937003140953208949804892710474760393800554621345950954174238566237471936}
{1063515175791653720228132706013689538112219260111183199109504444610369909689453125}.
\end{aligned}
\]

Thus \(C_{ACC}=a\,r_{14}\), with its relative sign fixed. Its square is approximately \(2.037362243652463\times10^{-5}\); the exact rational value is retained in [the result file](e8-aaac-result.json).

## Weight-twenty AA norm

Let \(p_h\), \(0\leq h<16\), be the already fixed singular coefficients of the \(AAAA\) correlator. Its regular coefficient at total intermediate weight twenty is

\[
\sum_{h=0}^{15}p_h\binom{19-h}{4}.
\]

Subtract the vacuum Ward block and the lower primary-family blocks:

\[
n_{20}
=
\sum_{h=0}^{15}p_h\binom{19-h}{4}
-\mathcal B_{0,20}
-\sum_{h\in\{8,12,14,16,18\}}
n_h\,\mathcal B_{h,20-h}.
\]

Here \(n_8=a^2,n_{12}=x^2,n_{14}=y^2\), the blocks have both external pairs \((8,8)\), and \(n_{16},n_{18}\) are the previously determined composite norms. This gives

\[
n_{20}=
\frac{15556224392941210046932473193824302136013973571961788980153144454523499695521261462586945939053}
{38165585490715169547690865476169359957692764166492177675339681423234329348229736359563702000}
>0.
\]

The norm is approximately \(407.5982116591842\). The script also records its exact affine expression before substituting \(Y=y^2\).

The normalized \(AC\) projections are therefore fixed:

\[
\bigl(C_{AC}^{P_h}\bigr)^2
=\frac{a^2y^2r_h^2}{n_h},
\qquad h=16,18,20.
\]

Their numerical sizes are

| AA composite direction | Squared AC projection |
| --- | --- |
| \(P_{16}\) | \(1.129731908067546\times10^{-5}\) |
| \(P_{18}\) | \(3.166391779294165\times10^{-6}\) |
| \(P_{20}\) | \(7.342050963158369\times10^{-7}\) |

All exact fractions, including the normalized products and norms, are in [e8-aaac-result.json](e8-aaac-result.json). Choosing \(a,y\) and the \(AA\) couplings to \(P_h\) positive also fixes these three projection signs to be positive.

## Remaining AC direction

This correlator does not determine components orthogonal to the \(AA\) primary projection. Below weight twenty-two, the physical primary spaces relevant to the \(AC\) channel have the following additional directions:

* At weight eighteen, the primitive degree-eighteen field.
* At weight twenty, the primitive degree-twenty field and the \(AB\) composite direction orthogonal to \(S_{20}\).
* At weight twenty-one, the odd-spin primary built from one derivative of the distinct fields \(A,B\).

The weight-twenty-one direction has zero \(AA\) coupling by Bose symmetry. The two weight-twenty components require a mixed Gram projection to separate them. Consequently an \(ACCA\) reconstruction must retain the corresponding unmeasured spectral contributions; the three squared projections above are not the total \(AC\) spectral coefficients at weights eighteen and twenty.

## Reproduction

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aaac.py
~~~

The [script](e8-aaac.py) uses the fixed AABB JSON and the signed AAAB products, builds exact Ward blocks with [the fast Gram routine](virasoro-block-fast.py), solves the rank-four linear system, verifies both full crossings, derives \(n_{20}\), and writes all exact output to its result JSON. It also checks that the supplied \(AC\to B\) square agrees with the fixed \(AB\to C\) square under cyclicity. The complete execution took approximately \(0.67\) seconds. No calculation remains running.
