# Conditional rank four identification

Both clauses of the target hold for \(A_4\), conditional on the exact physical A-series localization character, the standard Casimir expectation-value assignment, and the stated mathematical classification and simplicity results. The proof combines low-weight physical saturation, a mixed-correlator calculation, and a finite mode criterion. Physical strong generation is a conclusion. This synthesis, dated 2026-11-15, awaits independent review.

## Input

Let \(V=V_{A_4}\), with the actual cohomology and local sector fixed by [the problem](../input/91-sixd-ade-chiral-algebra.md). Retain the following inputs explicitly.

* The stress tensor has charge \(c=484\), and the exact physical ordinary character is

    \[
    \operatorname{ch}V=\prod_{d=2}^{5}\prod_{m\geq0}(1-q^{d+m})^{-1}.
    \]

    Its interpretation as an ordinary character follows from the parity argument in [physical completeness](physical-completeness.md); the localized index is not derived anew here.

* The specified half-BPS Casimirs have algebraically independent expectation values \(f_2,f_3,f_4,f_5\) on tensor moduli. This supplies the polynomial subalgebra \(B=\mathbb C[f_2,f_3,f_4,f_5]\). No classification or exhaustion of the entire half-BPS ring is required.

* Use the ordinary SCFT Ward identities, R-selection rules, and the nondegenerate pairing after physical null removal. Real half-BPS primary fields have positive physical two-point norms. The low-weight character permits primary choices of weights three, four, and five by permitted triangular changes of the Casimirs.

* Use the generic \(W(2,3,4,5)\) classification at \(c=484\): the principal branch and the additional branch with the stated weight-eight null relation. The latter is given in [Hornfeck, hep-th/9212104](https://arxiv.org/abs/hep-th/9212104), Section 2 and Tables I–II; the distinction is also recorded in the supplied [BRvR index section](../input/arxiv-1404.1079v2/source/sections/S41_index.tex). The same supplied source states that the principal A-series algebra at the physical charge has no additional vacuum nulls. These mathematical reference results are retained as inputs.

## Low weight foundation

Choose unit-normalized primary fields \(a,b,c\) of weights \(3,4,5\). Let \(N_h\) be the span of all normally ordered derivative expressions in \(T,a,b,c\). The calculations in [rank four obstruction](rank-four-obstruction.md) establish

\[
N_h=V_h\quad(0\leq h\leq7),\qquad \dim V_8=29.
\]

The new directions at weights six and seven are supplied by the independent half-BPS symbols \(f_3^2\) and \(f_3f_4\). At weight eight, six lower Virasoro families account for 25 states. The independent symbols \(f_3f_5,f_4^2\) give two further directions. A positive exact Gram projection of the relative-derivative \(aa\) state gives a third. Therefore \(\dim N_8\geq28\).

The potentially missing direction is the relative-derivative \(ab\) state. It has odd R-parity, whereas the three other new directions are even. This separation follows from physical R-selection rules, without requiring an independent charge-conjugation symmetry assumption.

Put

\[
x=(C_{aab})^2,\qquad y=(C_{abc})^2.
\]

The [mixed-correlator calculation](rank-four-mixed.md), using only established physical singular channels and Virasoro Ward identities, gives

\[
y=\frac{999185}{283662}x-\frac{15}{121},
\qquad
a_8^{\rm mix}=\frac{143270607168-23382327859x}{40692732696}.
\]

The coefficient \(a_8^{\rm mix}\) is the pairing of the mixed primary projection with its reflected state, after subtracting the complete lower Virasoro families. The calculation is reproducible by [rank-four-mixed.py](rank-four-mixed.py).

## Closure at every coupling

There are two cases.

If \(a_8^{\rm mix}\ne0\), the mixed projection is nonzero and independent of the previously constructed 28 directions, so \(N_8=V_8\). Every independent singular coefficient of the generators has weight at most eight. The weight-nine simple pole in the spin-five self-OPE is fixed by skew symmetry from those lower coefficients. Thus all generator singular OPEs close in \(N\).

If \(a_8^{\rm mix}=0\), the coupling is fixed to

\[
x=x_*:=\frac{143270607168}{23382327859},\qquad
y=\frac{399684915}{18625387}.
\]

Both values are nonzero. The actual low-weight products therefore have the forms

\[
a_{(1)}a=\alpha b+P_4(T),\qquad
a_{(1)}b=\beta c+R_5(T,a,b),\qquad \alpha\beta\ne0.
\]

The [finite mode criterion](mixed-relation-route.md) applies. Its first step uses

\[
[a_{(1)},a_{(0)}]c=\tfrac12(a_{(1)}a)_{(0)}c
\]

and low-weight Wick bounds to put \(b_{(0)}c\) in \(N_8\). Its second step uses

\[
(a_{(1)}b)_{(1)}c
=a_{(1)}(b_{(1)}c)-b_{(1)}(a_{(1)}c)
+b_{(2)}(a_{(0)}c)-a_{(0)}(b_{(2)}c)
\]

to put \(c_{(1)}c\) in \(N_8\). All the required intermediate mode bounds are proved from the normal spans through weight seven. Skew symmetry controls \(c_{(0)}c\). Hence every generator OPE closes on this locus as well.

This second case never infers that a zero pairing means a zero state. It requires neither positivity of the whole two-dimensional algebra nor a conclusion about the dimension of \(N_8\) at the intermediate stage. It is therefore unaffected by a possible isotropic-vector ambiguity in interpreting the mixed norm.

In both cases \(N\) is a vertex subalgebra strongly generated by \(T,a,b,c\). This is the point at which applying the finite-generator classification becomes legitimate.

## Branch selection and full identification

The exotic branch imposes a weight-eight null relation

\[
P_8^{3,3}+\kappa_1P_8^{3,5}+\kappa_2P_8^{4,4}=0,
\qquad
\kappa_2=-\frac{2741309568}{1434782041}\ne0.
\]

As proved in [the branch-exclusion argument](rank-four-obstruction.md#exotic-branch-exclusion), its highest R-degree-eight symbol in \(B_8/(f_2B_6)\) would be

\[
\kappa_1f_3f_5+\kappa_2f_4^2=0.
\]

These monomials are independent. Lower Virasoro descendants contribute only stress-tensor multiples in this degree, which is why the quotient by \(f_2B_6\) is used. Thus the exotic branch cannot be realized by the physical Casimirs. The principal branch is the remaining classified solution.

The actual generator OPEs consequently define a vacuum-preserving conformal homomorphism

\[
\mathcal W^{-6}(\mathfrak{sl}_5,f_{\rm prin})\longrightarrow V.
\]

The source has no additional vacuum nulls at this physical A-series charge, hence is simple. Its kernel is therefore zero. Its PBW character equals the assumed exact physical character in every weight, so the injection is surjective. This proves

\[
V_{A_4}\cong\mathcal W_{-6}(\mathfrak{sl}_5,f_{\rm prin}).
\]

The actual \(w_2,w_3,w_4,w_5\) strongly generate because the chosen primary fields differ from them by invertible triangular changes using lower fields and derivatives. Both clauses follow. All higher OPEs and relations are consequences of the conformal isomorphism; the result is not merely a weight-eight agreement.

## General boundary

The proof is specific to the low-weight structure of \(A_4\). It does not establish a general ADE uniqueness theorem or a universal tensor-branch map. The finite mode criterion suggests a useful next direction: derive higher-rank closure recursively when successive spin-raising couplings are nonzero, and analyze their possible vanishing loci using physical correlators. Such an induction still requires a proof; the present result should not be extrapolated to all A-series theories.
