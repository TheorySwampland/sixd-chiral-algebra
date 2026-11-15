# Central-charge independence of the linear Ward coefficient

At \(\lambda=0\), every noncentral singular OPE coefficient in Linshaw's recursively generated basis is independent of \(c\). In particular, the coefficients

\[
A_j(0)=[\partial W^{j-2}]\,L_{(2)}W^j,
\qquad
B_j(0)=[W^{j-2}]\,L_{(3)}W^j
\]

can be computed at any convenient central charge. This note proves that reduction; a separate realization or recurrence is still needed to evaluate their closed forms.

The argument uses the finite seed and triangular reconstruction in [Linshaw, arXiv:1710.02275v5, §5](https://arxiv.org/html/1710.02275v5#S5). It is a new explicit extraction of a consequence of that construction, dated 2026-11-15.

## Linear reconstruction

Specialize the ten seed OPEs to \(\lambda=0\). All normal-product terms vanish. Their remaining noncentral coefficients are numerical constants independent of \(c\); every central coefficient is a numerical multiple of \(c\).

Consider the class of OPE tables satisfying:

1. Every singular product is a linear combination of derivatives of individual generators and the vacuum.
2. Noncentral coefficients are independent of \(c\).
3. Central coefficients are proportional to \(c\).

This class is stable under the operations in the inductive reconstruction. Differentiation and linear combination plainly preserve it. For a nested nonnegative product \(a_{(r)}(b_{(s)}d)\), an inner central term gives zero because \(a_{(r)}1=0\) for \(r\geq0\). The analogous term \((a_{(r)}b)_{(s)}d\) vanishes if its inner output is central, since \(1_{(s)}d=0\) for \(s\geq0\). Differentiated central terms vanish as well.

If the inner output is noncentral, its coefficient is independent of \(c\). The next product has noncentral coefficients independent of \(c\), and only a final central output can carry the scalar \(c\). Thus nested singular products cannot transport \(c\) into a noncentral output.

Linshaw's induction determines the next total-weight OPE table by a triangular linear solve. Its leading scalar coefficients \(a_{ij},b_{ij}\) are independent of \(c,\lambda\), as proved in §5.2. The simple-pole stage is displayed explicitly in the [pole-zero recursion](linshaw-pole-zero-recursion.md), whose determinant depends only on the integer total weight. The remaining stages have the same feature. Consequently these solves preserve the three properties above.

Induction from the seeds proves the claim at every weight. Equivalently, the \(\lambda=0\) linear Lie conformal algebra is a central extension with a fixed noncentral bracket and a cocycle multiplied by \(c\).

## Scope of the reduction

No assertion about positive definiteness or simplicity at the convenient charge is required. A free-field realization may have nonlinear relations in its enveloping vertex algebra while still representing the relevant linear generator space faithfully. To extract \(A_j(0)\) and \(B_j(0)\) from it, one must check that the chosen generator and derivative vectors remain linearly independent and that the normalization agrees with \(W^{j+1}=W^3_{(1)}W^j\).

The linearity hypothesis matters. In a nonlinear vertex algebra, a central contraction inside a normal product can leave a noncentral factor, so the same argument would fail. This note applies to the \(\lambda=0\) specialization, where those normal-product terms are absent.
