# Even-spin parameter convention

The apparent sign conflict is resolved by using the final Kanade–Linshaw version, [arXiv:1805.11031v6](https://arxiv.org/abs/1805.11031v6), dated 23 August 2019. The previous calculation used v3. The correction first appeared in [v4, dated 4 February 2019](https://arxiv.org/abs/1805.11031v4). The defining convention for the universal algebra is unchanged; the D-series truncation curve was corrected.

## Source correction

Write

\[
\begin{aligned}
A(c,n)&=-3c+10n-2cn-19n^2+2cn^2+12n^3,\\
B(c,n)&=-6c-9c^2-28n+120cn-2c^2n+10n^2-147cn^2+2c^2n^2+24n^3+36cn^3.
\end{aligned}
\]

[Version 3, equations 6.3–6.4](https://arxiv.org/html/1805.11031v3#S6), printed the curve as \(7\lambda(c-1)(5c+22)A+B=0\). [Version 6, equations 6.4–6.5](https://arxiv.org/pdf/1805.11031v6), instead gives

\[
q_n=7\lambda(c-1)(5c+22)A-B=0,
\qquad
\lambda=\frac{B}{7(c-1)(5c+22)A}.
\]

Its proof now distinguishes the two signs left by the quartic self-coupling square and selects this sign using the Section 3 OPE convention. Equation 3.8 and Remark 3.2 retain their previous convention, including

\[
d_{28}=\frac{4}{21}(2c-1)\bigl(5-49\lambda(c-1)\bigr).
\]

Thus no reinterpretation of \(\lambda\mapsto-\lambda\) as a field rescaling is needed.

## Physical specialization

Use the previously computed

\[
c_n=n(4n-3)^2,
\qquad Q(n)=64n^4-144n^3-116n^2+69n+82.
\]

Correcting the sign in the existing specialization gives

\[
\boxed{\lambda_n=
\frac{Q(n)}{7(n-1)(4n-1)(16n^2-16n-17)(5c_n+22)}}.
\]

This is exactly the value already obtained from the physical ratio \(x_n=C_{46}^{6}/C_{44}^{4}\) using [Procházka, equation 2.16](https://arxiv.org/html/1910.07997v1#S2.SS2). In particular,

\[
q_4=3(c+24)(5c+22)\bigl(49\lambda(c-1)-1\bigr),
\qquad
x_4=0,
\qquad
\lambda_4=\frac{1}{49(676-1)}=\frac{1}{33075}.
\]

The earlier symbolic computation already established equality after reversing the v3 sign, so no new structure-constant computation is required. The source correction removes the parameter-convention obstruction in [the D-series comparison](de-identification.md); it does not by itself prove physical admission to the universal family.

## Specialization statement

Version 6 also adds a useful clarification at the start of Section 9. Its one-parameter quotient extends to parameter values away from poles of \(c(k)\) and \(\lambda(k)\). The possible mismatch between a specialized family and the intended algebra is stated to affect cosets, not the principal W-algebra or orbifold examples. Applying this statement at the physical level requires checking those poles, rather than extending the earlier generic-level assertion without justification. The exact use of this clarification is handled in the parent comparison note.

The final source was read directly from the [versioned TeX source](https://arxiv.org/src/1805.11031v6); equation numbers were checked against its PDF. The stale v3 formulas should not be used for subsequent D-series parameter comparisons.
