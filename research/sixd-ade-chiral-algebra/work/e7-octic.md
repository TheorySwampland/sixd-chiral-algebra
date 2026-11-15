# E7 octic correlator and primary Gram entry

Exact rational reconstruction fixes the remaining four-point functions built from the sextic and octic seeds in terms of the low couplings of [e7-quantum.md](e7-quantum.md). In particular it supplies the two missing entries of the weight-twelve coupling Gram matrix. The calculation retains the physical PBW spectrum and Virasoro Ward identities but inserts no principal-W OPE data. These new deductions, dated 2026-11-15, await independent review.

## Three octic insertions

Let \(A,B,C\) have weights \(6,8,10\), and use the real unit-normalized couplings

\[
x=C_{AAB},\quad u=C_{ABB},\quad v=C_{ABC},\quad
b=C_{BBB},\quad d=C_{BBC}.
\]

For

\[
H(z)=\langle A(\infty)B(1)B(z)B(0)\rangle,
\]

the complete singular \(BB\) channels have weights \(6,8,10,12,14\). Write their coefficients as

\[
r_6=xu,\quad r_8=ub,\quad r_{10}=vd,\quad s_{12},\quad s_{14}.
\]

The quantities \(s_h\) contract the full \(AB\) and \(BB\) coupling vectors in the primary space of weight \(h\); they need not be associated with a single primitive field. There is no vacuum term because \(\langle AB\rangle=0\), and odd-weight primary channels in \(BB\) vanish by Bose symmetry.

Sum the Virasoro principal parts at zero and one. Exchange of the three identical octic fields requires

\[
H(z)=z^{-18}H(1/z).
\]

The resulting linear equations give

\[
\begin{aligned}
s_{12}={}&\frac{37360}{67581}r_{10}
+\frac{3944835021768685812386798}{3469039968620737862023275}r_6
+\frac{31777683075405}{11073774745579}r_8,\\
s_{14}={}&\frac{31392330610230}{184015429982077}r_{10}
+\frac{8246882551533995936579186551381}{870316029120897458361804302700}r_6
+\frac{2857693395576003643665}{957407429221259359018}r_8.
\end{aligned}
\]

The full inversion residual vanishes identically for arbitrary \(r_6,r_8,r_{10}\), so this reconstruction supplies no further relation among those three products by itself.

## Four octic insertions

For \(K(z)=\langle B(\infty)B(1)B(z)B(0)\rangle\), include the vacuum and the primary channels \(6,8,10,12,14\). Their coefficients are \(1,u^2,b^2,d^2,n_{12},n_{14}\), where \(n_h\) is the complete squared norm of the \(BB\) coupling vector at weight \(h\).

The rational reconstruction and \(K(z)=z^{-16}K(1/z)\) fix

\[
\begin{aligned}
n_{12}={}&\frac{1196675830892}{851828826583}b^2
+\frac{212735}{135162}d^2
-\frac{110762734943806923890121199}{200433420409198187583567000}u^2
-\frac{10207603260645952364308974976}{201957506701161024086544870590355},\\
n_{14}={}&\frac{1293641961407728264384}{257763538636492904351}b^2
+\frac{646370428041715}{736061719928308}d^2
+\frac{3840563961485200867944485712633}{725263357600747881968170252250}u^2
-\frac{23140063034421014055040744649728}{16234650849704684077797862956699465}.
\end{aligned}
\]

Again the complete inversion residual vanishes with \(u^2,b^2,d^2\) independent. The need for another constraint comes from the finite dimension of the primary space, rather than further crossing of these same functions.

## Rational form of the weight-twelve Gram matrix

Use the prior notation \(X=x^2\), \(V=v^2\), \(U=u^2\), \(P=au\), \(B_*=xb\), \(Y=y^2\), and \(p_{10}=yd\). The earlier branch exclusions give \(X,U,Y>0\), and

\[
yv=x(\alpha a+\beta u),\qquad
\alpha=\frac{209315479477}{128296806525},\quad
\beta=\frac{93595}{65542}.
\]

Let the three coupling vectors in the two-dimensional weight-twelve primary space be \(v_{AA},v_{AB},v_{BB}\). Rescale the middle one to \(\widetilde v_{AB}=\sqrt{U/X}\,v_{AB}\). The new entry furnished by \(H\) becomes rational:

\[
\begin{aligned}
\langle\widetilde v_{AB},v_{BB}\rangle={}&
\frac{37360}{67581}\frac{(\alpha P+\beta U)p_{10}}Y
+\frac{3944835021768685812386798}{3469039968620737862023275}U
+\frac{31777683075405}{11073774745579}\frac{UB_*}{X}.
\end{aligned}
\]

The final diagonal entry is the displayed \(n_{12}\), with

\[
u^2=U,\qquad b^2=B_*^2/X,\qquad d^2=p_{10}^2/Y.
\]

Together with the entries extracted from \(AAAA,AAAB,AABB\), these determine the full three-by-three Gram matrix as rational functions of \(X,V\). Its determinant must vanish because the primary space has dimension two. No claim is made here that this determinant is independent of the earlier cubic or that every common root gives a consistent vertex algebra; the elimination is a separate step.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/e7-octic.py`. The script was executed successfully and verifies both inversion identities exactly. It uses the existing exact Shapovalov/Ward block routine and returns the two rational functions as well as the four coefficient formulas.
