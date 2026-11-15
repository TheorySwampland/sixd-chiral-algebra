# Conditional rank five identification from finite data

The finite correlator and mode arguments establish both target clauses for \(A_5\), under the same exact physical index, Casimir-product, Ward-identity, and mathematical classification inputs used for the lower-rank results. This proof does not use the general tensor-branch linking response in [physical PBW independence](physical-pbw-theorem.md). Its two exceptional coupling values are excluded by a smaller subalgebra and a finite module obstruction. The synthesis, dated 2026-11-15, awaits independent review.

## Coupling and spectrum

Write \(T,a,b,c,d\) for primary fields of weights \(2,3,4,5,6\), obtained by triangular changes of the actual Casimir images. The central charge is \(845\). Let \(N_h\) be their normal-product span. The [spectrum calculation](rank-five-spectrum.md) proves low-weight saturation and gives

\[
x=(C_{aab})^2\geq0,\qquad
y=(C_{abc})^2=\frac{18092220}{5106563}x-\frac{12}{169}.
\]

Let \(A\) and \(D\) be the weight-six primary projections of \(:aa:\) and \(a_{(1)}c\). Their exact Gram determinant is

\[
\Delta_6=-\frac{6029(692621995x-18213888)(28690340939x-174236738445)}{41200911280093890838513}.
\]

The norm of \(A\) is strictly positive for \(x\geq0\). Its orthogonal complement in the two-dimensional weight-six primary space isolates the primitive-six raising coefficient. Therefore that coefficient vanishes exactly at

\[
x_-=\frac{18213888}{692621995},\qquad
x_+=\frac{174236738445}{28690340939}.
\]

The nonnegative Gram condition here is a restricted consequence of six-dimensional unitarity. Both projected states have even R-parity and holomorphic weight six. Their global-primary Schur components are six-dimensional conformal primaries: the nonholomorphic special conformal generators would lower the nonnegative Hodge operator and thus annihilate them, while the holomorphic one is \(L_1\). For a symmetric-traceless Lorentz component, \(\ell=h-R\) is even. Its twisted two-point coefficient has the same positive sign as the physical coefficient, because the polarization factor is \((-1)^\ell\). Orthogonal physical components therefore give a positive Gram matrix in this sector. No positive-definite form on the whole two-dimensional algebra is assumed.

It follows that \(x_-\leq x\leq x_+\). Throughout this interval the first two raising couplings \(\alpha=C_{aab}\), \(\beta=C_{abc}\) are nonzero. The third, \(\gamma\), is nonzero in the interior. Alternatively, the endpoint test \(\Delta_6=0\) alone identifies \(\gamma=0\) without a positivity inference: the two-dimensional physical primary space is nondegenerate and \(A\) has nonzero norm.

## Interior closure

For \(x\ne x_+\), the physical scalar correlators prove \(N_h=V_h\) for \(h\leq9\), and hence for \(h\leq8\). On the open interval \(x_-<x<x_+\), the three raising couplings are nonzero. The [rank-five mode criterion](rank-five-closure.md) consequently puts every generating singular OPE coefficient in \(N\). It needs saturation only through weight eight, together with the physically established lower \(ab\) channel.

The remaining possibilities are the two endpoints. They are not discarded merely because a projected norm vanishes.

## The upper endpoint

At either endpoint, \(\gamma=0\). The [endpoint subalgebra argument](rank-five-endpoint.md) derives

\[
\alpha\,C_{bb}^{d}=\frac45\beta\gamma,
\]

and uses an iterate identity to remove the primitive \(d\) from the \(cc\) weight-six channel as well. A seed-pole version of the rank-four mode criterion then proves that the lower fields \(T,a,b,c\) form a closed vertex subalgebra \(B\), despite the extra ambient primitive-six field.

At \(x_+\), the classified lower algebra is the exotic \(W(2,3,4,5)\) branch. Its weight-eight null relation contradicts the independence of \(f_3f_5\) and \(f_4^2\), modulo \(f_2\) times lower Casimir products, exactly as in the rank-four exclusion. The presence of the ambient \(f_6\) cannot repair a relation made solely from the four lower generators. Thus \(x_+\) is impossible.

## The lower endpoint

At \(x_-\), the lower closed algebra \(B\) has the principal W5 OPE at charge 845. Only its dimensions through weight eight are needed; global simplicity at this auxiliary parameter is not assumed.

The lower-generator normal expressions have dimensions \(11,16,29\) at weights six, seven, and eight. Their independence follows from the same Casimir and finite Gram arguments as before, restricted to the lower fields. At \(x_-\), the mixed relative-derivative projections are nonzero. The primitive-six state can be chosen orthogonal to \(B_6\). Its Virasoro descendants at relative levels one and two are nondegenerate and orthogonal to \(B_7,B_8\), since positive Virasoro modes preserve \(B\). The ambient dimensions \(12,17,31\) give the matching upper bounds on \(B_6,B_7,B_8\). Thus these dimensions are exact.

The quotient module \(M=V/B\) has a nonzero top class \(\phi\) of weight six and dimensions \((1,1,2)\) at weights six through eight. Its even R-parity forces the cubic charge \(W_0\phi=0\), where \(W\) is the weight-three current in the conventional normalization. The first two Virasoro levels exhaust those quotient spaces, forcing

\[
W_{-1}\phi=W_{-2}\phi=0.
\]

The [minimal-module argument](rank-five-minimal-module.md) supplies the details and the universal cubic commutator identity

\[
[W_2,W_{-2}]-2[W_1,W_{-1}]=2L_0.
\]

The left side annihilates \(\phi\), while the right side is \(12\phi\ne0\). This contradiction excludes \(x_-\). It uses neither a full minimal-module character nor a formula obtained by dividing by the vanishing cubic charge.

## Full vertex algebra

Every physical coupling lies in the open interval, where generating OPE closure has been derived. The supplied [BRvR index section](../input/arxiv-1404.1079v2/source/sections/S41_index.tex) records uniqueness of the crossing solution with weights \(2,3,4,5,6\) and absence of additional principal A-series vacuum nulls at the physical charge. Taking those mathematical reference results as inputs, the actual OPE gives a conformal homomorphism from the simple principal algebra at \(k=-7\).

Simplicity makes the homomorphism injective. Its PBW character equals the assumed exact physical character at every weight, making it surjective. Hence

\[
V_{A_5}\cong\mathcal W_{-7}(\mathfrak{sl}_6,f_{\mathrm{prin}}).
\]

The actual Casimir images strongly generate because the primary field changes are triangular in lower normal products and derivatives. All higher OPEs and relations follow from the conformal isomorphism. This is a conditional full rank-five conclusion, not a bounded-character agreement.

The general A-series still needs an argument selecting the principal universal parameter and its finite seed OPEs, as isolated in [the universal reduction](universal-a-route.md). The finite endpoint method gives one way of enforcing that selection at low rank; an induction to all ranks is not claimed here.
