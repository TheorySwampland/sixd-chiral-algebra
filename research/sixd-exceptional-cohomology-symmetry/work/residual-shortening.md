# Residual shortening and exceptional reducibility

Status: derived during the initial exploration on 2026-11-15; not independently reviewed. The table below settles which physical residual parabolic Verma modules are reducible. The separate [free tensor construction](free-tensor-construction.md) supplies the extensions for every allowed shortened quotient.

## Source

* Bhattacharya, Bhattacharyya, Minwalla, and Raju, [0801.1435v2](https://arxiv.org/abs/0801.1435v2), Sections 3.5–3.6, supplies the highest weights of the residual cohomology modules. Their translation to true six-dimensional primary labels is recorded in [the spectral route](spectral-route.md).
* Oshima and Yamazaki, [1603.06705v1](https://arxiv.org/abs/1603.06705v1), Section 4, supplies the parabolic determinant criterion. An empty set of possible determinant roots implies irreducibility. The lemma with source label `lem.empty` states that a nonempty set of isotropic determinant roots implies reducibility. The latter is stronger than merely observing ordinary Verma atypicality.
* Dobrev, [hep-th/0201076v4](https://arxiv.org/abs/hep-th/0201076v4), Section 3.2, gives the six-dimensional positive-energy unitary classification. Its scalar isolated family allows arbitrary dominant compact R-symmetry weights.
* Buican, Hayling, and Papageorgakis, [1606.00810v4](https://arxiv.org/abs/1606.00810v4), Appendix D.3, gives the refined Schur contributions used for the comparison below. The appendix expression for the B family has transverse character \(\chi_{c_1}\); the body expression with \(\chi_{c_1+1}\) should not be substituted for it.

All root calculations and the scalar null calculation below are direct derivations.

## Root convention

Use an orthogonal basis \(\epsilon_1,\epsilon_2,\epsilon_3,\delta\) with \((\epsilon_i,\epsilon_j)=\delta_{ij}\), \((\delta,\delta)=-1\). Choose positive compact roots \(\epsilon_i-\epsilon_j\) for \(i<j\) and \(2\delta\), positive noncompact even roots \(-\epsilon_i-\epsilon_j\), and positive odd roots \(-\epsilon_i\pm\delta\). The Levi algebra is \(\mathfrak{sl}_3\oplus\mathfrak{sl}_2\oplus\mathbb C e\), and positive noncompact modes lower the physical grading.

The super Weyl vector is

\[
\rho=\epsilon_1-\epsilon_3+\delta.
\]

Write a highest weight as \(\lambda=\sum_i l_i\epsilon_i+r\delta\). For the Kac–Rudakov compact labels \((p,q;r;y)\),

\[
l_1-l_2=p,\qquad l_2-l_3=q,\qquad
l_1+l_2+l_3=2D=-3y.
\]

Thus

\[
(l_1,l_2,l_3)
=\frac13(2D+2p+q,\;2D-p+q,\;2D-p-2q).
\]

An odd determinant root is present precisely when one of

\[
l_1+1,\quad l_2,\quad l_3-1
\]

equals \(r+1\) or \(-(r+1)\). On the physical nonvacuum range below, only the positive sign can occur. Its three hyperplanes are

\[
D=\frac{3r-2p-q}{2},\qquad
D=\frac{3r+3+p-q}{2},\qquad
D=\frac{3r+6+p+2q}{2}.
\]

The possible even determinant roots would require

\[
-(l_i+\rho_i+l_j+\rho_j)\in\mathbb Z_{>0}.
\]

All those pair sums are strictly positive in the physical nonvacuum table. There are no nonisotropic odd roots in this algebra. Therefore the odd-root test is both necessary and sufficient for reducibility here, by the cited parabolic determinant result. The vacuum should be handled separately as the trivial representation.

## Physical table

Let \((a,b,c)\), \(a\geq b\geq |c|\), be the true compact \(\mathfrak{so}_6\) primary weights. Let \(k\geq k_1\geq0\) be the normalized compact R-symmetry weights of 0801.1435, so that \(r=2k_1\) and put \(\eta=k-k_1\). The Dynkin convention of the physical paper is opposite to the Kac–Rudakov convention: \((p,q)=(Q_{\mathrm{phys}},P_{\mathrm{phys}})\). This is fixed by the fact that the translation representation is dual fundamental in the latter convention.

| Six-dimensional family | \((p,q)\) | Residual \(D\) | \((l_1,l_2,l_3)\) | Reducible exactly when |
| --- | --- | --- | --- | --- |
| A, regular threshold | \((b+c,a-b)\) | \(a+b-c+3k+6\) | \((a+b+2k+4,a-c+2k+4,b-c+2k+4)\) | Never |
| B, \(b=c\) | \((2b,a-b+1)\) | \(a+3k+4\) | \((a+b+2k+3,a-b+2k+3,2k+2)\) | \(\eta=0\) |
| C, \(a=b=c\) | \((2a+1,0)\) | \(a+3k+2\) | \((2a+2k+2,2k+1,2k+1)\) | \(\eta=0,\tfrac12\) |
| D, scalar | \((0,0)\) | \(3k\) | \((2k,2k,2k)\) | \(\eta=0,\tfrac12,1\) |

For example, the smallest pair sum for A is \(a+b-2c+4k+7>0\), for B it is \(a-b+4k+4>0\), for C it is \(4k+1>0\), and for a nonvacuum scalar D it is \(4k-1\geq1\), since \(k\geq\tfrac12\). These inequalities explicitly remove the even-root part of the determinant test.

Outside the reducibility loci, the physical irreducible residual module is the parabolic Verma module itself. The PBW construction in [the algebraic route](algebra-extension.md) then supplies an exceptional extension with the same vector space, irrespective of its multiplicity in the theory.

## Comparison with exceptional degeneracy

Use the complete exceptional degeneracy list quoted in the algebraic route. On the reducibility loci above, the residual highest weight belongs to that list precisely in the following cases:

* B with \(\eta=0\) and \(b=0\), giving the exceptional C family \(p=0\), \(y=-2q/3-r-2\).
* Scalar D with \(\eta=0\), giving exceptional A at \(p=q=0\), \(y=-r\).
* Scalar D with \(\eta=1\), giving exceptional C at \(p=q=0\), \(y=-r-2\).

The remaining shortened residual modules have irreducible exceptional induced modules. An isolated such residual irreducible cannot extend: the same-top induced exceptional module would have to map onto a proper residual quotient. Whether an obstruction from one summand survives in a larger state space must use a module-filtration argument, rather than assuming every residual summand is separately preserved by an arbitrary exceptional action.

Membership in the exceptional degeneracy list is only a necessary test for a shortened quotient. In the three matching cases the separate [free tensor construction](free-tensor-construction.md) proves that the exact irreducible residual quotients extend, using explicit primaries in unitary free-tensor products. No character coincidence is substituted for that construction.

## Explicit scalar middle null

The intermediate scalar value \(D=\tfrac32(r+1)\) is a real shortening condition, not a spurious root test. Let \(v\) be the compact highest vector of a scalar top. In a tensor presentation of \(\mathfrak{osp}(6|2)\), write the compact \(\mathfrak{gl}_3\) generators as \(A_i{}^j\), the \(\mathfrak{sl}_2\) Cartan as \(h\), odd raising generators as \(Q_i^+\), and the opposite odd generators as \(S_-^j\). Normalize them by

\[
\{S_-^j,Q_i^+\}=A_i{}^j-\delta_i{}^j h,
\qquad
[A_i{}^j,Q_k^+]=\delta_k{}^jQ_i^+,
\qquad
[h,Q_i^+]=Q_i^+.
\]

On \(v\), \(A_i{}^jv=t\delta_i{}^jv\), \(hv=rv\), with \(t=2D/3\). Directly commuting through two odd generators gives

\[
S_-^k Q_i^+Q_j^+v
=(t-r-1)(\delta_i{}^k Q_j^+-\delta_j{}^kQ_i^+)v.
\]

The other \(S\) generators annihilate this vector by compact \(\mathfrak{sl}_2\) highest-weight relations. Hence the compact highest member of \(\wedge^2\mathbf3\otimes V_{r+2}\) is singular at \(t=r+1\). Its norm vanishes there, whereas the first-level norm is proportional to \(t-r=1\); the first-level descendants survive. The explicit extra exceptional generator in the algebraic route maps this null to a surviving first-level descendant, giving a direct obstruction for the isolated module.

There is no justification for excluding this value merely by demanding abstract unitarity. The six-dimensional scalar D family of Dobrev admits R-weights with \(\eta=\tfrac12\), and its cohomology gives this residual module. The question concerns exact ADE operator spectra, so an exclusion has to be a further physical fact about which unitary multiplets occur.

## Schur interpretation

In the notation of 1606.00810, the second SO(5) Dynkin label is \(d_2=2\eta\). The unmatched shortened families are

\[
\mathcal B[c_1>0,c_2,0;d_1,0],\quad
\mathcal C[c_1,0,0;d_1,0],\quad
\mathcal C[c_1,0,0;d_1,1],\quad
\mathcal D[0,0,0;d_1,1].
\]

Appendix D.3 assigns them transverse \(SU(2)\) characters of respective highest weights \(c_1,c_1+2,c_1+1,1\), all nonzero. Their sign is always \((-1)^\ell\) for that transverse highest weight \(\ell\). The matching shortened cases have \(\ell=0\). Thus the algebraic obstruction list agrees exactly with the spinful Schur list.

The spectral route investigates whether the physical refined Schur index excludes that list for each ADE theory. For any fixed \(\ell\), contributions have a common sign, so a character expansion with no \(\ell>0\) term cannot hide such multiplets by cancellation. This is stronger evidence than an unrefined index. It remains essential to establish the refined character statement for the actual theory and to settle the matching exceptional quotients.
