# E8 correlator with the degree-twenty primitive

The \(AAAE_{20}\) correlator has a unique normalized rational form:

\[
\boxed{
\frac{\langle A(\infty)A(1)A(z)E(0)\rangle}{yf}
=\frac{z^2-z+1}{z^{14}(1-z)^2},
}
\]

where \(A=w_8\), \(C=w_{14}\), \(E=w_{20}\), \(y=C_{AAC}\), and \(f=C_{ACE}\). In particular, the normalized common-channel products at weights sixteen and eighteen are

\[
\boxed{
r_{16}=\frac{263543}{216567},\qquad
r_{18}=\frac{555837510607688}{1214570996478315}.
}
\]

These products supply the composite subtraction data used in [the subsequent \(AABE\) calculation](e8-aabe.md). The present correlator fixes ratios to \(yf\), not the magnitude of \(f\). The derivation is dated 2026-11-15 and awaits independent review; it retains the physical PBW, primitive normalization, and nonzero-gradient inputs already established in the unit.

## Channel input

Use unit-normalized real Virasoro primaries at \(c=29768\). Choose \(E\) orthogonal to all lower-generator composite and descendant states, as in [the weight-twenty Gram calculation](e8-weight20-gram.md). The regular coefficients \(A_{(-5)}A\) and \(A_{(-1)}B\) lie in that lower-generator subspace, so

\[
C_{AAE}=C_{ABE}=0.
\]

The gradient edge \(A_{(1)}C\to E\) has nonzero primitive coefficient, so \(f\ne0\). The established \(AA\to C\) edge gives \(y\ne0\). Thus normalization by \(yf\) is legitimate.

Let

\[
r_h=\frac1{yf}\sum_\alpha
C_{AA}^{\alpha_h}C_{AE}^{\alpha_h},
\qquad r_{14}=1,
\]

where the sum includes every primary of weight \(h\). Identical \(AA\) exchange excludes odd primary weights. The possible shared singular \(AE\) weights are

\[
14,16,18,20,22,24,26.
\]

Multiplicities at the higher weights are retained in the aggregate \(r_h\). In the singular \(AA\) channel only the weight-fourteen family contributes: the weight-eight and weight-twelve terms vanish by the orthogonality relations above.

## Rational function

Write the normalized correlator as \(G(z)\). Its principal part at one is fixed by the weight-fourteen primary and its first descendant:

\[
G(z)\big|_{z\sim1}
=\frac1{(1-z)^2}+\frac{13}{1-z}.
\]

The descendant factor is the level-one Ward block

\[
\mathcal B_{14,1}\bigl((20,8),(8,8)\bigr)
=\frac{(14+20-8)(14+8-8)}{2\cdot14}=13.
\]

At zero the largest pole is fourteen, with leading coefficient one. The lowest allowed infinity channel is also weight fourteen, so \(G(z)=O(z^{-14})\). Meromorphy consequently gives

\[
G(z)=\frac{P_2(z)}{z^{14}(1-z)^2}.
\]

The three conditions are

\[
P_2(0)=1,\qquad P_2(1)=1,\qquad
14P_2(1)-P_2'(1)=13.
\]

They force \(P_2(z)=1-z+z^2\), proving the displayed compact expression. No local conformal block above level one is needed for this rational reconstruction.

The result obeys both required full covariance identities:

\[
G(z)=z^{-28}G(1/z),\qquad
G(z)=(z-1)^{-16}G\!\left(\frac z{z-1}\right).
\]

These identities were checked as exact rational functions.

## Ward decomposition

The zero-channel block pairs are \((8,8)\) and \((8,20)\). The compact function has

\[
z^{14}G(z)
=1+\frac{z}{(1-z)^2}
=1+\sum_{n\geq1}n z^n.
\]

At each even intermediate weight \(w\geq16\), subtract all previously determined primary families:

\[
r_w=(w-14)-
\sum_{\substack{h<w\\h=14,16,\ldots}}
r_h\,
\mathcal B_{h,w-h}\bigl((8,8),(8,20)\bigr).
\]

For example,

\[
r_{16}=2-\mathcal B_{14,2},
\qquad
r_{18}=4-\mathcal B_{14,4}-r_{16}\mathcal B_{16,2}.
\]

At every odd weight from fifteen through twenty-seven, the same subtraction gives zero, as required by identical-field exchange. All seven odd-level checks pass exactly.

As a distinct reconstruction check, start with six unknown products \(r_{16},\ldots,r_{26}\), build every singular Ward coefficient through weight twenty-seven, and cancel the thirteen terms \(z^{-1},\ldots,z^{-13}\) at infinity. This exact linear system has rank six and gives the same unique products. Its complete principal-part sum agrees with the compact function.

The full exact list through weight twenty-six is stored in [e8-aaae-result.json](e8-aaae-result.json). The rational function is independent of \(c\) once the channel gap is imposed; its decomposition into Virasoro families depends on \(c\), and the displayed products use the physical charge \(29768\).

## Reproduction and interface

Run

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e8-aaae.py
~~~

The [script](e8-aaae.py) derives all seven products, checks the stored import constants, all odd-level Ward residuals, the rank-six infinity system, the principal-part reconstruction, and both full covariance identities. It completed in less than one second with the exact fast Ward-block helper.

The immediate interface **normalized_products()** returns the dictionary of normalized aggregate products at \(14,16,\ldots,26\), without recomputing Gram matrices. **correlator()** returns the compact normalized rational function. These are the inputs used by the next mixed reconstruction.
