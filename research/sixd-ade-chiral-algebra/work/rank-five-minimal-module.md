# Rank five endpoint and a minimal module obstruction

At the lower coupling endpoint in [rank five spectrum](rank-five-spectrum.md), a conformal principal W5 subalgebra would be incompatible with the physical A5 character and the R parity of the primitive degree-six field. The obstruction is already visible at relative levels one and two. It can be proved directly from the cubic-current commutator, avoiding any assumption about an entire minimal-module character or division by a zero cubic charge. This is a conditional endpoint exclusion: constructing the proposed subalgebra, or the finite mode stability needed for the quotient argument, remains separate.

This derivation, dated 2026-11-15, awaits independent review.

The [endpoint subalgebra argument](rank-five-endpoint.md) subsequently supplies closure. The [rank-five synthesis](rank-five-identification.md) supplies the required finite vacuum dimensions without assuming global simplicity of the auxiliary W5 algebra, so the obstruction can be applied in that proof.

## Endpoint assumption and the quotient

The physical charge is \(c=845\), and the lower endpoint is

\[
x_-=(C_{334})^2=\frac{18213888}{692621995}.
\]

The primitive weight-six coupling \(C_{35}^{6}\) vanishes there. Suppose that the fields of weights \(2,3,4,5\) generate a conformal vertex subalgebra \(B\subseteq V_{A_5}\), with the principal W5 OPE and its vacuum dimensions through weight eight. Only those low dimensions are used below; global simplicity of \(B\) is stronger than necessary.

Then \(M=V_{A_5}/B\) is a \(B\)-module with no weights below six, and

\[
\dim M_6=1,\qquad\dim M_7=1,\qquad\dim M_8=2.
\]

The nonzero top class \(\phi\) is represented by the actual primitive degree-six half-BPS field, after the permitted triangular change of its generator. Its conformal weight is \(h=6\).

For comparison, if the full vacuum character of \(B\) is \(P_{2,3,4,5}\), then before weight twelve the character difference is

\[
P_{2,3,4,5,6}-P_{2,3,4,5}
=q^6(1+q+2q^2+4q^3+8q^4+\cdots).
\]

The coefficients at relative levels three and four are four and eight, not the Virasoro partition numbers three and five. The proof needs only the first three coefficients, so this distinction does not weaken the obstruction.

## Cubic charge and the first two levels

Use physical mode notation \(W(z)=\sum_mW_mz^{-m-3}\) for the weight-three current, normalized by the leading self-OPE coefficient \(c/3\). All positive modes annihilate \(\phi\) in the quotient because they lower its weight below six.

The R parity of \(W\) is odd, while the one-dimensional top of \(M\), represented by the degree-six Casimir, is even. The parity is preserved by the physical OPE and by \(B\). Thus

\[
W_0\phi=0.
\]

There is only one level-one state. The Virasoro descendant \(L_{-1}\phi\) is nonzero since \(h=6\), so \(W_{-1}\phi\) must be proportional to it. Applying \(L_1\) and using

\[
[L_m,W_n]=(2m-n)W_{m+n}
\]

shows that the proportionality coefficient is zero: \(L_1W_{-1}\phi=3W_0\phi=0\), whereas \(L_1L_{-1}\phi=12\phi\). Hence \(W_{-1}\phi=0\).

At level two the two Virasoro descendants are independent. Their usual Ward matrix, relative to the top state, is

\[
\begin{pmatrix}4h+c/2&6h\\6h&4h(2h+1)\end{pmatrix}_{h=6,c=845}
=\begin{pmatrix}893/2&36\\36&312\end{pmatrix},
\qquad\det=138012\ne0.
\]

This independence can be read purely algebraically by applying positive Virasoro modes to an alleged relation; no positive-definite form on the quotient module is required. Since these two descendants exhaust \(M_8\), write \(W_{-2}\phi\) as their linear combination. Both \(L_2W_{-2}\phi=6W_0\phi\) and \(L_1^2W_{-2}\phi\) vanish. Invertibility of the matrix forces

\[
W_{-2}\phi=0.
\]

## The contradiction from a universal commutator

The physical cubic self-OPE has only the vacuum Virasoro family and the quartic primary in its singular terms. With \(\Lambda=:TT:-\tfrac3{10}\partial^2T\) and quartic coupling \(\gamma\), its two relevant mode commutators are

\[
[W_1,W_{-1}]=-	frac15L_0+\frac{32}{5c+22}\Lambda_0+\gamma U_0,
\]

\[
[W_2,W_{-2}]=\tfrac85L_0+\frac{64}{5c+22}\Lambda_0+2\gamma U_0.
\]

These follow from the standard Ward-fixed self-OPE; equivalently they are the level-one and level-two relations in Gaberdiel–Gopakumar, [arXiv:1205.2472v2](https://arxiv.org/html/1205.2472v2), Appendix B, equations (B.95) and (B.99), with \(N_3=2/5\). The quartic and nonlinear terms cancel in their combination:

\[
\boxed{[W_2,W_{-2}]-2[W_1,W_{-1}]=2L_0.}
\]

Applying this to \(\phi\), the left side vanishes because both positive modes and both negative modes in question annihilate \(\phi\). The right side is \(12\phi\ne0\). This contradiction excludes the proposed quotient module and hence excludes the assumed conformal W5 subalgebra inside the specified physical spectrum.

The argument does not need a complete classification of minimal representations. It also avoids using formulas obtained by dividing by the cubic eigenvalue: that eigenvalue is zero here.

## Exact minimal weight comparison

The actual finite-central-charge equations provide a useful additional check. Gaberdiel–Gopakumar equations (3.36)–(3.38), with \(\mu=5\) and \(c=845\), give the candidate cubic

\[
(841h-2535)(2h+5)(25h+338)=0.
\]

Its roots are

\[
\frac{2535}{841},\qquad -\frac52,\qquad-\frac{338}{25}.
\]

The two negative roots are the two finite W5 fundamental degenerate dimensions. They also follow from the Toda formula

\[
h_{\mathrm{fund}}(b)=-\frac{4}{2}\left(1+\frac65b^2\right)
\]

at \(b^2=24/5\) and \(5/24\). The positive root is the third universal-W candidate; Section 3.3 distinguishes it from the two modules that descend to the finite W algebra. No root equals six, even if the extra universal candidate is retained. The cubic evaluates to \(20831256\) at six.

These are exact quantum values, not the large-central-charge approximation \((1\pm\mu)/2\). Because the derivation of the final universal cubic uses a division by the cubic charge in Appendix B, the direct commutator contradiction above is the appropriate proof for the zero-charge physical candidate; the listed roots are a consistency check rather than a substitute for that proof.

## What would complete the endpoint exclusion

Full subalgebra closure is sufficient but not necessary. The contradiction needs only a well-defined finite quotient on which the relevant \(W_{\pm1},W_{\pm2},W_0\) actions and Virasoro modes descend. At the endpoint, the vanishing primitive \(C_{35}^{6}\) removes that field from the \(W_3W_5\) singular OPE; a low Jacobi identity also relates its \(W_4W_4\) coupling to this one. Proving stability of the lower-generator normal spans under the specific modes used above may therefore be enough, without identifying the whole W5 subalgebra first.

That finite-stability step is not proved in this note. The result establishes the representation-theoretic obstruction once the quotient exists; it must not be used to assume that quotient's existence.
