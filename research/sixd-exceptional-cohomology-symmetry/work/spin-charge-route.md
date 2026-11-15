# Spin and R-symmetry center

Status: physical restriction derived from the standard combined spin/R background structure, 2026-11-15. This is a partial exclusion of the obstructed multiplets, not a proof of their complete absence.

## Background evidence

Samuel Monnier, [*The global anomalies of (2,0) superconformal field theories in six dimensions*, 1406.4540v2](https://arxiv.org/abs/1406.4540v2), Section 5.2, describes the background data for an ADE theory using an oriented rank-five R-symmetry bundle \(N\), satisfying \(w_2(TM)+w_2(N)=0\), and a spin structure on \(TM\oplus N\). His later [*The anomaly field theories of six-dimensional (2,0) superconformal theories*, 1706.01903v2](https://arxiv.org/abs/1706.01903v2), Section 2.1, repeats this structure and explains its necessity for the tensor-branch fermions; a separate spin structure on \(TM\) is not required.

The global anomaly derivation in these papers is established for A type through M5-branes and extended conjecturally to D and E; the later paper explicitly states this qualification in its introduction. The background structure is presented for general ADE, but these sources do not give an axiomatic construction of every interacting theory on every such background. Consequently, using it as an exact all-ADE condition is a physical structural input, not a theorem proved solely from the abstract superconformal representation algebra.

## Local implication

The inverse image of \(SO(6)\times SO(5)\) in \(\operatorname{Spin}(11)\) is

\[
G=\bigl(\operatorname{Spin}(6)\times\operatorname{Spin}(5)_R\bigr)
/\langle(-1,-1)\rangle.
\]

A spin structure on \(TM\oplus N\), together with its orthogonal splitting, is precisely a lift to this combined group. If genuine local fields of the exact theory are defined using this background alone, their tangent/R representations must descend to \(G\). Thus the diagonal element acts trivially and

\[
(-1)_R=(-1)_{\operatorname{Spin}(6)}=(-1)^F.
\]

The second equality is ordinary spin-statistics. A scalar in a spinor representation of \(\operatorname{Spin}(5)_R\) violates this condition: it would require an additional lift of the R bundle not supplied by a general combined background. Operators attached to extended objects can have different transformation issues, but the problem expressly asks for genuine vacuum local operators without defects.

This is an inference from the global background structure. Merely checking the free tensor multiplet does not prove it for the interacting origin: in a tensor-branch argument alone, additional massive or tensionless degrees of freedom could carry the extra diagonal central character. Exact covariance under the combined group is the premise that excludes that loophole.

## Restriction on the obstructed list

Use the Lorentz Dynkin labels \([c_1,c_2,c_3]\) and SO(5) labels \([d_1,d_2]\) of 1606.00810, with \([1,0]\) the R-vector and \([0,1]\) the R-spinor. The two central characters are

\[
(-1)_{\operatorname{Spin}(6)}=(-1)^{c_1+c_3},
\qquad (-1)_R=(-1)^{d_2}.
\]

The descent condition is therefore

\[
c_1+c_3\equiv d_2\pmod2.
\]

Applied to the shortened modules in [the residual classification](residual-shortening.md), it gives:

| Obstructed family | Combined-group restriction | Transverse Schur label \(\ell\) |
| --- | --- | --- |
| \(\mathcal B[c_1>0,c_2,0;d_1,0]\) | \(c_1\) even | \(c_1\), hence even and positive |
| \(\mathcal C[c_1,0,0;d_1,0]\) | \(c_1\) even | \(c_1+2\), hence even and positive |
| \(\mathcal C[c_1,0,0;d_1,1]\) | \(c_1\) odd | \(c_1+1\), hence even and positive |
| \(\mathcal D[0,0,0;d_1,1]\) | Impossible | \(1\), excluded |

In particular, this mechanism excludes the scalar intermediate shortening family \(D=\tfrac32(r+1)\). It also excludes every odd transverse-spin highest weight in the obstructed list. It does not exclude the remaining even \(\ell>0\) representations. For instance, \(\mathcal B[2,c_2,0;d_1,0]\) and \(\mathcal C[0,0,0;d_1,0]\) satisfy the combined spin/R condition while remaining on the algebraic obstruction list.

Thus the spin/R center is a useful all-ADE structural restriction if the standard background prescription is accepted, but it cannot by itself finish #92. A mechanism eliminating integer transverse-spin Schur operators is still required.
