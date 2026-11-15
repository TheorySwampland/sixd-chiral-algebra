# The E6 BC row and the primitive degree twelve coupling

The singular OPE of the primary fields \(B=w_6\) and \(C=w_8\) is completely determined by two new rational correlators and the previously computed composite Gram matrix. In particular, the coupling to the primitive weight-twelve field is fixed and nonzero. This is an actual quantum-row calculation under the physical PBW and real-normalization inputs of [the seed note](e6-quantum.md); no principal W-algebra coefficient is inserted. New deductions dated 2026-11-15 await independent review.

## Notation and channel

Keep unit real primary fields \(A,B,C,D\) of weights \(5,6,8,9\), and the unit weight-ten primary \(S\) from the \(AA\) OPE. The known couplings are

\[
g=C_{AAB},\quad j=C_{AAC},\quad e=C_{ABD},\quad
a=C_{BBB},\quad b=C_{BBC},\quad s_0=C_{AAS},\quad v=C_{BBS},
\]

with field signs as in the seed note. Define the new lower couplings

\[
k=C_{BCC},\qquad t=C_{BCS}.
\]

The complete even singular primary-channel list for \(BC\), whose total weight is fourteen, consists of \(B,C,S\) and the three-dimensional weight-twelve primary space. There is no even primary at weight thirteen. The weight-twelve space contains two known composite directions and one primitive direction.

## The triple B correlator

Normalize

\[
F(z)=\frac{\langle C(\infty)B(1)B(z)B(0)\rangle}{ab},
\qquad r=k/a,\qquad \rho=vt/(ab).
\]

The singular \(BB\) channels at zero and one have weights \(6,8,10\), with normalized coefficients \(1,r,\rho\). Their descendants are fixed by Ward identities. The rational principal-part sum satisfies the full permutation relation \(F(z)=z^{-10}F(1/z)\) precisely when

\[
r=\frac{64694}{91079}\rho
-\frac{159849491262824}{135894434245665}.
\]

This leaves one parameter. Both \(a\) and \(b\) are already nonzero in the direct seed solution, so this normalization introduces no unexamined branch.

## The BCBC correlator fixes that parameter

Consider

\[
K(z)=\langle B(\infty)C(1)C(z)B(0)\rangle.
\]

The origin-channel primary coefficients at weights \(6,8,10,12\) are

\[
b^2,\quad a^2r^2,\quad a^2b^2\rho^2/v^2,\quad Z_{12}.
\]

Here \(Z_{12}\) is the complete squared norm of the weight-twelve primary projection of \(BC\), including all three directions. The crossed \(BB/CC\) coefficients at weights \(0,6,8,10,12,14\) are

\[
1,\quad a^2r,\quad p_8,\quad p_{10},\quad p_{12},\quad p_{14}.
\]

The last two are unrestricted contractions over the full corresponding primary spaces. No composite channel is dropped.

Requiring decay \(K(z)=O(z^{-8})\) gives seven linear equations in the five remaining block coefficients, with polynomial dependence on \(r\). The two compatibility conditions have, up to nonzero rational constants, the respective numerators

\[
\begin{aligned}
&(11642524821165r+10511936419336)
(539165014823404216413893370945r+842079308183498780995811661736),\\
&(11642524821165r+10511936419336)
(51771957185577374927535719372385r+84698965846729850747625282964648).
\end{aligned}
\]

The second factors have different roots. Hence the unique allowed value is

\[
r=-\frac{10511936419336}{11642524821165},\qquad
\rho=\frac{31436070985200470688}{81676772633011645565}.
\]

This calculation uses polynomial compatibility, with no division by \(k\) or \(t\). The unique resulting rational correlator satisfies the full identity \(K(z)=z^{-16}K(1/z)\). Its weight-twelve norm is

\[
Z_{12}=\frac{3932145492391160837990253170137786173824}{390144372718139741444201873852991591796875}.
\]

It also fixes

\[
\begin{aligned}
bC_{CCC}&=\frac{2135109160699568295564931}{999187936668730928184609375},\\
vC_{CCS}&=\frac{458723236629632103488128}{1283604728356421548241328125}.
\end{aligned}
\]

The complete crossed weight-twelve and fourteen aggregates are retained in the script output. The independent \(AACC\) calculation in [the AC note](e6-ac-row.md) gives compatible lower couplings and additional crossed projections.

## Resolving the weight twelve vector

Let \(P_{AA}\) and \(P_{BB}\) be the primary projections of \(A_{(-3)}A\) and \(B_{(-1)}B\). Their exact two-by-two Gram matrix \(G\) is given in [the seed note](e6-quantum.md). The regular coefficient of the normalized triple-B correlator gives

\[
\frac{\langle P_{BC},P_{BB}\rangle}{ab}
=\frac{95873024799548616498189493905032}{22142043636932240818871075108125},
\]

where \(P_{BC}\) is the primary projection of \(B_{(1)}C\). The independent \(BCAA\) correlator from the AC calculation gives

\[
\langle P_{BC},P_{AA}\rangle
=\frac gj\frac{8261564173999648315575052288}{157842969573958329296483534375}.
\]

Inverting \(G\), the exact composite part of \(P_{BC}\) is

\[
\frac gj\left(
\frac{186804739024372727488000974400211}{94217858121069807749914562970816600}P_{AA}
+\frac{1027833828308718523696533296}{470770570157230168635403504407}P_{BB}
\right).
\]

Choose the unit primitive primary \(E=w_{12}\) orthogonal to these two composite directions and with positive \(\ell=C_{BCE}\). The remaining squared norm is

\[
\ell^2=Z_{12}-\langle P_{BC}^{\mathrm{comp}},P_{BC}^{\mathrm{comp}}\rangle
=\frac{10546226944984861542402141723264}{1058179279631187519856520468984375}>0.
\]

Thus

\[
P_{BC}=P_{BC}^{\mathrm{comp}}+\ell E.
\]

Every singular primary coefficient of \(BC\) is now fixed: \(b,k=ra,t=\rho ab/v\), the two displayed composite coefficients, and \(\ell\). All descendants follow from the Virasoro Ward identities. This also provides an explicit nondegenerate normalization of the last primitive generator for the remaining \(AE\) and \(BE\) rows.

## Reproduction and next row

Run `uv run research/sixd-ade-chiral-algebra/work/e6-bc-row.py`. The [script](e6-bc-row.py) constructs both rational functions, derives the polynomial compatibility conditions and their gcd, verifies full inversion, subtracts the two composite directions, and computes the positive primitive norm. It was executed successfully. Its inputs are the previously derived low couplings, the exact composite Gram matrix, and the \(BC/AA\) projection from the independent AC computation.

The primitive part of the \(AAB\) Jacobi identity gives \(C_{ADE}=9j\ell/(8e)\), as derived in the algebraic projection calculation. Together with the complete \(AD\) composite projections this closes that row as well. The remaining base-row calculations are \(BD,AE,BE\); they are not replaced by the nonzero value of \(\ell\).
