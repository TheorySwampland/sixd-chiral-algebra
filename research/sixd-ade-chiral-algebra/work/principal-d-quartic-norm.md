# Principal D quartic at the physical level

The primary quartic in the standard principal D Miura realization is regular and has nonzero norm at \(k=-h^\vee-1\), uniformly for \(n\geq4\). No normalization by a potentially vanishing quartic norm is needed to construct it.

## Miura convention

Use \(n\) currents with \(J_i(z)J_j(w)\sim\delta_{ij}(z-w)^{-2}\), and define \(U_j\) by

\[
(\alpha_0\partial+J_1)\cdots(\alpha_0\partial+J_n)
=\sum_{j=0}^n U_j(\alpha_0\partial)^{n-j}.
\]

In the Fateev–Lukyanov realization used in [Procházka, Section 3, equations 3.11–3.12 and 3.19](https://arxiv.org/html/1910.07997v1#S3), the even fields \(V_2,V_4\) are polynomial expressions in the \(U_j\), with \(T=-V_2\). The parameter conversion and charge are

\[
\alpha_0^2=\frac{(1-\psi)^2}{\psi},
\qquad \psi=k+h^\vee,
\qquad
c=n\bigl(1-2(n-1)(2n-1)\alpha_0^2\bigr).
\]

Hence the required level is \(\psi=-1\), giving

\[
\alpha_0^2=-4,
\qquad c=c_n=n(4n-3)^2.
\]

The explicit polynomial \(V_4\) is

\[
\begin{aligned}
V_4={}&U_4-:U_1U_3:+\tfrac12:U_2U_2:
-(n-2)\alpha_0\partial U_3\\
&+(n-2)\alpha_0:U_1\partial U_2:
-(n-2)\alpha_0:(\partial U_1)U_2:
+\tfrac14\partial^2 U_2-\tfrac{n-1}{4}:(\partial^2U_1)U_1:\\
&+\tfrac14(4n^2\alpha_0^2-14n\alpha_0^2+12\alpha_0^2-1):(\partial U_1)^2:\\
&+\frac{(n-1)\alpha_0(4n^2\alpha_0^2-14n\alpha_0^2+12\alpha_0^2-n-1)}{12}\partial^3U_1.
\end{aligned}
\]

Thus \(V_4\) exists at \(\alpha_0^2=-4\) before making a primary change of basis. Its definition has no special-level pole.

## Primary projection

Put

\[
r=1-2(n-2)(2n-3)\alpha_0^2.
\]

Equation 3.20 gives \(L_2V_4=(n-1)rT\) and \(L_4V_4=-cr\,\mathbf1\). Virasoro commutation then gives \(L_1V_4=-r\,\partial T\). These determine the primary correction uniquely:

\[
W_4
=V_4-\frac{(5n+1)r}{5c+22}:TT:
+\frac{r(c+3n+5)}{2(5c+22)}\partial^2T.
\]

For completeness, \(L_1:TT:=3\partial T\), \(L_1\partial^2T=10\partial T\), \(L_2:TT:=(c+8)T\), and \(L_2\partial^2T=12T\). Substitution into the displayed field cancels both \(L_1\) and \(L_2\); these generate all positive Virasoro modes. At the physical point,

\[
r=(4n-7)^2,\qquad 5c_n+22>0,
\]

so the primary projection is regular. It uses only the Virasoro vacuum Gram matrix, whose weight-four determinant is nonzero here.

The derivative-free Cartan symbol supplies a useful normalization check. Write \(f_{2j}=\sum_i x_i^{2j}\), and let \(e_j\) be the elementary symmetric polynomial in the \(x_i\). Since \(U_j\) has top symbol \(e_j\),

\[
\operatorname{top}V_4=e_4-e_1e_3+\frac12e_2^2
=\frac14(f_2^2-f_4),
\qquad
\operatorname{top}T=\frac12f_2.
\]

Consequently the coefficient of \(f_4\) in \(\operatorname{top}W_4\) is always \(-1/4\). A primary correction cannot remove this primitive component.

## Nonzero norm

Equation 3.21 of the same paper specifies the primary by \(W_4=V_4+\) lower composites and gives its exact two-point coefficient, not only its zero locus:

\[
\begin{aligned}
N_4(n,\alpha_0)
={}&-\frac{n(2n-1)}{2(20\alpha_0^2n^3-30\alpha_0^2n^2+10\alpha_0^2n-5n-22)}\\
&\times(\alpha_0^2n^2+\alpha_0^2n-1)
(12\alpha_0^2+4\alpha_0^2n^2-14\alpha_0^2n-1)\\
&\times(2\alpha_0^2+4\alpha_0^2n^2-6\alpha_0^2n-1)
(-2\alpha_0^2+4\alpha_0^2n^2-2\alpha_0^2n-9).
\end{aligned}
\]

The two adjacent parenthesized expressions on each line are multiplied. At \(\alpha_0^2=-4\), the four factors are respectively \(-(2n+1)^2\), \(-(4n-7)^2\), \(-(4n-3)^2\), and \(-(4n-1)^2\). The denominator in parentheses is \(-(5c_n+22)\). Therefore

\[
\boxed{
\left.N_4(n,\alpha_0)\right|_{\alpha_0^2=-4}=
\frac{n(2n-1)(2n+1)^2(4n-7)^2(4n-3)^2(4n-1)^2}
{2(5c_n+22)}>0
}.
\]

All factors are nonzero for \(n\geq4\). Rescaling this already constructed field to have norm \(c_n/4\) is therefore legitimate. This closes the quartic-norm and regular-primary-projection premise in the principal-side generation argument.

The statement uses the standard principal D Miura realization as the mathematical comparison object; it does not identify an arbitrary physical algebra with that realization. [The script](principal-d-quartic-norm.py) verifies the parameter specialization, primary-projection equations, and exact all-\(n\) factorization.
