# Rank-five spectrum and coupling locus

Date: 2026-11-15. Status: finite physical saturation through weight nine away from one explicit coupling, and an exact two-channel determinant locating the zeros of the primitive weight-six raising coupling. The complete \(A_5\) identification is not claimed here. The deductions await independent review.

The [rank-five identification](rank-five-identification.md) now combines these calculations with the mode criterion, endpoint subalgebra, and quotient-module obstruction to obtain the conditional complete result. This note preserves the finite calculation and its own scope.

## Physical input and character

Retain the same exact A-series localization character, physical Ward identities, and independent Casimir expectation-value assignment as in [rank-four identification](rank-four-identification.md). For \(A_5\),

\[
c=4\cdot6^3-3\cdot6-1=845,
\qquad B=\mathbb C[f_2,f_3,f_4,f_5,f_6].
\]

The ordinary character through weight ten is

\[
(\dim V_h)_{h=0}^{10}=(1,0,1,2,4,6,12,17,31,48,80).
\]

Choose the weight-three, weight-four, and weight-five real unit-normalized Virasoro primary images \(W,U,V\) as in the rank-four argument, and put

\[
x=(C_{WWU})^2\geq0,\qquad y=(C_{WUV})^2\geq0.
\]

At weight six there are now two Virasoro-primary directions: the primary projection of \(:WW:\), and an independent primitive degree-six image. The lower Virasoro modules have dimension ten there; the independent symbols \(f_3^2,f_6\), modulo the already represented \(f_2^3,f_2f_4\), supply both remaining directions. At weight seven the lower modules have dimension sixteen and the independent symbol \(f_3f_4\), modulo \(f_2^2f_3,f_2f_5\), supplies the seventeenth. Thus normal-product saturation still holds through weight seven.

## Why multiplicity does not spoil the scalar calculation

For primaries \(X_\alpha\) with the same conformal weight, every Virasoro block is identical. A scalar four-point function depends on their aggregate coefficient

\[
\sum_{\alpha,\beta}C_{ij}^{\alpha}G_{\alpha\beta}C_{kl}^{\beta}.
\]

Consequently the two-dimensional weight-six primary space causes no new free parameter in the previously used scalar reconstructions: the \(WWWW\) correlator uses the total weight-six norm, and the \(WWUU\) correlator uses one total crossed coefficient. No individual weight-six coupling is inferred from that sum.

All the rational functions below are reconstructed from the actual low singular channels, their Virasoro Ward coefficients, crossing, and behavior at infinity. They do not import a principal W-algebra OPE. The physical R-selection rule separates odd and even channels throughout.

## Weight eight and nine projection

The identical weight-three correlator gives the aggregate weight-six norm

\[
A_6=\frac{8(6629085114145x+71518834439514)}{277251736244535}>0
\]

and the projected weight-eight norm

\[
A_8=\frac{33(2439330088312098865x+1030008459731653732869)}{3520416224557742692910}>0
\qquad(x\geq0).
\]

The mixed weight-three/weight-four correlator gives

\[
y=\frac{18092220}{5106563}x-\frac{12}{169},
\]

\[
M_{34,8}=\frac{2(174236738445-28690340939x)}{100096893897},
\]

\[
M_{34,9}=\frac{793431375903898001425289329x+7005336039720400205614304745}{1112797814919870944081841624}>0
\qquad(x\geq0).
\]

These coefficients subtract the complete lower Virasoro families. In particular the weight-nine subtraction includes the weight-eight mixed primary family with its calculated coefficient; it does not assume that primary is absent when its pairing vanishes.

The weight-three/weight-five correlator is equally tractable. Its singular mixed channels have weights four and six, with coefficients \(y\) and an aggregate \(Z_6\). Its crossed channels have weights zero, four, six, and eight, with aggregate coefficients at the repeated weights. Requiring the correlator \(\langle W(\infty)V(1)V(z)W(0)\rangle\) to decay as \(z^{-6}\) fixes

\[
Z_6=\frac{35713671}{14762572}y-\frac9{169}.
\]

The regular primary projections then have coefficients

\[
M_{35,8}=\frac{76456167025030793y+45663637259775264}{43358105662308528},
\]

\[
M_{35,9}=\frac{18087(946299552-44126251y)}{4460741385152}.
\]

The zeros of \(M_{34,8}\) and \(M_{35,9}\), after the relation between \(x\) and \(y\), coincide exactly:

\[
x=x_+:=\frac{174236738445}{28690340939}\approx6.0730103841,
\quad
y=\frac{946299552}{44126251}.
\]

### Saturation consequence

At weight eight, the known lower Virasoro families have dimension 27. The two derivative-free products with symbols \(f_3f_5,f_4^2\) give two new directions; the positive \(WW\) projection gives a third. Their independence uses the same maximal-R symbol modulo \(f_2B_6\) as in the rank-four argument. The mixed projection supplies the fourth whenever \(x\ne x_+\), since it has odd R-parity and the other three are even. Hence \(N_8=V_8\) for \(x\ne x_+\).

Assume this inequality for the following weight-nine count. The lower primary weights and multiplicities are \(0,3,4,5,6,6,7,8,8,8,8\). Their weight-nine descendants have dimension

\[
8+11+7+5+2\cdot3+2+4=43.
\]

The remaining five candidate directions are:

* Three derivative-free products with symbols \(f_3^3,f_3f_6,f_4f_5\). They are independent in \(B_9/(f_2B_7)\).
* The second relative derivative of \(WU\), whose projected coefficient \(M_{34,9}\) is strictly positive. Its R-degree-nine symbol vanishes modulo \(f_2B_7\), separating it from those three products.
* The first relative derivative of \(WV\), whose projected coefficient \(M_{35,9}\) is nonzero precisely away from \(x_+\). Its even R-parity separates it from the preceding four odd-parity directions.

This proves \(N_h=V_h\) for every \(h\leq9\) whenever \(x\ne x_+\), conditional on the physical inputs above. It does not infer that a state vanishes from a zero norm and does not require full two-dimensional unitarity.

## Primitive degree-six coupling determinant

There is also an exact way to separate the primitive weight-six raising coupling from the composite contribution. Let \(A\) be the primary projection of the regular \(WW\) product at weight six, and \(D\) the primary projection of the singular \(WV\) product at that weight. Their norms are the aggregate coefficients \(A_6,Z_6\) above.

The crossed inner product follows from a particularly small meromorphic correlator. Write \(p=C_{WWU}C_{WUV}\). Only the weight-four family contributes poles to

\[
K(z)=\langle V(\infty)W(1)W(z)W(0)\rangle.
\]

Its poles at zero and one and its \(z^{-2}\) decay determine

\[
K(z)=p\left(z^{-2}+z^{-1}+(1-z)^{-2}+(1-z)^{-1}\right)
=p\frac{1-z+z^2}{z^2(1-z)^2}.
\]

Subtracting the internal weight-four Virasoro block gives

\[
\langle A,D\rangle=\frac{179}{158}\,p.
\]

Thus their two-by-two Gram determinant is

\[
\begin{aligned}
\Delta_6
&=A_6Z_6-\left(\frac{179}{158}\right)^2xy\\
&=-\frac{6029(692621995x-18213888)(28690340939x-174236738445)}{41200911280093890838513}.
\end{aligned}
\]

Choose a unit-norm primitive half-BPS field \(Z\) of degree six orthogonal in the physical positive two-point form to the degree-six Casimir products \(f_2^3,f_2f_4,f_3^2\). It is Virasoro primary: all possible positive-mode pairings test those lower-field products or physical sectors with different R-charge. It is also orthogonal to \(A\), whose half-BPS symbol is a combination of the same products and whose other components have different R-charge. Since the primary space has dimension two, \(A,Z\) span it. The squared actual raising coupling \(\gamma^2=(C_{WVZ})^2\) is therefore

\[
\gamma^2=\frac{\Delta_6}{A_6}.
\]

This identifies the coupling of the actual primitive image, after an allowed triangular change of its homogeneous generator; it is not merely an aggregate norm.

The only zero loci are

\[
x=x_-:=\frac{18213888}{692621995}\approx0.0262970107,
\qquad x=x_+.
\]

Physical positivity of \(Z\) gives \(\gamma^2\geq0\), hence \(x_-\leq x\leq x_+\). Both \(x\) and \(y\) are nonzero throughout this interval. For \(x_-<x<x_+\), all three successive raising couplings producing weights four, five, and six are nonzero. This supplies the input needed by a recursive mode-closure argument if that argument can be established.

The first zero equals the principal \(W(2,3,4,5)\) coupling at this central charge, and the second equals the exotic one: substitution into

\[
x_{W_5}(c)=\frac{768(c+2)(c+23)}{c(5c+22)(7c+68)},
\qquad
x_{\rm ex}(c)=\frac{12(c+2)(c+10)^2(5c-4)}{c(c+7)(2c-1)(5c+22)}
\]

at \(c=845\) gives \(x_-,x_+\). These endpoint labels use [Hornfeck, hep-th/9212104](https://arxiv.org/abs/hep-th/9212104), Tables I–II after unit normalization. The determinant calculation itself was independent of those formulas.

## Remaining boundary

At \(x_-\), physical saturation through weight nine is still proved, but the primitive weight-six field is not obtained by the \(WV\) singular OPE. At \(x_+\), that raising coupling and both mixed derivative projections vanish; this identifies a precise endpoint requiring a mode argument or further physical information. Neither endpoint is excluded by the calculation here.

Scalar correlators suffice through weight nine because the repeated primary weights enter only through aggregate blocks and each new relative-derivative direction can be separated by R-degree or parity. At weight ten, several proposed new directions share R-degree and parity: in particular the second relative derivatives of \(WV\) and \(UU\) both have maximal R-degree eight, while first relative derivatives of \(WZ\) and \(UV\) have R-degree nine. Proving all of their independence is likely to require mixed Gram matrices, or a mode-closure argument avoiding direct saturation. Positivity of individual scalar coefficients would not prove the needed independence.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/rank-five-spectrum.py`. The [script](rank-five-spectrum.py) reuses the Virasoro commutator/Shapovalov implementation from the earlier mixed-channel script, changes the physical charge to 845, reconstructs the three scalar correlators, verifies their inversion crossing, and prints every projection and the factored determinant above. It verifies the coincidence of the two mixed zero loci and matches both determinant zeros to the separately quoted endpoint formulas. The script was executed successfully.
