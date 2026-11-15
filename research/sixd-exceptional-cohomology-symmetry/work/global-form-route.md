# Global form route

Status: exploratory, 2026-11-15. There is strong structural evidence for the expected spin–R-symmetry relation. The elementary implication of that relation is proved below. An independent proof that it controls every exact ADE local operator has not been completed here. Even that relation would not establish the stronger transverse Schur-neutrality condition now required by the algebraic route.

## Target

Write \(z_L=-1\in\operatorname{Spin}(6)\) for the element covering a full spatial rotation, and \(z_R=-1\in\operatorname{Spin}(5)_R\) for the nontrivial center. The proposed global relation is

\[
z_Lz_R=1
\quad\text{on genuine local operators},
\tag{1}
\]

equivalently \(z_R=(-1)^F\) by spin-statistics. It would make the physical local-operator symmetry factor through

\[
G_{\mathrm{spin},R}
=\bigl(\operatorname{Spin}(6)\times\operatorname{Spin}(5)_R\bigr)
/\langle(-1,-1)\rangle.
\tag{2}
\]

The supercharges transform in the tensor product of a Lorentz spinor and an R-symmetry spinor. Thus their diagonal central character is positive. This shows that (1) is compatible with supersymmetry and that its character is constant throughout a supermultiplet. It does **not** force that character to be positive on every possible supermultiplet: the superalgebra alone does not fix its global form.

## Exact conditional exclusion

Assume (1). In the \(B_2\) convention with the vector fundamental labeled \([1,0]\) and spinor fundamental labeled \([0,1]\), an R-symmetry irrep \([d_1,d_2]\) has central character

\[
z_R=(-1)^{d_2}.
\]

Indeed, its highest orthogonal weights are

\[
(R_1,R_2)=\left(d_1+\frac{d_2}{2},\frac{d_2}{2}\right),
\]

and tensor versus spinorial representations are distinguished by integral versus half-integral orthogonal weights. A Lorentz scalar has \(z_L=+1\). Therefore a scalar superconformal primary must have \(d_2\) even. In particular, scalar \(D[d_1,1]\) primaries cannot occur if (1) holds. This conclusion follows from the global relation; no index or assumption about OPE generation is needed.

## Background evidence

[Monnier, *The anomaly field theories of six-dimensional (2,0) superconformal theories*, arXiv:1706.01903v2](https://arxiv.org/pdf/1706.01903v2), §2.1, pp. 9–10, specifies a rank-five R-symmetry bundle \(N\) and a spin structure on \(TM\oplus N\), with \(w_2(TM)+w_2(N)=0\). The list starts with an ADE choice. Separate spin structures on the two summands are unnecessary. This is precisely the background structure associated with (2). The paper motivates the spin structure through tensor-branch fermions. Its full D/E anomaly-theory formulas in §6.2 are conjectural, so they should not be advertised as an independent exact D/E construction.

Here is the geometric implication of that background datum. The inverse image of \(SO(6)\times SO(5)\subset SO(11)\) in \(\operatorname{Spin}(11)\) is (2): in the Clifford embedding, the two central minus signs multiply to the identity. A genuine local operator defined covariantly from this background must be a representation of that inverse-image group. A Lorentz scalar transforming as an R-spinor cannot be associated to the given bundle without an extra lift. Hence background covariance on precisely these structures would prove (1). The remaining physical premise is that this background prescription applies to the full exact local-operator theory at the conformal origin, not only its tensor-branch effective fields or its proposed anomaly theory.

[Gukov–Hsin–Pei, *Generalized Global Symmetries of T[M] Theories: Part II*, arXiv:2511.13696v2](https://arxiv.org/pdf/2511.13696v2), §4.2.8, p. 76, footnote 38, explicitly identifies the expected \(\operatorname{Spin}(5)_R\) center with fermion parity, using the qualification “appears to be exactly.” The surrounding discussion uses the corresponding quotient of the two \(SU(2)\) factors and fermion parity. This is direct contemporary support for the relation, but its qualification should be retained rather than promoted to a proved spectrum theorem.

## M-theory route

For the A-series M5-brane construction, the ambient spin group supplies the quotient (2) directly: tangent and normal rotations share their central minus sign. The normal rotation group is the R-symmetry. Passing to genuine local worldvolume observables preserves this identity, as does removing a free center-of-mass tensor factor on which it already holds. This is a physical derivation using the M5 realization, not a derivation from the abstract superconformal algebra. It does not directly treat the exceptional series.

## IIB route for D and E

The following is a conditional geometric derivation that could strengthen the D/E argument. It has not been promoted to a proof of the complete exact spectrum.

Use the type-IIB ADE realization on \(\mathbb R^6\times\mathbb C^2/\Gamma\), with

\[
\Gamma\subset SU(2)_A\subset\operatorname{Spin}(4)
=SU(2)_A\times SU(2)_B.
\]

The D/E groups are binary dihedral, tetrahedral, octahedral, and icosahedral, and contain \(-1_A\). The relevant subgroup of the ambient spin group is

\[
\frac{\operatorname{Spin}(6)\times SU(2)_A\times SU(2)_B}
{\langle(-1_L,-1_A,-1_B)\rangle}.
\tag{3}
\]

Within (3), the element \((-1_L,1,-1_B)\) equals \((1,-1_A,1)\). Consequently, if the orbifold projects the gauged \(\Gamma\) to the identity on all genuine physical local operators, it makes \(-1_L\) and \(-1_B\) equal there.

The geometric \(SU(2)_B\) rotates the three metric-resolution scalars and fixes the two two-form periods. Thus its embedding in \(\operatorname{Spin}(5)_R\) is the \(\operatorname{Spin}(3)\) embedding for which

\[
\mathbf5\downarrow SU(2)_B=\mathbf3\oplus\mathbf1\oplus\mathbf1,
\qquad
\mathbf4\downarrow SU(2)_B=\mathbf2\oplus\mathbf2.
\]

In particular, \(-1_B\) maps to \(-1_R\), giving (1) under the stated orbifold hypothesis. The calculation is a group-theoretic deduction, not a claim quoted from a source.

For the primary geometric construction and twisted-sector discussion, see [Johnson–Myers, *Aspects of Type IIB Theory on ALE Spaces*, hep-th/9610140v2](https://arxiv.org/pdf/hep-th/9610140v2), §2.1 and §3.1. These sections give the orbifold embedding, surviving geometric \(SU(2)\), binary-group centers, and twisted tensor multiplets. [Feng–Hanany–He–Prezas, *Discrete Torsion, Non-Abelian Orbifolds and the Schur Multiplier*, hep-th/0010023v3](https://arxiv.org/pdf/hep-th/0010023v3), Corollary 3.1, proves that finite subgroups of \(SU(2)\) have trivial \(H^2(\Gamma,\mathbb C^\times)\). This removes ordinary discrete torsion as an ambiguity, but does not itself establish the desired action on the exact conformal theory.

The key qualifications for the proposed deduction are:

* The orbifold's geometric group quotient must lift to its full physical symmetry, including the action on twisted sectors. A quantum symmetry of an orbifold is not automatically the same as the gauged geometric element.
* The perturbative orbifold spectrum consists of the familiar tensor multiplets at a particular background point. The interacting conformal limit includes additional tensionless-string physics. Counting the perturbative tensor fields alone cannot prove a selection rule for all exact operators.
* A complete argument should transport the **group identity**, rather than a list of perturbative states, through that singular decoupling limit and establish that no extra lift changes its action on genuine local operators.

For an explicit primary account of the second qualification, [Aharony–Berkooz–Rey, *Rigid Holography and Six-Dimensional N=(2,0) Theories on AdS5 × S1*, arXiv:1501.02904v2](https://arxiv.org/pdf/1501.02904v2), §§2.2–2.3, equations (11)–(12), distinguishes the perturbative A-type orbifold point with nonzero B-field periods from the interacting limit with tensionless wrapped D3 strings. This A-type example establishes the reason perturbative mode counting is inadequate; it is not a D/E spectrum theorem.

The quotient calculation applies directly to the binary D/E groups and also to cyclic A-type orbifolds whose order is even. For an odd-order cyclic group, \(-1_A\notin\Gamma\), so this particular argument does not apply. The separate M5 route covers the A-series.

## Failed shortcut

The stress-tensor multiplet and its superdescendants have positive diagonal central character. Products and OPE coefficients built only from these preserve that character. This proves the selection rule on the sector generated by those operators, but it does not prove that this sector exhausts the local operator algebra. A hypothetical negative-character multiplet could belong to a different sector of a discrete symmetry commuting with supersymmetry. Excluding continuous flavor symmetries does not, by itself, exclude such a discrete symmetry.

Similarly, the tensor-branch scalar moduli are center-even, but a symmetry that is trivial on the moduli need not be trivial on all local operators at a singular conformal point. Replacing the exact operator algebra by the free tensor-branch field algebra would discard the key issue.

## Limit for the main task

Even a completed proof of (1) excludes only the scalar spinorial-R candidate and related parity mismatches. It does not force every Schur operator to be neutral under the transverse \(SU(2)\): higher-spin representations can satisfy the center relation while having nonzero transverse weight. Thus this route cannot replace the fully refined Schur-neutrality condition identified by the main research route.

A targeted search on 2026-11-15 did not locate an all-ADE theorem establishing that stronger condition, especially for E-types. Results for four-dimensional exceptional SCFT Schur indices are not results about the six-dimensional exceptional ADE theories. This is a remaining gap, not an assertion that no such theorem exists.
