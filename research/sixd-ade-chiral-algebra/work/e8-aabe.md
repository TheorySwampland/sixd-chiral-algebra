# E8 weight-twenty resonance from two mixed correlators

The \(AAAE\) and \(AABE\) correlators fix the quantum coupling \(C_{ACE}\) to the primitive weight-twenty field, including its sign relative to the independently normalized \(C_{BBE}\). They also determine \(C_{ADE}\) and \(C_{BCE}\), where the field weights are

\[
\operatorname{wt}(A,B,C,D,E)=(8,12,14,18,20).
\]

This is a new derivation dated 2026-11-15, pending independent review. It uses the physical PBW spectrum, the previous direct mixed data, and Virasoro Ward blocks. No principal E8 OPE coefficient is supplied.

## Normalization and vanishing

Choose unit-normalized real primary fields and set

\[
a=C_{AAA},\quad x=C_{AAB},\quad y=C_{AAC},
\quad e=C_{ABD},\quad g=C_{BBE},\quad f=C_{ACE}.
\]

Choose signs so that \(a,x,y,e,g>0\). The direct calculations and the gradient comparison prove the required nonvanishing. In particular, \(g^2\) is the positive Schur complement in [the weight-twenty Gram calculation](e8-weight20-gram.md).

The primitive \(E\) is orthogonal to the two lower-generator primary composite directions of weight twenty. The regular \(AA\) and \(AB\) coefficients at that weight lie in this composite span. Therefore

\[
C_{AAE}=C_{ABE}=0.
\]

These vanishings are consequences of the chosen physical primitive decomposition, rather than extra OPE assumptions.

## The \(AAAE\) function

The [separate exact reconstruction](e8-aaae.md) gives

\[
\frac{\langle A(\infty)A(1)A(z)E(0)\rangle}{yf}
=\frac{z^2-z+1}{z^{14}(1-z)^2}.
\]

For its normalized shared primary products \(r_h^{AE}=C_{AA}^{h}C_{AE}^{h}/(yf)\), the entries needed below are

\[
r_{14}^{AE}=1,\qquad
r_{16}^{AE}=\frac{263543}{216567},\qquad
r_{18}^{AE}=\frac{555837510607688}{1214570996478315}.
\]

The weight-sixteen and weight-eighteen entries refer to the composite directions \(P,Q\) already fixed by the \(AA\) channel. At weight eighteen the orthogonal primitive \(D\) has zero \(AA\) coefficient.

## Mixed function and complete singular channel

Consider

\[
F(z)=\frac{\langle E(\infty)A(1)A(z)B(0)\rangle}{xg}.
\]

Use the invariant unknowns

\[
t_E=\frac{af}{yg},\qquad
v_D=\frac{eC_{ADE}}{xg},\qquad
v_{BC}=\frac{yC_{BCE}}{xg}.
\]

Let \(r_h^{AB}=C_{AA}^{h}C_{AB}^{h}/(ax)\), with \(r_{18}^{AB}=\rho\), and let \(n_{16},n_{18}\) be the positive composite \(AA\) norms from [e8-aaab.md](e8-aaab.md).

The zero channel has \(AB\) poles of total weight below twenty. Its only nonzero primary coefficients are

\[
\begin{aligned}
s_{14}&=r_{14}^{AB}t_E,\\
s_{16}&=\frac{Yt_Er_{16}^{AB}r_{16}^{AE}}{n_{16}},\\
s_{18}&=v_D+\frac{Yt_E\rho r_{18}^{AE}}{n_{18}},
\end{aligned}
\qquad Y=y^2.
\]

The first two omitted \(AB\) channels, of weights eight and twelve, vanish because of \(C_{AAE}=C_{ABE}=0\). The two weight-eighteen directions \(Q,D\) have both been included.

The one channel is the singular \(AA\) OPE, with coefficients

\[
t_{12}=1,\qquad t_{14}=v_{BC}.
\]

The weight-eight term vanishes by \(C_{ABE}=0\), and no composite is singular in \(AA\). These lists exhaust the physical primary channels in both expansions.

The corresponding block pairs are \((8,20),(8,12)\) at zero and \((12,20),(8,8)\) at one. The rational function has no polynomial ambiguity. Its infinity \(AE\) channel starts at \(C\), so \(F(z)=O(z^{-2})\), and interchange of the two middle \(A\) fields requires

\[
F(z)=z^{-8}F(1/z).
\]

The full rational covariance identity and the forbidden \(z^{-1}\) coefficient form a rank-three linear system in \(t_E,v_D,v_{BC}\). It has the unique solution

\[
\boxed{
t_E=
\frac{20147978087579321530035416838948529577178472906250}
{16899530211975102548113821723196850167557103036767}>0,
}
\]

\[
v_D=
\frac{192656919653954224043459104339244095107522}
{216333024617879490847981740447002462171267}>0,
\qquad
v_{BC}=-\frac{422831592049909875}{1963166586643447606}<0.
\]

All coefficients in this linear solve are fixed rational numbers. No division by an unknown coupling or exceptional solution branch is involved.

## Quantum coupling

The normalized resonance invariant gives

\[
f^2=t_E^2\,\frac{Yg^2}{a^2}.
\]

Substitution yields

\[
\boxed{
(C_{ACE})^2=
\frac{
13947346722347232722525902267067938050895949648164544763661077566400
}{
10705430253033345759939776145597350520495748878222548090225315210914741
}
}
\]

or approximately \(0.001302829161714010\). Since \(a,y,g>0\), the positive value of \(t_E\) also fixes \(f>0\). Thus the \(A_{(1)}C\) and \(B_{(3)}B\) primitive weight-twenty components have the same sign in this normalization.

The other two squares follow without another correlator:

\[
(C_{ADE})^2=v_D^2\,\frac{x^2g^2}{e^2},
\qquad
(C_{BCE})^2=v_{BC}^2\,\frac{x^2g^2}{Y}.
\]

Their exact positive rational values are stored in [e8-aabe-result.json](e8-aabe-result.json). The relative signs are \(C_{ADE}>0\) and \(C_{BCE}<0\) in the stated convention.

These values close the stated weight-twenty resonance. They do not identify every remaining singular generating row of the E8 algebra.

## Exact execution

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aabe.py
~~~

The [script](e8-aabe.py) reads the independently computed self, mixed, and Gram data; constructs both complete principal parts; solves the rank-three system; verifies the full rational inversion identity and the forbidden infinity coefficient; and writes the exact coupling data. The recorded run completed in approximately \(0.15\) seconds. Both residuals vanished exactly.
