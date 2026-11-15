# A scalar pairing shortcut fails

The physical gradient metric and the stress-tensor norm suggest testing whether an ordinary rational-Cherednik, or Dunkl/Fischer, pairing on the Casimir polynomial ring could determine the missing cubic norm. It cannot: matching the stress norm fixes its one parameter, and the resulting cubic norm disagrees already with the independently identified A2 case. This rules out this particular scalar-pairing ansatz; it does not rule out a chiral construction with background-charge derivative terms.

The following calculation was derived on 2026-11-15. No equality between a Dunkl pairing and the physical pairing is assumed elsewhere in this unit.

## Definition and normalization

Use \(N\) coordinates \(x_i\), set \(y_i=x_i-N^{-1}\sum_jx_j\), and write \(p_d=\sum_i y_i^d\). Let \(s_{ij}\) exchange \(x_i,x_j\). The operators and pairing under test are

\[
\mathsf D_i=\partial_{x_i}
+k\sum_{j\ne i}\frac{1-s_{ij}}{x_i-x_j},
\qquad
[f,g]_k=(f(\mathsf D)g)(0).
\]

The operators commute. This is the standard contravariant polynomial pairing, with \(k\) the negative of the parameter in [Berenstein–Burman, arXiv:0812.2624v3, §1](https://arxiv.org/html/0812.2624v3#S1). Dunkl's [original account](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X00008853), §§1–2, supplies its relation to the reflection-group Gaussian orthogonality structure. Only the explicitly defined differential-difference pairing is used below.

Translation-invariant polynomials are preserved by every \(\mathsf D_i\). On that space \(\sum_i\mathsf D_i=0\), so substituting the centered variables in \(p_d\) is equivalent to summing \(\mathsf D_i^d\). Normalize the vacuum pairing to one and the quadratic field to \(T=p_2/2\), as fixed by the physical gradient Ward identity. There is no additional overall rescaling available after these choices.

## Exact low-degree norm

For the quadratic polynomial,

\[
\mathsf D_i p_2=2y_i,
\qquad
\mathsf D_i y_i=(N-1)\left(k+\frac1N\right).
\]

Hence

\[
[T,T]_k=\frac{N-1}{2}(1+Nk).
\]

For the cubic polynomial,

\[
\begin{aligned}
\mathsf D_i p_3&=3\left(y_i^2-\frac{p_2}{N}\right),\\
\mathsf D_i^2p_3&=3(N-2)\left(k+\frac2N\right)y_i,\\
\mathsf D_i^3p_3&=3(N-1)(N-2)
\left(k+\frac2N\right)\left(k+\frac1N\right).
\end{aligned}
\]

Summing the last line gives

\[
[p_3,p_3]_k
=\frac{6(N-1)(N-2)}N(1+Nk)\left(1+\frac{Nk}{2}\right).
\]

At \(k=0\), this recovers the free Cartan cubic Wick norm. The calculation uses the reflection part on the intermediate noninvariant polynomials; dropping it would incorrectly reduce the pairing to its free value.

## Comparison with the required physical coefficient

The physical stress norm is \(c_N/2\), with

\[
c_N=(N-1)(2N+1)^2.
\]

Matching it forces \(k=4(N+1)\). The scalar ansatz then gives

\[
n_3^{\mathrm{Dunkl}}
=\frac{6c_N(N-2)}N(2N^2+2N+1).
\]

The [physical parameter reduction](a-cubic-normalization.md) instead requires

\[
n_3^{\mathrm{principal}}
=\frac{6c_N(N-2)}N(N+1)^2.
\]

Their difference is

\[
n_3^{\mathrm{Dunkl}}-n_3^{\mathrm{principal}}
=6c_NN(N-2)>0\qquad(N\geq3).
\]

For A2, \(N=3,c=98\), the two values are respectively \(4900\) and \(3136\). The latter is already fixed by the conditional A2 identification and the scalar comparison, so the mismatch is not dependent on extrapolating the unresolved general-A conjecture. Since the translation-invariant cubic invariant space is one dimensional and has no lower invariant product of degree three, an allowed addition of lower products cannot repair this mismatch. Rescaling \(p_3\) would change its prescribed physical vacuum function.

The [script](dunkl-normalization.py) evaluates the differential-difference operators directly for \(N=3,4,5\), verifies both all-parameter norm formulas, and checks the displayed physical mismatch. Run it with `uv run research/sixd-ade-chiral-algebra/work/dunkl-normalization.py`.

## Consequence

The protected gradient operation, Weyl symmetry, and central stress normalization do not justify replacing the physical scalar pairing by this familiar one-parameter pairing. A viable branch recursion must retain the chiral derivative improvements and justify their physical ultraviolet-to-infrared comparison. This calculation closes a tempting scalar shortcut while leaving that more structured possibility open.
