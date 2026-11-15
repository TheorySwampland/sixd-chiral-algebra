# E8 weight-twelve self row from mixed correlators

The fixed \(AA\) and \(AB\) data determine the complete meromorphic \(ABBB\) and \(BBBB\) correlators, where \(A,B\) have weights eight and twelve. The mixed function isolates the \(BB\) coupling to the primitive field of weight eighteen. The following weight-twenty Gram subtraction also isolates the primitive weight-twenty coupling. Both are strictly nonzero.

These are new deductions dated 2026-11-15, pending independent review. The inputs are the physical PBW spectrum, Virasoro Ward identities, and the direct correlator data in [e8-aabb-result.json](e8-aabb-result.json) and [e8-aaab.md](e8-aaab.md). No principal E8 structure constant is imported.

## Fixed input and shared channel

Use \(c=29768\), unit-normalized real primary fields \(A,B,C\) of weights \(8,12,14\), and

\[
a=C_{AAA},\qquad x=C_{AAB},\qquad y=C_{AAC},
\qquad A_2=a^2,\quad X_2=x^2,\quad Y=y^2.
\]

All three are nonzero on the physical branch. Let \(P,Q\) be the composite primary directions of weights sixteen and eighteen chosen in the \(AA\) decomposition, and let \(D\) be the primitive weight-eighteen direction orthogonal to \(Q\). Write

\[
n_{16}=(C_{AAP})^2,\qquad n_{18}=(C_{AAQ})^2,\qquad
d_{18}=(C_{ABD})^2.
\]

The previous calculations give \(n_{16},n_{18},d_{18}>0\). They also give

\[
t_h=\sum_\alpha C_{AA}^{h,\alpha}C_{BB}^{h,\alpha},
\qquad
r_h=\frac{\sum_\alpha C_{AA}^{h,\alpha}C_{AB}^{h,\alpha}}{ax},
\]

where \(r_{18}=\rho\) refers to the \(Q\) direction because \(C_{AAD}=0\).

For the new mixed correlator, define

\[
k_h=\frac1{ax}
\sum_\alpha C_{AB}^{h,\alpha}C_{BB}^{h,\alpha}.
\]

The already fixed values are

\[
k_8=r_{12},\qquad
k_{12}=\frac{r_{12}t_{12}}{X_2},\qquad
k_{14}=\frac{r_{14}t_{14}}Y,\qquad
k_{16}=\frac{r_{16}t_{16}}{n_{16}}.
\]

The remaining shared even primary weights below twenty-four are eighteen, twenty, and twenty-two. The odd-weight \(AB\) composite primaries cannot couple to the identical \(BB\) pair, so they do not enter this correlator. Multiplicity at an even weight is retained through the summed coefficient \(k_h\); no unproved one-dimensionality is assumed.

## Mixed reconstruction

Consider

\[
G(z)=\frac{\langle B(\infty)B(1)B(z)A(0)\rangle}{ax}.
\]

Its zero-channel singular terms have total intermediate weight below twenty and use the Ward-block pairs \((12,12),(12,8)\). Its one-channel terms have weight below twenty-four and use \((8,12),(12,12)\). The complete shared primary weights are \(8,12,14,16,18,20,22\); only the first five can contribute to the zero-channel poles.

The lowest shared infinity channel has weight eight, so \(G(z)=O(z^{-8})\). The seven infinity cancellation equations form a rank-three system for \(k_{18},k_{20},k_{22}\). The known lower data satisfy all remaining consistency equations, and the solution is unique.

The exact rational reconstruction obeys both complete covariance identities:

\[
G(z)=z^{-20}G(1/z),\qquad
G(z)=(z-1)^{-24}G\!\left(\frac z{z-1}\right).
\]

The new mixed products are approximately

| Weight | \(k_h\) |
| --- | --- |
| 18 | \(0.1591416501254489\) |
| 20 | \(3.023881770574370\) |
| 22 | \(10.05968117024585\) |

Every exact rational value is recorded in [e8-abbb-result.json](e8-abbb-result.json); the decimal table is only for scale.

## Primitive weight-eighteen coupling

At weight eighteen the \(Q\) contribution to \(k_{18}\) is already known:

\[
\frac{C_{ABQ}C_{BBQ}}{ax}
=\frac{\rho t_{18}}{n_{18}}.
\]

Consequently

\[
\frac{C_{ABD}C_{BBD}}{ax}
=k_{18}-\frac{\rho t_{18}}{n_{18}},
\]

and division by the independently nonzero \(d_{18}\) gives

\[
(C_{BBD})^2
=\frac{A_2X_2}{d_{18}}
\left(k_{18}-\frac{\rho t_{18}}{n_{18}}\right)^2.
\]

The exact result is

\[
\boxed{
(C_{BBD})^2=
\frac{
870698263255602228133528094770495928812823431136663236953378892109313
}{
291615817355561470537041590151552286825993694013895034906240676542968750000
}
>0.
}
\]

Its value is approximately \(2.985771729226803\times10^{-6}\). The full weight-eighteen \(BB\) spectral coefficient is

\[
b_{18}=\frac{t_{18}^2}{n_{18}}+(C_{BBD})^2.
\]

No general positivity statement about arbitrary VOA descendants is needed for this subtraction; the constituent norms and the resulting rational number are explicit.

## Weight-twelve self correlator

The singular \(BB\) channel has the vacuum and the even primary weights \(8,12,14,16,18,20,22\). Its first five nonvacuum spectral coefficients are now fixed:

\[
b_8=\frac{t_8^2}{A_2},\qquad
b_{12}=\frac{t_{12}^2}{X_2},\qquad
b_{14}=\frac{t_{14}^2}{Y},\qquad
b_{16}=\frac{t_{16}^2}{n_{16}},\qquad
b_{18}=\frac{t_{18}^2}{n_{18}}+(C_{BBD})^2.
\]

Keep \(b_{20},b_{22}\) as aggregate primary norms. For

\[
F_B(z)=\langle B(\infty)B(1)B(z)B(0)\rangle,
\]

the complete principal-part reconstruction is

\[
F_B(z)=1+\sum_{w=0}^{23}q_w
\left[z^{w-24}+(1-z)^{w-24}\right].
\]

Ward blocks express every \(q_w\) linearly in \(1,b_8,\ldots,b_{22}\). Inversion gives a rank-two system for the two remaining aggregate norms. Its unique solution makes

\[
F_B(z)=z^{-24}F_B(1/z)
\]

hold identically as a rational function. The new values are

\[
b_{20}\approx0.0002445817207563983,\qquad
b_{22}\approx0.00009485495128328264.
\]

The exact fractions and all lower \(b_h\) are in the result JSON. These aggregate coefficients specify the complete self correlator; they do not by themselves specify a basis-resolved \(BB\) OPE in the multiplicity spaces at weights twenty and twenty-two.

## Weight-twenty primitive subtraction

The [weight-twenty Gram calculation](e8-weight20-gram.md) uses the now fixed five correlators \(AAAA,AAAB,AABB,ABBB,BBBB\). The \(AA\) and \(AB\) primary projections at weight twenty span the two lower-generator composite directions, with nonzero exact Gram determinant. Their Schur complement in the three-by-three \(AA,AB,BB\) Gram matrix therefore isolates the primitive weight-twenty field \(E\).

It gives

\[
\boxed{
(C_{BBE})^2=
\frac{
5014699196649908693374491629735809979895511984855705707412222397065485017590583837241
}{
20870262424336450507431771425631327184504345176839226164856791440570886274251014269531250
}
>0.
}
\]

Its value is approximately \(0.0002402796426173518\). The exact determinant identity between the full Gram determinant and the composite determinant times this Schur complement was checked.

The same [Gram calculation](e8-weight20-gram.md) also treats weight twenty-two. The \(AB\) channel has an odd primary at weight twenty-one, so its level-one descendant must first be subtracted from the \(AB\) diagonal entry. After that subtraction, the \(AA\), \(AB/(ax)\), and \(BB\) primary projections at weight twenty-two have a positive, nonsingular Gram matrix. The PBW primary space there has dimension three and no new primitive generator. These projections therefore furnish a full composite-primary basis for the next comparisons. The exact matrix and the positive weight-twenty-one coefficient are in [e8-weight20-gram-result.json](e8-weight20-gram-result.json).

## Generation consequence and limit

The fixed coefficient

\[
(C_{BB}^{A})^2=b_8
=\frac{
101266978004530346581746940467231959323805309760192121
}{
13186034786142845541146680909098424273894074381995904000000
}
>0
\]

puts \(A\) in the subalgebra generated by \(T,B\). Since \(T,A\) already weakly generate \(V_{E_8}\), the weight-twelve field is another single seed:

\[
V_{E_8}=\langle T,B\rangle_{\mathrm{vertex}}.
\]

The new nonzero primitive couplings also allow the alternative raw fields \(B_{(5)}B\) and \(B_{(3)}B\) for weights eighteen and twenty, respectively. This does not assume that a general universal algebra with seed weight twelve has been classified.

No full principal E8 identification follows from these four-point functions alone. The remaining generating rows and their multiplicity spaces still require comparison or propagation.

## Exact execution

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-abbb.py
~~~

The [script](e8-abbb.py) reads the fixed AABB data, reconstructs both functions with [the cached exact Ward solver](virasoro-block-fast.py), solves the two linear systems, verifies all three full rational covariance residuals, subtracts the weight-eighteen composite direction, and writes [the exact result](e8-abbb-result.json).

The recorded run completed in approximately two seconds. All residuals vanished, and the independently determined \(b_8\) agreed with the previously fixed \(AB\to B\) square by cyclic three-point symmetry.
