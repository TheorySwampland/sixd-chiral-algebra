# Global A3 deformation cohomology

The A3 extension is computationally small and gives the same one-parameter result as A2. An exhaustive automated polynomial ansatz has 66 coefficients; skew symmetry and linearized Jacobi give an \(874\times66\) rational matrix of rank 62. The four-dimensional cocycle space contains three independent polynomial coboundaries. The remaining class has additional \(R\)-decrease two and is detected by the Virasoro central coefficient.

The final single-process exact run, including the graded ranks, all ordered-triple verification, and the reflection restriction, completed in 16.15 seconds. No A2 calculation was rerun. New results dated 2026-11-15 await separate review.

## Global A3 bracket

Use four traceless Cartan eigenvalues and

\[
T=\frac{p_2}{2},\qquad W=p_3,\qquad V=p_4.
\]

Conformal weights and \(R\)-degrees of the generators are \(2,3,4\); \(D\) and \(\lambda\) have conformal weight one and \(R\)-degree zero. Newton elimination gives

\[
p_5=\frac56p_2p_3,\qquad
p_6=\frac34p_2p_4+\frac13p_3^2-\frac18p_2^3.
\]

The global differential-polynomial PVA is

\[
\begin{aligned}
\{T_\lambda T\}_0&=DT+2\lambda T,\\
\{T_\lambda W\}_0&=DW+3\lambda W,\\
\{T_\lambda V\}_0&=DV+4\lambda V,\\
\{W_\lambda W\}_0&=\frac92DV-9TDT+9\lambda(V-T^2),\\
\{W_\lambda V\}_0&=2WDT+8TDW+14\lambda TW,\\
\{V_\lambda V\}_0&=12V DT+12T DV+\frac43W DW-24T^2DT\\
&\quad+\lambda\left(24TV+\frac43W^2-16T^3\right).
\end{aligned}
\]

The reverse brackets follow by skew symmetry. The script constructs these from the Cartan metric and connection formula, with the Newton expressions substituted, rather than importing a quantum W-algebra OPE.

## Exhaustive automated ansatz

For a generator pair of degrees \(d_i,d_j\), the leading bracket has output \(R=d_i+d_j-2\) and conformal weight \(d_i+d_j-1\). The script enumerates every jet monomial with

\[
R_{\mathrm{mon}}\leq d_i+d_j-3,\qquad
\operatorname{wt}_{\mathrm{mon}}\leq d_i+d_j-1,
\]

then multiplies it by the unique power

\[
\lambda^{d_i+d_j-1-\operatorname{wt}_{\mathrm{mon}}}.
\]

This produces every conformally homogeneous polynomial two-cochain with strictly lower \(R\), before imposing self-skew symmetry. There is no derivative-order cutoff independent of the grading: the finite bounds follow from the weights themselves.

| Generator pair | Coefficients |
| --- | --- |
| \(TT\) | 1 |
| \(TW\) | 4 |
| \(TV\) | 8 |
| \(WW\) | 8 |
| \(WV\) | 17 |
| \(VV\) | 28 |
| Total | 66 |

Sesquilinearity and the PVA Leibniz rules determine the cochain on the entire differential polynomial algebra from these values. The ten nondecreasing triples of three generators supply Jacobi equations, with the self-skew equations included. Extracting coefficients of the spectral parameters and algebraically independent jets gives the stated 874 rows.

## Rank and coboundary

The exact rational result is

\[
\dim Z^2_{\mathrm{negative}\ R}=66-62=4.
\]

All possible polynomial changes of generator preserving conformal weights and lowering \(R\) are

\[
\delta T=0,\qquad
\delta W=gDT,\qquad
\delta V=hDW+jD^2T.
\]

This follows by the same automatic monomial enumeration for one-cochains. A term \(T^2\) in \(\delta V\) is excluded because it leaves \(R\) unchanged; it is not a missing negative-degree gauge direction.

The script computes each coboundary from

\[
(\delta F)(u_i,u_j)
=\{F_i{}_\lambda u_j\}_0+\{u_i{}_\lambda F_j\}_0
-F\!\left(\{u_i{}_\lambda u_j\}_0\right).
\]

The three boundary vectors are linearly independent and belong to the computed Jacobi kernel. The additional \(R\)-decrease splits the answer as follows.

| Additional decrease | Cochains | Jacobi/skew rank | Cocycles | Boundaries | Cohomology |
| --- | --- | --- | --- | --- | --- |
| 1 | 22 | 20 | 2 | 2 | 0 |
| 2 | 23 | 21 | 2 | 1 | 1 |
| 3 | 11 | 11 | 0 | 0 | 0 |
| 4 | 8 | 8 | 0 | 0 | 0 |
| 5 | 1 | 1 | 0 | 0 | 0 |
| 6 | 1 | 1 | 0 | 0 | 0 |

Consequently,

\[
\boxed{
H^2_{\mathrm{PV}}(A_{A_3},A_{A_3})_{\mathrm{conformal},\,R<0}
=\mathbb C[\mathcal C],
\qquad \deg_R\mathcal C=-2.
}
\]

Here the grading convention and variational/coisson degree shift are the same as in [the A2 note](coxeter-a2-cohomology.md). The nontrivial class is uniquely normalized by \(Q(T,T)=\lambda^3\). Requiring \(R\)-parity removes the two odd-degree gauge directions and their corresponding cocycles; it leaves the same one-dimensional answer.

## Explicit representative and verification

A convenient linear gauge gives

\[
Q(T,T)=\lambda^3,\qquad Q(T,W)=0,\qquad
Q(T,V)=-\frac{41}{5}\lambda^2DT,
\]

\[
Q(W,W)=
\frac{18}{5}\lambda^3T+\frac{27}{5}\lambda^2DT
+18\lambda D^2T+\frac{81}{10}D^3T,
\]

\[
Q(W,V)=
-\frac{19}{5}\lambda^3W-12\lambda^2DW
-11\lambda D^2W-\frac{16}{5}D^3W.
\]

The longer \(VV\) expression is recorded exactly in [the result file](coxeter-a3-result.json). It is polynomial of the same additional \(R\)-decrease two. The cubic and quartic coordinates here are the fixed power sums; this is a linear gauge for the deformation complex, not a statement that every chosen lift is quantum Virasoro primary.

After extracting the representative, the script substitutes it into all 27 ordered generator triples and obtains zero for every linearized Jacobi identity. This is additional verification of the solved cochain, not a separate assumption about higher fields: the master formula extends Jacobi from generators to the free differential algebra.

## Generic reflection restriction

At a simple reflection hyperplane choose eigenvalues

\[
\left(
-\frac{a+b}{2}+\frac{x}{\sqrt2},
-\frac{a+b}{2}-\frac{x}{\sqrt2},
a,b
\right),
\qquad u=\frac{x^2}{2}.
\]

The normal coordinate \(u\) has the rank-one bracket \(\{u_\lambda u\}=Du+2\lambda u\); it is orthogonal to the tangential coordinates \(a,b\). The invariant coordinates \(T,W,V\) are polynomial in \(u,a,b\), and their Jacobian is invertible at a generic point of \(u=0\).

At a constant jet, the third-order symbol of the displayed cocycle is

\[
M=
\begin{pmatrix}
1&0&0\\
0&18T/5&-19W/5\\
0&-19W/5&64T^2/5-68V/5
\end{pmatrix}.
\]

Let \(r\) be the normal row of the inverse Jacobian \(\partial(T,W,V)/\partial(u,a,b)\), evaluated at \(u=0\). Exact rational simplification gives

\[
rMr^{t}=\frac1{10}.
\]

Thus the class with \(Q(T,T)=C\lambda^3\) has normal Virasoro central coefficient \(C/10\). The same regular-normal-coordinate argument as in A2 shows that this is nontrivial before inverting the reflection divisor. Restriction to a generic reflection stratum is injective on the computed global negative-\(R\) sector.

This also agrees with the principal Miura prediction \(1/(2\rho^2)\), since \(\rho^2=5\) for A3, but that prediction was not used in the cohomology calculation or its direct restriction check.

## Consequence and limit

A3 supplies a second global irreducible Coxeter example, beyond rank two, with a single negative graded coisson difference direction detected by central charge. Together with an existing graded quantization, it supports the same formal uniqueness mechanism at fixed central parameter described in the A2 note.

It does not establish arbitrary-rank purity or exhaust deformation classes in a different conformal grading. The higher-rank local-to-global issue isolated in [the reflection note](reflection-cohomology.md) remains: individually chosen local primitives must be made compatible, and regularity of one primitive at every height-one prime must be proved before invoking normality.

## Reproduction

Run:

~~~sh
uv run research/sixd-ade-chiral-algebra/work/coxeter-a3-cohomology.py
~~~

The [script](coxeter-a3-cohomology.py) generates the ansatz, builds and solves the exact rational system, enumerates the coboundaries, verifies the representative, and writes [coxeter-a3-result.json](coxeter-a3-result.json). It uses one process and does not call the A2 script.
