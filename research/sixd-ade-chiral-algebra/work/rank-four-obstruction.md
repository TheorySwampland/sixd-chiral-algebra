# Rank-four obstruction

Date: 2026-11-15. This note proves a conditional exclusion of the nonprincipal \(\mathcal W(2,3,4,5)\) branch and a positive finite Gram projection. The closure gap identified here is subsequently resolved by [the mixed calculation](rank-four-mixed.md) and [finite mode criterion](mixed-relation-route.md), combined in [the conditional A4 identification](rank-four-identification.md). The deductions await independent review.

## Physical setting

The \(A_4\) theory has primitive half-BPS degrees \(2,3,4,5\) and central charge

\[
c=4\cdot5^3-3\cdot5-1=484.
\]

Assume the exact ordinary character obtained from the A-series index and algebraic independence of the specified half-BPS Casimirs, in the sense explained in [rank three closure](rank-three-closure.md). Let \(B=\mathbb C[f_2,f_3,f_4,f_5]\) denote their polynomial subalgebra. No assertion that \(B\) exhausts the entire half-BPS ring is needed. This subalgebra controls the derivative-free products below, but does not automatically give independence of their jets.

The physical character gives dimensions \((1,0,1,2,4,6,11,16,29)\) through weight eight. Virasoro families with tops \(\mathbf1,W_3,U_4,W_5\) account for ten of the eleven states at weight six. The half-BPS monomial \(f_3^2\), independent of the already present \(f_2^3,f_2f_4\), supplies a primary \(X_6\). At weight seven these five families account for fifteen of sixteen states; \(:W_3U_4:\), with half-BPS top symbol \(f_3f_4\) independent of \(f_2^2f_3,f_2f_5\), supplies a primary \(X_7\). The resulting six Virasoro families have independent descendants and saturate the physical spaces through weight seven.

At weight eight their descendant dimensions are \(7+7+5+3+2+1=25\). The character has dimension 29, leaving four directions: two derivative-free candidates with top symbols \(f_3f_5,f_4^2\), and two relative-derivative candidates. The latter are the bilinear built from two weight-three fields with two derivatives, and the bilinear built from weight-three and weight-four fields with one derivative. Before Virasoro-primary completion their maximal R-filtration degrees are six and seven respectively.

## Exotic branch exclusion

[Hornfeck, hep-th/9212104](https://arxiv.org/abs/hep-th/9212104), Section 2, equations (2.12)–(2.15), gives two weight-eight null fields in the additional \(\mathcal W(2,3,4,5)\) solution. In the paper's notation they are

\[
N_8^{(1)}=P_8^{3,4},\qquad
N_8^{(2)}=P_8^{3,3}+\kappa_1P_8^{3,5}+\kappa_2P_8^{4,4},
\]

where

\[
\kappa_1=\frac{9(2c-1)(114+7c)}{8(c+10)(-870+533c+29c^2)}C_{33}^{4}C_{34}^{5},
\]

\[
\kappa_2=\frac{8(4-5c)(c+2)(114+7c)}{(22+5c)(-870+533c+29c^2)}.
\]

Here \(P_d^{i,j}\) starts with \((d-i-j)!^{-1}:\partial^{d-i-j}W_iW_j:\), and differs from it by descendants of lower-weight primary fields; this is Hornfeck's equation (2.1). The primitive generators can be taken in homogeneous half-BPS bases, allowing the degree-preserving product changes admitted by the problem.

If this branch were realized by the actual physical Casimir images, take its maximal R-degree-eight symbol and then reduce in \(B_8/(f_2B_6)\). A Virasoro-primary completion can contain higher-R terms than its initial derivative bilinear: for example, subtracting \(L_{-2}P_6^{3,3}\) can introduce \(f_2f_3^2\). This is why the quotient is essential. The saturation through weight seven ensures that all lower primary fields involved are already expressions in the specified generators; their relevant highest-R symbols lie in \(B\). All R-degree-eight contributions from their Virasoro descendants lie in \(f_2B_6\): ordinary derivatives preserve R-degree, while a descendant reaching R-degree eight must contain a stress-tensor factor. Consequently

\[
[P_8^{3,3}]_{R=8}=0,\quad
[P_8^{3,5}]_{R=8}=f_3f_5,\quad
[P_8^{4,4}]_{R=8}=f_4^2
\qquad\bmod(f_2).
\]

Thus the putative null relation requires

\[
\kappa_1 f_3f_5+\kappa_2 f_4^2=0
\]

in \(B_8/(f_2B_6)\). The two polynomial monomials remain independent, whereas at \(c=484\)

\[
\kappa_2=-\frac{2741309568}{1434782041}\ne0.
\]

This is a contradiction. The argument is invariant under allowed homogeneous changes of primitive generators. Consequently, once physical closure into the classified \(\mathcal W(2,3,4,5)\) ansatz is established, the exotic branch is excluded by the half-BPS ring. A proof of all derivative-product independence is not needed merely to exclude this branch.

## Finite Gram projection

The first weight-eight derivative direction can be controlled by an exact finite calculation. Normalize the physical weight-three field \(W\) and a weight-four Virasoro primary \(U\) to unit two-point norm, and put \(x=(C_{WWU})^2\).

No full two-dimensional unitarity assumption is needed to conclude \(x\geq0\). Given the exact low character and Casimir-product independence, \(V_4\) is spanned by \(\partial^2T,\partial W\), and the two half-BPS scalar images of \(f_2^2,f_4\). The first two derivative vectors have independent nonzero \(L_1\) images; the latter two are global primaries. Thus the entire global-quasiprimary subspace at weight four is the half-BPS subspace. In particular \(\Lambda=:TT:-\frac3{10}\partial^2T\) belongs to this subspace. Choose \(U\) as its orthogonal complement within the real half-BPS subspace, using the physical positive two-point form. Then \(L_1U=0\), \(L_2U=0\) by orthogonality to \(:TT:\), \(L_3U\in V_1=0\), and \(L_4U=0\) by orthogonality to vacuum derivatives. Hence \(U\) is Virasoro primary and remains the twist of an allowed homogeneous half-BPS generator. The standard half-BPS twist \(t_{ij}=\bar z_{ij}^{2}\) preserves the real unit-normalized scalar three-point coefficient, giving \(C_{WWU}\in\mathbb R\) and \(x\geq0\).

Let \(v_n\) be the coefficient of \(z^n\) in the vacuum Virasoro block for four weight-three external fields. Ward identities give

\[
v_2=v_3=\frac{18}{c},\quad
v_4=\frac{81}{5c}+\frac{4608}{5c(5c+22)},\quad
v_5=2v_4-\frac{18}{c}.
\]

The singular \(WW\) OPE is exhausted by the vacuum and \(U\) families because of the known spectrum through weight five and odd-spin self-coupling exclusion. Meromorphicity and crossing then fix

\[
G(z)=\langle W(\infty)W(1)W(z)W(0)\rangle
=1+\sum_{n\in\{0,2,3,4,5\}}A_n\bigl(z^{n-6}+(1-z)^{n-6}\bigr),
\]

where \(A_0=1,A_2=v_2,A_3=v_3,A_4=v_4+x,A_5=v_5+2x\). Write \(b_{h,n}\) for the level-\(n\) coefficient of the Virasoro block with internal weight \(h\), and let \(F=z^6G\). The norms of the primary projections in the weight-six and weight-eight \(WW\) channels are

\[
a_6=[z^6]F-v_6-xb_{4,2},\qquad
a_8=[z^8]F-v_8-xb_{4,4}-a_6b_{6,2}.
\]

The lower primary contributions are subtracted as full Virasoro blocks. The interpretation as the missing PBW direction uses the physical saturation through weight seven established above; the scalar coefficient by itself does not count all weight-eight primaries.

At \(c=484\), exact rational Gram-matrix evaluation gives

\[
a_6=\frac{4095479014x+51073547967}{24191899292},
\]

\[
a_8=\frac{732356527955292}{76057942263919}
+\frac{20643741}{1166398471}x>0\qquad(x\geq0).
\]

Thus the primary projection of the relative-derivative \(WW\) state is nonzero and outside the lower Virasoro families. Its R-degree-eight symbol vanishes modulo \((f_2)\), whereas the two newly available derivative-free primary completions have symbols \(f_3f_5\) and \(f_4^2\). The same quotient argument separates this new direction from those two fields. The mixed \(W_3W_4\) relative-derivative direction is still unproved.

The calculation is reproduced by `uv run research/sixd-ade-chiral-algebra/work/rank-four-gram.py`. The [script](rank-four-gram.py) constructs the Shapovalov matrices from Virasoro commutators and contracts their inverses with Ward vectors. The largest matrix is the seven-dimensional vacuum level-eight space. It checks the symmetry of each matrix, the independently known coefficients \(v_2,\ldots,v_5\), and inversion crossing \(G(z)=z^{-6}G(1/z)\); the displayed rational results were obtained by executing this script.

## Remaining closure gap

The exclusion does not establish the preceding closure hypothesis. Character equality allows a relation among proposed derivative composites to be compensated by additional cohomology states of the same weight. Hornfeck's classification presupposes an OPE ansatz exhausted by the listed generators and composites; invoking that classification before showing that the physical singular OPE coefficients lie in their span would assume the missing step.

In particular, \(N_8^{(1)}\) involves only a relative derivative, with no derivative-free top symbol to contradict the half-BPS ring. After the finite calculation above, the mixed weight-eight direction still needs to be shown independent, or replaced by another argument proving closure. A nonzero aggregate six-dimensional coefficient \(\lambda_{33\mathcal B[4,0]_0}^2\) alone would be insufficient: the same quantum-number sector receives composites containing stress tensors and weight-four fields. The Virasoro Gram projection above explicitly removes lower-module contributions rather than equating an aggregate six-dimensional coefficient with a PBW norm.

The supplied [Woolley source](../input/arxiv-2506.08094v2/source/6dWalgebra.tex), discussion following equations labelled `eq:B40extract2444` and `eq:B40extract3344`, explicitly describes such overlapping double- and triple-product contributions. No formula derived after assuming principal W-algebra strong generation is taken here as an unconditional physical identity.

## Positivity test that does not settle closure

In unit two-point normalization the exotic branch has

\[
x_{\mathrm{ex}}=(C_{33}^{4})^2
=\frac{12(c+2)(c+10)^2(5c-4)}{c(c+7)(2c-1)(5c+22)}.
\]

This follows from Hornfeck's Table II using the conversion from norms \(c/3,c/4\) to unit norm. At \(c=484\), it is approximately \(6.12730\), which is positive. Thus positivity of this lowest coupling alone cannot eliminate the exotic branch. The ring argument above gives a stronger exclusion, while retaining the physical closure gap.
