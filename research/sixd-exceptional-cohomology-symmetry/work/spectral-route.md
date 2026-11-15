# Spectral route

Research date: 2026-11-15. This note separates exact consequences of superconformal representation theory from proposed descriptions of interacting cohomology. The independent index route recorded here retains a D/E input gap. The later [direct stress-mode argument](../output/report.md) settles the representation-only statement without that index premise, awaiting independent review.

## Positive grading

Write \(S=J_1+J_2+J_3\) and \(R=R_1+R_2\). On harmonic representatives of the specified holomorphic cohomology,

\[
H-S-2R=0.
\]

The three supercharges obtained by changing two spatial spin signs of the selected supercharge give nonnegative anticommutators

\[
H-J_i+J_j+J_k-2R\geq0,
\qquad\{i,j,k\}=\{1,2,3\}.
\]

This follows by the compact \(SO(6)\) Weyl symmetry applied to the anticommutator fixed in the question; no dynamical spectrum assumption is needed. Subtracting the harmonic equality gives \(J_j+J_k\geq0\) for each pair, hence \(S\geq0\). Therefore

\[
D=\frac{3H+S}{4}\geq\frac34H\geq0.
\]

The charge of \(Q_{\mathrm{hol}}\) under \(D\) vanishes. A holomorphic translation has \(D\)-charge one. If \(\partial_i\) in the formal vector-field realization maps to that translation, the Euler element \(\mathcal E=\sum z_i\partial_i\) maps to \(-D\): its bracket with \(\partial_i\) is \(-\partial_i\). The grading normalization agrees with the compact residual generator \(E=4D\) in Bhattacharya–Bhattacharyya–Minwalla–Raju (BBMR), [0801.1435v2](https://arxiv.org/abs/0801.1435v2), §3.5, equations (3.13)–(3.14), after reversing their third spatial Cartan convention.

On harmonic states \(H=S+2R\) is half-integral, so the bound \(H\leq4D/3\), together with the finite-dimensional energy sectors stipulated in the question, gives finite-dimensional fixed-\(D\) spaces. The only \(D=0\) state is the vacuum under the usual unique-vacuum assumption for the simple interacting theory. See [topology reduction](topology-reduction.md) for the application to formal modes.

## Residual module dictionary

Use the true six-dimensional superconformal-primary labels of BBMR: spatial orthogonal weights \((a,b,c)\), with \(a\geq b\geq|c|\), and normalized \(Sp(4)\) weights

\[
k=(\ell_1+\ell_2)/2,
\qquad k_1=(\ell_1-\ell_2)/2,
\]

where \((\ell_1,\ell_2)\) are the \(SO(5)\) orthogonal highest weights. The residual \(\mathfrak{sl}_2\) Dynkin label is \(r=2k_1\). Let \((P,Q)\) denote the residual \(\mathfrak{sl}_3\) labels in BBMR's convention. The following table translates BBMR equations (3.17)–(3.20) out of their shifted \(c(\cdots)\) notation into actual primary weights.

| Family | Six-dimensional primary energy | Restriction | Residual \((P,Q)\) | Residual primary \(D\) | Residual primary parity |
| --- | --- | --- | --- | --- | --- |
| A | \(a+b-c+4k+6\) | General \((a,b,c)\) | \((a-b,b+c)\) | \(a+b-c+3k+6\) | \(2b+1\pmod2\) |
| B | \(a+4k+4\) | \(b=c\) | \((a-b+1,2b)\) | \(a+3k+4\) | \(2b\pmod2\) |
| C | \(a+4k+2\) | \(a=b=c\) | \((0,2a+1)\) | \(a+3k+2\) | \(2a+1\pmod2\) |
| D | \(4k\) | \(a=b=c=0\) | \((0,0)\) | \(3k\) | Even |

These are residual irreducibles, not merely terms in an unrefined index. BBMR's explanation below equations (3.17)–(3.20) constructs their primaries by applying respectively three, two, one, or zero appropriate supercharges. Their physical parity follows from that construction. For example, in family B two supercharges change the spatial weights by \((1,0,0)\) and the energy by one, giving \((P,Q)=(a-b+1,2b)\) and \(D=a+3k+4\).

The comparison to Kac–Rudakov's standard \(E(3,6)\) convention uses \((p,q)=(Q,P)\) when formal coordinates transform as the defining \(\mathbf3\), since their constant vector fields transform as its dual. The grading parameter is \(y=-2D/3\). For scalar family D this gives

\[
(p,q;r;y)=(0,0;2k_1;-2k).
\]

Thus its two negative-energy degenerate \(E(3,6)\) loci are \(k-k_1=0\) and \(k-k_1=1\). The intermediate value \(k-k_1=1/2\) is the scalar isolated-module obstruction found in [the algebra route](algebra-extension.md). It is an allowed abstract six-dimensional unitary multiplet; its physical occurrence is a separate question.

## Stress sector

The interacting stress multiplet begins with a scalar of physical energy four. Its harmonic scalar top is the residual \(\mathfrak{sl}_2\) triplet at \(D=3\). In the conventions of [2210.07910v1, finite.tex](../input/arxiv-2210.07910v1/source/finite.tex), lines 186–231, the proposed linear stress-sector module has character

\[
\frac{
t^3\chi_2(r)
-t^{7/2}\chi_1(r)\chi_{\overline{\mathbf3}}(z)
+t^4\chi_{\mathbf3}(z)
}{\prod_{i=1}^3(1-tz_i)}.
\]

It comes from the local \(E(3|6)\) current complex and has a natural exceptional action. Consequently removing the free tensor does not by itself produce a stress-sector obstruction. Identifying every physical state with the proposed finite-rank factorization model would be a stronger, unproved assertion.

There is also a concrete warning against that identification: the end of the same provided `finite.tex`, lines 530–543, explicitly reports a disagreement with Imamura's giant-graviton index at the first scalar coefficient at order \(q^3\). For type \(A_1\), in the variables used there, the model's scalar term differs by

\[
-\frac{x^3+x^4+x^5}{1+x}.
\]

This is a discrepancy of proposed character formulas. It is not a counterexample to existence of some exceptional action on the actual cohomology.

## Schur selection

Buican–Hayling–Papageorgakis (BHP), [1606.00810](https://arxiv.org/abs/1606.00810), §5 and Appendix D, uses \(SO(5)\) Dynkin labels \((d_1,d_2)\), so

\[
\ell_1=d_1+d_2/2,
\quad\ell_2=d_2/2,
\quad r=d_1,
\quad k-k_1=d_2/2.
\]

In particular, the potentially obstructed scalar family is \(\mathcal D[0,0,0;d_1,1]\). BHP §5.8 treats these as allowed unitary multiplets and explicitly constructs the \(d_1=0,1\) examples in §§5.8.4–5.8.5. Neither abstract unitarity nor the scalar D shortening condition excludes them.

Their occurrence in the actual type-A theories is constrained much more strongly. Beem–Rastelli–van Rees (BRvR), [1404.1079](https://arxiv.org/abs/1404.1079), §4.1, equation (4.12), gives the fully refined Schur index independent of the transverse \(SU(2)\) fugacity \(s\). The discussion immediately before that equation shows that spin statistics fixes the parity of a Schur operator by its transverse \(SU(2)\) spin. Consequently different physical parities cannot cancel within a fixed transverse \(SU(2)\) irreducible. An \(s\)-independent refined index therefore excludes nontrivial transverse \(SU(2)\) representations, without requiring an identification of the chiral algebra with a principal \(W\)-algebra.

The relevant BHP Schur characters are listed below. Here \(\chi_n(s)\) is the \(SU(2)\) character of Dynkin label \(n\), and the common factor \((1-q)^{-1}\) is displayed explicitly. Unlisted families have vanishing Schur character.

| Multiplet | Schur character |
| --- | --- |
| \(\mathcal B[c_1,c_2,0;d_1,0]\) | \((-1)^{c_1}q^{4+d_1+c_1/2+c_2}\chi_{c_1}(s)/(1-q)\) |
| \(\mathcal C[c_1,0,0;d_1,1]\) | \((-1)^{c_1+1}q^{7/2+d_1+c_1/2}\chi_{c_1+1}(s)/(1-q)\) |
| \(\mathcal C[c_1,0,0;d_1,0]\) | \((-1)^{c_1}q^{2+d_1+c_1/2}\chi_{c_1+2}(s)/(1-q)\) |
| \(\mathcal D[0,0,0;d_1,2]\) | \(q^{3+d_1}/(1-q)\) |
| \(\mathcal D[0,0,0;d_1,1]\) | \(-q^{3/2+d_1}\chi_1(s)/(1-q)\) |
| \(\mathcal D[0,0,0;d_1,0]\) | \(q^{d_1}/(1-q)\), for \(d_1>0\) |

**Resolved source correction:** the B-family formula in BHP's main-text equations (5.14) and (5.21) has \(\chi_{c_1+1}\), whereas Appendix D has \(\chi_{c_1}\). BRvR Appendix D, item i, directly constructs the Schur highest component of this multiplet as \([c_1,c_2+2,0;d_1+2,0]\). Its transverse \(SU(2)\) Dynkin label is therefore exactly \(c_1\). This independently establishes that BHP's Appendix-D formula is correct and the main-text shift is an error. The other formulas agree between the main text and Appendix D.

Subject to the cited refined type-A Schur result, the following exact physical multiplets are absent:

* \(\mathcal B[c_1,c_2,0;d_1,0]\) for \(c_1>0\).
* Every \(\mathcal C[c_1,0,0;d_1,0]\) and \(\mathcal C[c_1,0,0;d_1,1]\).
* Every \(\mathcal D[0,0,0;d_1,1]\).

These are precisely the incompatible families in [the residual-shortening analysis](residual-shortening.md). Together with the completed [free tensor construction](free-tensor-construction.md) of every allowed shortened quotient, this yields the extension criterion and type-A conclusion in [the report](../output/report.md).

## Free-theory realization

The good scalar family \(\mathcal D[0,0,0;r,2]\) occurs in tensor products of free tensor theories. Take two distinct species of free scalar \(\Phi_A^I\) and \(\Phi_B^J\). Their antisymmetric \(SO(5)\) projection is nonzero and is a superconformal primary: the diagonal \(S\) and \(K\) annihilate both tensor factors. It has energy four and \(SO(5)\) Dynkin label \((0,2)\), hence belongs to \(\mathcal D[0,0,0;0,2]\). Tensoring its highest state with \(r\) fresh free-scalar highest states gives a nonzero highest state with energy \(4+2r\) and label \((r,2)\). Its positive norm and quantum numbers force the stated D multiplet.

Similarly, once the seed \(\mathcal B[0,\ell,0;0,0]\) is realized, tensoring its superprimary with \(r\) fresh scalar highest states gives a positive-norm superprimary with Lorentz label \([0,\ell,0]\), \(SO(5)\) label \((r,0)\), and energy \(\ell+4+2r\). The unitary classification identifies it as \(\mathcal B[0,\ell,0;r,0]\). This is a tensor-product argument, so no coincident-operator contraction or renormalization assumption enters. BHP §5.6.1 describes the seed as the free higher-spin tower; the independent explicit residual-module construction in [free tensor construction](free-tensor-construction.md) handles every integer \(\ell\), including odd values that require distinguishable species.

These statements only use free theories as representation-theoretic existence models. They do not identify an interacting ADE theory with a free theory, nor assert equality of their multiplicities or products.

## ADE scope

BRvR's type-D and type-E formulas are presented as predictions in equations (4.16) onward. Later work, Duan–Nahmgoong, *Bootstrapping ADE M-strings*, JHEP 02 (2021) 057, [primary text](https://d-nb.info/1233573764/34), §4.2, discusses A/D instanton derivations and an ADE Casimir product formula (4.30). Its exceptional case depends on conjectural elliptic-genus information and is described as partially checked. Moreover its final formula takes further unrefinement \(\omega_1=\omega_2=\omega_3\); that specialization alone does not prove independence of the transverse fugacity required above.

The next physical input to establish is therefore fully refined transverse Schur neutrality for every ADE theory. A global identification of the \(Spin(5)_R\) center with fermion parity would exclude spinorial scalar tops, but it would not by itself exclude all higher transverse-spin B/C families. No such global-center assertion is being used as a theorem here.

## Source record

* BBMR source and PDF were downloaded from `https://arxiv.org/src/0801.1435v2` and `https://arxiv.org/pdf/0801.1435v2` to `/tmp/sixd-0801/`; key source labels are `crepa`, `cwib`, `cwic`, `cwid`, and `cwie`.
* BHP's source was downloaded from `https://arxiv.org/src/1606.00810` to `/tmp/sixd-1606/`; returned source filename is `arXiv_v4_b.tex`. Key source lines are 3168–3172, 3372–3373, 3479–3487, and Appendix D at 5288 onward.
* BRvR's source was downloaded from `https://arxiv.org/src/1404.1079` to `/tmp/sixd-1404/`; the directly relevant files are `appendices/A4_schur_operators.tex` and `sections/S41_index.tex`. The latter explicitly draws the type-A transverse-neutrality conclusion after its interacting-index formula.
* The supplied 2210.07910v1 and 2601.17114v1 sources remain the version-locked inputs specified by the unit's input authority file.
