# Cubic branch recursion

Status: new conditional calculation, 2026-11-15; independent review pending. The cubic norm required by [a-cubic-normalization.md](a-cubic-normalization.md) follows from a sharply specified partial-tensor-branch matching statement through weight three. The calculation succeeds exactly, including all derivative corrections. The physical matching statement is not proved by anomaly matching alone and remains the target of this route.

## Partial branch

For type $A_{N-1}$, separate one eigenvalue from the other $N-1$:

$$
x_a=y_a+b\quad(1\leq a\leq N-1),\qquad
x_N=-(N-1)b,\qquad\sum_{a=1}^{N-1}y_a=0.
$$

Set $\gamma=\sqrt{N(N-1)}$ and $u=\gamma b$, so the Cartan kinetic metric splits into the $A_{N-2}$ metric and $du^2$. The first two nontrivial power sums satisfy

$$
p_2^{(N)}=p_2^{(N-1)}+u^2,
$$

$$
p_3^{(N)}=p_3^{(N-1)}+
\frac{3}{\gamma}u\,p_2^{(N-1)}
-\frac{N-2}{\gamma}u^3.
$$

The regular relative direction is a free tensor in the infrared, coupled to the remaining interacting $A_{N-2}$ theory by irrelevant interactions. The central charges obey

$$
c_N=4N^3-3N-1,
\qquad
c_N-c_{N-1}-1=12N(N-1)=12\gamma^2.
$$

The tensor-branch effective action and anomaly matching are discussed in [Córdova–Dumitrescu–Yin, arXiv:1505.03850](https://arxiv.org/abs/1505.03850). They establish the relevant physical anomaly difference, not a chiral free-field embedding.

## Sufficient matching statement

Suppose the physical stress tensor and the cubic physical half-BPS field admit a matching into $V_{A_{N-2}}\otimes\mathcal H_J$ that preserves their OPE pairings and Virasoro transformations, with

$$
J(z)J(0)\sim z^{-2},
\qquad
T_N=T_{N-1}+\frac12:JJ:+q\partial J,
\qquad q^2=-\gamma^2.
$$

The imaginary background charge in this convention is required because $\frac12:JJ:+q\partial J$ has central charge $1-12q^2$. Reversing the Heisenberg-sign convention would rewrite the same statement with a real background charge.

Assume also that the cubic image is an ordinary differential polynomial of weight three in these fields, with derivative-free symbol fixed by the Casimir splitting above. This is only a matching problem for the stress tensor, the cubic field, and the OPE coefficients needed to compute their norms. It is weaker than constructing the full principal W algebra, but stronger than an ordinary infrared expansion around a fixed tensor vev.

Write $T=T_{N-1}$, $P=P_3^{(N-1)}$, and $c=c_{N-1}$. The most general weight-three ansatz with the required symbol is

$$
P_3^{(N)}\longmapsto
P+a:JT:+b:J^3:+d_1:J\partial J:+d_2\partial^2J+d_3\partial T,
$$

where

$$
a=\frac6\gamma,\qquad b=-\frac{N-2}{\gamma}.
$$

The coefficient of $P$ is one because its vacuum function is the lower-rank power sum. For $N=3$, the lower-rank theory is $A_1$ and $P=0$.

## Ward identity

The cubic field is a Virasoro primary. Applying $L_1,L_2,L_3$ for the improved stress tensor fixes

$$
d_1=3qb,\qquad d_2=q^2b,\qquad d_3=\frac{qa}{2},
$$

and leaves the single consistency equation

$$
ac+6b(1-4q^2)=0.
$$

It holds identically:

$$
c_{N-1}=(N-2)(2N-1)^2
=(N-2)(1+4N(N-1)).
$$

For clarity, the mode calculation uses

$$
[L_n,J_{-m}]=mJ_{n-m}-q\,n(n+1)\delta_{n,m}.
$$

The states corresponding to $:JT:$, $:J^3:$, $:J\partial J:$, $\partial^2J$ and $\partial T$ are respectively $J_{-1}L_{-2}|0\rangle$, $J_{-1}^3|0\rangle$, $J_{-1}J_{-2}|0\rangle$, $2J_{-3}|0\rangle$ and $L_{-3}|0\rangle$. The $L_1$ equations determine all three derivative coefficients; the $L_2$ equation is the consistency equation displayed above, and $L_3$ is then automatic.

Thus anomaly matching, the scalar Casimir splitting, and primarity determine the complete candidate cubic image once the matching framework exists.

## Norm recursion

Compute the coefficient of the sixth-order pole by Wick contraction in the proposed target algebra. The relevant self-pairings are

| Field | Sixth-order coefficient |
| --- | --- |
| $:JT:$ | $c/2$ |
| $:J^3:$ | $6$ |
| $:J\partial J:$ | $-10$ |
| $\partial^2J$ | $120$ |
| $\partial T$ | $-10c$ |

Cross-pairings of these five fields vanish, and $P$ has zero pairing with them. The negative coefficients are ordinary derivative two-point signs; this calculation is of a bilinear OPE coefficient, not a claim that the improved Heisenberg realization has the standard positive Fock-space Hermitian form.

It follows that

$$
\begin{aligned}
n_3(N)-n_3(N-1)
={}&\frac{18c_{N-1}}{N(N-1)}+90c_{N-1}\\
&+\frac{6(N-2)^2}{N(N-1)}+90(N-2)^2
+120N(N-1)(N-2)^2.
\end{aligned}
$$

Starting from $n_3(2)=0$, the unique solution is exactly

$$
\boxed{
n_3(N)=\frac{6c_N(N-2)(N+1)^2}{N}.
}
$$

For example, this gives $n_3(3)=3136$, $n_3(4)=18225$ and $n_3(5)=313632/5$. Direct symbolic subtraction of the displayed closed form at $N$ and $N-1$ gives the recursion with zero residual. The same check verifies the primarity consistency equation.

This calculation explains why a scalar Gaussian or Dunkl pairing alone can miss the target: the derivative corrections fixed by the background charge contribute essentially to the sixth-order pole.

## Physical gap

A generic tensor vev preserves the Poincaré charge $q_{\mathrm{HT}}$, but breaks the conformal supercharge in the specified $\mathbb Q_\chi$. The earlier five-sphere construction controlled an undeformed HT response and did not produce a conformal vertex-algebra matching. Moreover, an infrared expansion around a fixed vev can contain inverse vev coefficients and infinitely many derivative terms; it need not be an ordinary weight-graded polynomial embedding into $V_{A_{N-2}}\otimes\mathcal H_J$.

The central-charge difference fixes $q^2$ within the displayed improved-stress-tensor ansatz. It does not establish that this ansatz is the image of the actual ultraviolet stress tensor, nor that the cubic OPE norm is preserved. Importing the known principal-W Miura recursion would assume the desired identification. The recursion above was instead derived as an explicit sufficient physical bridge.

One possible narrower target is an Omega-deformed HT Ward/localization calculation that preserves the stress and cubic two-point pairings across this partial tensor flow, including the Wess–Zumino/descent contributions responsible for the improvement. [Bobev–Bomans–Gautason, arXiv:2010.02267v2](https://arxiv.org/abs/2010.02267v2) identifies the Omega-deformed supercharge with the chiral charge, but does not supply this operator matching. A proof only through the cubic sixth-order pole would suffice; a complete map on all higher-spin operators is unnecessary.

## Other physical route

The ordinary stress-tensor Ward identity fixes the $T P_3 P_3$ coefficient relative to $n_3$ but leaves $n_3$ itself free. Its value is a two-point datum of the $\mathcal D[3,0]$ multiplet, whereas the known gravitational and R-symmetry anomalies belong to the stress-tensor source multiplet.

To formulate an anomaly computation for $n_3$, one would need an additional source $j$ for the dimension-six scalar $P_3$. Its quadratic type-B source anomaly has the flat-space form proportional to $n_3\int j\Box^3j$, with the appropriate R indices. The standard anomaly polynomial does not fix this new source coefficient. Thus ordinary anomaly matching is insufficient unless supersymmetry relates the required source completion to already known data; no such relation has been derived in this exploration.

Likewise, compactification to four-dimensional $\mathcal N=4$ SYM or a five-dimensional localization matrix model is not by itself a norm-preserving map. The stress central charges already change under compactification, demonstrating that protected spectra or ring assignments do not guarantee equality of ultraviolet six-dimensional two-point normalizations. A localization proposal must identify the actual cubic insertion and its normalization before its moments can determine this $n_3$.

## Assessment

The physical cubic normalization has not been independently calculated here. However, the remaining task can now be stated as a finite matching problem: justify the improved stress-tensor image and cubic pairings for one rank-reducing tensor flow. All derivative coefficients and the complete rank recursion then follow from Ward identities, and the recursion yields precisely the parameter required for the principal identification.
