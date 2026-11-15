# Linear A-series Virasoro coefficient

Date: 2026-11-15. This note proves the two primitive coefficients of the Virasoro action in Linshaw's recursive basis at \(\lambda=0\). The argument is exact for every indicated weight, not extrapolated from finite data. It is an algebraic input to the physical parameter-selection argument and awaits independent review.

## Statement and convention

Use [Linshaw, arXiv:1710.02275v5](https://arxiv.org/html/1710.02275v5), Section 5, with

\[
W^2=L,\qquad W^3_{(5)}W^3=\frac c3\mathbf1,
\qquad W^j=W^3_{(1)}W^{j-1}\quad(j\geq4).
\]

At \(\lambda=0\), the OPEs are linear in generators and their derivatives. For \(j\geq5\), define \(A_j,B_j\) by

\[
L_{(2)}W^j=A_j\,\partial W^{j-2}
+\text{derivatives of generators of smaller weight},
\]

\[
L_{(3)}W^j=B_j\,W^{j-2}
+\text{derivatives of generators of smaller weight}.
\]

Then

\[
\boxed{A_j=\frac{j(j-1)(j-2)(j-3)(2j+1)}{24}},
\qquad
\boxed{B_j=\frac{j(j-1)(j-2)(j-3)(7j+2)}{24}}.
\]

They are independent of \(c\) and strictly nonzero for all integers \(j\geq5\). Weight four is a separate normalization case: \(A_4=3,B_4=10\), as in Linshaw's equation (5.5).

## Why the linear fiber is independent of central charge

At \(\lambda=0\), every seed in Linshaw's equations (5.4)–(5.7) and (A.1)–(A.6) is linear. Its noncentral coefficients are rational numbers, independent of \(c\), and its vacuum coefficient is proportional to \(c\). This follows directly by setting \(\lambda=0\) in the displayed source formulas.

The induction in Section 5.2 preserves these properties. Its right sides use derivatives, linear combinations, and nested nonnegative products of previously determined linear expressions. They therefore remain linear. A central term produced inside a nested nonnegative product is killed by the outer product; derivatives of the vacuum also vanish. A surviving central term arises only as the final contraction and is proportional to \(c\). The scalar linear systems used to solve the next products have coefficients depending only on the integer weight indices. In particular, the complete simple-pole system and its nonzero index-dependent determinant are written explicitly in [the pole-zero recursion note](linshaw-pole-zero-recursion.md).

Thus all noncentral structure coefficients at \(\lambda=0\), including \(A_j,B_j\), can be computed at any convenient central charge. This argument is about the universal recursive OPE construction, not simplicity of a special quotient.

## Bilinear realization at charge two

Take two Heisenberg fields \(a,b\) with

\[
a(z)b(w)\sim(z-w)^{-2},\qquad a(z)a(w)\sim b(z)b(w)\sim0,
\]

and write \(J_{p,q}=: \partial^pa\,\partial^qb:\). Set

\[
L=J_{0,0},\qquad t=6^{-1/2},\qquad W^3=t(J_{1,0}-J_{0,1}).
\]

Then \(c=2\), \(W^3\) is primary, and its two-point coefficient is \(4t^2=2/3=c/3\). Wick contraction gives

\[
W^3_{(1)}J_{p,q}
=t\bigl((2p+3)J_{p+1,q}-(2q+3)J_{p,q+1}\bigr).
\]

The bilinear span is closed under singular OPEs: single contractions give bilinears, and double contractions give the vacuum. The normalization also gives \(W^3_{(3)}W^3=2L\). For example

\[
W^4=t^2(5J_{2,0}-6J_{1,1}+5J_{0,2}),\qquad
W^3_{(3)}W^4=31W^3.
\]

The last coefficient identifies the fiber: Linshaw's equation (5.7) has coefficient \(31-16\lambda(c+2)\), so \(c=2\) gives \(\lambda=0\). The remaining seed coefficients are fixed by the Jacobi construction of Section 5.1 in this linear bilinear span. Consequently this realization computes the noncentral coefficients of the universal \(\lambda=0\) fiber. Linear combinations of the recursive fields and their derivatives are independent in the relevant bilinear spaces, as the polynomial argument below also shows; no assumption about independence of arbitrary normal products in this charge-two realization is needed.

## Closed recursive polynomial

Encode \(J_{p,q}\) by \(u^pv^q\), and let ordinary holomorphic translation act by multiplication by \(u+v\). Put \(d=j-2\geq1\), \(\alpha=3/2\), and

\[
Q_d(u,v)=\sum_{p+q=d}(-1)^q\binom dp(\alpha)_p(\alpha)_q u^pv^q,
\qquad C_d=\frac{(2t)^d}{3},
\]

where \((a)_m\) is the rising factorial. The recursive field \(W^j\) has polynomial \(F_d=C_dQ_d\).

To prove this, the raising operation is

\[
\mathcal R=t\bigl(2u^2\partial_u+3u-2v^2\partial_v-3v\bigr).
\]

Its \(u\) and \(v\) parts commute. Apply the binomial theorem to \(\mathcal R^{d-1}(t(u-v))\). The two terms contributing to \(u^pv^q\) combine by

\[
\binom{d-1}{p-1}+\binom{d-1}p=\binom dp,
\qquad
(5/2)_{p-1}=\frac{(3/2)_p}{3/2}.
\]

This gives exactly \(C_dQ_d\), including the endpoint terms \(p=0\) or \(q=0\).

Vandermonde's identity gives

\[
Q_d(1,-1)=\sum_{p+q=d}\binom dp(\alpha)_p(\alpha)_q=(3)_d\ne0.
\]

Hence \(F_d\) is not divisible by \(u+v\). At each total degree and exchange parity, the recursive polynomial of highest degree is independent modulo translations of lower fields; descending induction then gives independence of the entire linear derivative basis. This justifies extracting its primitive coefficients by setting \(v=-u\).

## Virasoro action and coefficient extraction

Single contractions with \(L=J_{0,0}\) give

\[
L_{(2)}J_{p,q}=p(p+1)J_{p-1,q}+q(q+1)J_{p,q-1},
\]

\[
L_{(3)}J_{p,q}=(p-1)p(p+1)J_{p-2,q}+(q-1)q(q+1)J_{p,q-2}.
\]

Equivalently their polynomial operators are

\[
H_2=u\partial_u^2+2\partial_u+v\partial_v^2+2\partial_v,
\qquad
H_3=u\partial_u^3+3\partial_u^2+v\partial_v^3+3\partial_v^2.
\]

Exchange parity makes \(H_2F_d\) divisible by \(u+v\). Since all smaller fields in \(L_{(2)}W^j\) carry at least three derivatives, and all smaller fields in \(L_{(3)}W^j\) carry at least two derivatives, the desired coefficients are

\[
A_j=\frac{\left.\partial_v H_2F_d(u,v)\right|_{u=1,v=-1}}{F_{d-2}(1,-1)},
\qquad
B_j=\frac{H_3F_d(1,-1)}{F_{d-2}(1,-1)}.
\]

No contribution from a smaller field survives these evaluations.

## Exact finite-sum evaluation

Normalize the positive weights \(\binom dp(\alpha)_p(\alpha)_q\), with \(p+q=d\), by \((3)_d\), and denote the resulting finite weighted average by \(\mathbb E\). For falling factorials, direct cancellation in the binomial coefficient gives

\[
\mathbb E[p^{\underline m}]
=d^{\underline m}\frac{(3/2)_m}{(3)_m}.
\]

In particular

\[
\mathbb E[p]=\frac d2,\quad
\mathbb E[p^{\underline2}]=\frac5{16}d(d-1),\quad
\mathbb E[p^{\underline3}]=\frac7{32}d(d-1)(d-2).
\]

For the mode-three action the two terms give

\[
\frac{H_3Q_d(1,-1)}{(3)_d}
=\mathbb E[p(p^2-1)+q(q^2-1)]
=\frac{d(d-1)(7d+16)}{16}.
\]

For the mode-two action, differentiate before setting \(v=-1\). The first term gains a minus sign from the remaining \(v^{q-1}\), giving

\[
\frac{\partial_vH_2Q_d(1,-1)}{(3)_d}
=\mathbb E[q(q^2-1)-p(p+1)q]
=\frac{d(d-1)(2d+5)}{16}.
\]

Both identities follow immediately by writing the cubic polynomials in falling factorials and using \(q=d-p\). Finally,

\[
\frac{C_d(3)_d}{C_{d-2}(3)_{d-2}}
=4t^2(d+1)(d+2)=\frac23(d+1)(d+2).
\]

Multiplying this ratio by the two averages and substituting \(d=j-2\) proves the boxed formulas. The restriction \(j\geq5\) ensures that the denominator uses the same recursive normalization; \(W^2=L\) is three times the formal \(d=0\) continuation of \(F_d\), explaining the separate weight-four coefficients.
