# D4 identification from triality and finite correlators

For D4, physical triality and the free PBW spectrum reduce every generating singular OPE to a finite set of scalar correlators. Their rational reconstruction fixes the couplings uniquely at charge 676, without importing a principal W-algebra OPE or an abstract generator-degree uniqueness theorem. Comparison with the principal DS candidate then identifies the complete algebra. This is a conditional physical derivation using the strong-generation/PBW input and triality action specified below; independent review is pending.

## Input and triality

Assume the physical PBW result of [the main exploration](physical-pbw-theorem.md), together with the exact D4 index upper bound, so that the actual fields of weights \(2,4,4,6\) freely strongly generate. The charge is

\[
c=4+4\cdot6\cdot28=676.
\]

Retain the standard physical action of the D4 outer automorphism group \(S_3\), commuting with the superconformal algebra and the chosen cohomology. The two primitive quartics transform in its standard two-dimensional representation; the primitive sextic can be chosen invariant. This is an additional symmetry input, not a consequence of degrees alone. The physical outer-automorphism symmetry is used in [Wang–Xie, arXiv:1805.08839](https://arxiv.org/abs/1805.08839), introduction, and nonabelian D4 twists are studied in [Distler–Ergun–Shehper, arXiv:2112.10227](https://arxiv.org/abs/2112.10227). Those constructions support the symmetry input; no twisted sector is added to the present vacuum algebra.

Choose unit-normalized real quartic primary fields \(A,B\), and a unit-normalized sextic singlet primary \(U\). At \(c>25\), the relevant positive-weight Virasoro modules have no singular vectors. The low physical character and primitivity make the required primary complements nondegenerate. The invariant cubic tensor of the standard \(S_3\) representation is unique, so an orthonormal quartic basis can be chosen with

\[
C_{AAA}=t,\qquad C_{ABB}=-t,\qquad C_{AAB}=C_{BBB}=0,
\qquad C_{AAU}=C_{BBU}=g.
\]

The signs of \(t\) and \(g\) can be chosen by field conventions. Triality also gives \(C_{ABU}=C_{AUU}=C_{BUU}=0\). Write \(q=C_{UUU}\).

## Primary channel count

The PBW character can be refined by \(S_3\). For the quartic doublet, the identity, transposition, and three-cycle factors at each derivative weight \(w\geq4\) are respectively

\[
\frac1{(1-q^w)^2},\qquad
\frac1{1-q^{2w}},\qquad
\frac{1-q^w}{1-q^{3w}}.
\]

The stress and sextic factors are invariant. Projecting these three characters to irreducible representations and removing Virasoro descendants gives the following nonvacuum primary multiplicities through weight eleven. The entries count copies of the singlet, sign representation, and doublet.

| Weight | Singlet | Sign | Doublet |
| --- | --- | --- | --- |
| 4 | 0 | 0 | 1 |
| 6 | 1 | 0 | 0 |
| 8 | 1 | 0 | 1 |
| 9 | 0 | 1 | 0 |
| 10 | 1 | 0 | 2 |
| 11 | 0 | 1 | 1 |

There are no other primary spaces below eleven. Denote the weight-eight singlet and doublet by \(S_8,D_8\), and the weight-ten singlet by \(Z_{10}\). They can be defined as primary projections of quartic bilinears and their derivatives. Their definitions involve only lower Virasoro families, hence are fixed once those lower OPEs are fixed.

Consequently the singular quartic–quartic OPEs have only vacuum, quartic, and sextic primary channels. The quartic–sextic OPE has only the quartic doublet and \(D_8\). The sextic self-OPE has only the vacuum, \(U,S_8,Z_{10}\). The sign representations and the additional weight-ten doublets cannot enter those generating singular OPEs. This exhaustiveness is the point where physical PBW strong generation is used.

## Quartic reconstruction

Consider

\[
H(z)=\langle A(\infty)B(1)B(z)A(0)\rangle.
\]

At zero its only singular primary channel is \(B\), with coefficient \(t^2\). At one the crossed channels have coefficients \(1,-t^2,g^2\) for the vacuum, \(A\), and \(U\) families. Virasoro Ward identities fix the descendants. The rational function is the sum of these principal parts and decays as \(z^{-4}\) at infinity. Cancellation of the three slower inverse powers gives uniquely

\[
t^2=\frac{100}{4563},\qquad g^2=\frac{2601}{65234}.
\]

The resulting function satisfies \(H(z)=z^{-8}H(1/z)\) identically. These values were obtained from the physical channel list, not by inserting the candidate D4 constants. The first agrees with the independently known principal D4 expression in the supplied [Woolley source](../input/arxiv-2506.08094v2/source/6dWalgebra.tex), equation labelled `eq:C444D`, specialized to \(N=4\).

The same quartic correlators determine the norms of their regular primary projections. With normalized \(S_8,D_8,Z_{10}\), choose signs so that the following displayed coupling squares have positive square roots:

\[
s^2:=(C_{AA S_8})^2=\frac{792548064000}{689520485537},
\]

\[
d^2:=(C_{AA D_{8,A}})^2=(C_{AB D_{8,B}})^2=\frac{354061125}{317261503},
\qquad
z_{10}^2:=(C_{AA Z_{10}})^2=\frac{8692812226560}{1015924096603}.
\]

All three are nonzero. Choose \(d=C_{AA D_{8,A}}\), with \(C_{AB D_{8,B}}=-d\) in the aligned doublet convention. To isolate the singlets, use one half of the sum of the \(AAAA\) and \(AABB\) channel coefficients; the quartic doublet contribution cancels. The mixed \(AB\) channel isolates the weight-eight doublet. Full lower Virasoro blocks are subtracted before identifying each primary coefficient.

## Quartic and sextic reconstruction

Next use

\[
K(z)=\langle A(\infty)U(1)U(z)A(0)\rangle.
\]

Its mixed singular channels are \(A,D_8\), with coefficients \(g^2,\eta^2\), where \(\eta=C_{AU D_8}\). Its crossed channels are the vacuum, \(U,S_8,Z_{10}\), with coefficients

\[
1,\qquad gq,\qquad sC_{UU S_8},\qquad z_{10}C_{UU Z_{10}}.
\]

The rational principal-part reconstruction and decay \(O(z^{-6})\) determine all four unknown quantities:

\[
\eta^2=\frac{59783680}{8566060581},\qquad
gq=-\frac{203813}{18493839},
\]

\[
sC_{UU S_8}=\frac{2417173749760}{18617053109499},\qquad
z_{10}C_{UU Z_{10}}=\frac{6192250093568}{27429950608281}.
\]

Inversion crossing \(K(z)=z^{-12}K(1/z)\) holds exactly. Since \(g,s,z_{10}\ne0\), these quantities fix all sextic self-OPE primary coefficients, including

\[
q^2=\frac{287472242}{94374060417}.
\]

The remaining relative sign of \(\eta\) is fixed by \(\langle U(\infty)A(1)A(z)A(0)\rangle\). Its only singular intermediate primary is the quartic, with coefficient \(tg\); its principal parts and \(O(z^{-2})\) decay determine it. The regular weight-eight projection gives

\[
\frac{\eta d}{tg}=\frac{5604720}{1877287}
\]

in the consistent doublet-component convention. Squaring this identity reproduces the \(\eta^2\) value above. Thus no independent OPE sign is left after choices of generator and composite signs. Triality supplies the corresponding \(BU\) coefficients.

Every generating singular primary channel has now been fixed, and every descendant coefficient follows from Ward identities. This determines the complete generating OPE, rather than only a bounded subset that leaves other singular channels unexamined.

## Identification

The principal DS algebra \(\mathcal W^{-7}(\mathfrak{so}_8,f_{\mathrm{prin}})\) has the same central charge, PBW generator weights, and triality action. The action is induced functorially by diagram automorphisms on the principal BRST complex. Its usual regular normalized fields at this parameter provide a candidate satisfying the same finite reconstruction. The standard D-series normalized OPE formulas in the supplied source are regular here. No uniqueness theorem inferred merely from generator degrees is used.

The preceding reconstruction forces its generator OPEs to agree with the physical ones, up to the permitted basis and normalization changes. It therefore gives a conformal homomorphism from the universal principal DS algebra onto the physical algebra. The principal PBW theorem and the physical free-PBW result give equal characters, so this map has zero kernel.

The physical invariant pairing is nondegenerate after null removal. In CFT type with a one-dimensional vacuum, a proper graded ideal is orthogonal to the whole algebra: a nonzero invariant pairing would give a mode product proportional to the vacuum inside the ideal. Thus nondegeneracy makes the physical algebra simple. The isomorphism identifies the universal principal algebra with its simple quotient at this parameter, giving the specified simple-algebra target. The actual Casimir images strongly generate by the original PBW input and the invertible triangular primary changes.

This establishes both D4 clauses under the stated physical PBW/index and triality inputs, with the standard mathematical principal-DS realization as comparison object. The result does not extend automatically to arbitrary D or E.

## Source boundary for exceptional type

The source search did not locate an applicable general theorem saying that the E6, E7, or E8 generator degrees and central charge determine all OPEs. That is a bounded search conclusion, not a theorem of nonuniqueness. The supplied 2025 source explicitly leaves the exceptional low-coupling determination open after obtaining partial Jacobi constraints.

The newer primary paper [arXiv:2609.14345v1](https://arxiv.org/html/2609.14345v1), Section 9, constructs explicit free-field generators for E6 and E7 by recursive embeddings and low generators for E8. It supplies concrete candidate data, but not uniqueness of an arbitrary physical algebra with the same degree list; complete explicit E8 generator construction is still listed as a future task there. These formulas can support a future physical Miura comparison, but cannot replace that map.

For D4, [Honecker, hep-th/9211130](https://arxiv.org/html/hep-th/9211130v1), Section 4, discusses the generic S3 action on \(W(2,4,4,6)\); its detailed generic-D4 claim refers to a private communication. It is therefore not used as a published abstract classification theorem in the argument above.

## Reproduction

Run `uv run research/sixd-ade-chiral-algebra/work/d4-triality.py`. The [script](d4-triality.py) computes the refined primary multiplicities, solves both rational reconstructions from Ward/Shapovalov data, verifies inversion identities, and checks the signed-coupling compatibility. It reuses the previously defined Virasoro block routine and supplies no principal W OPE coefficients as inputs. It was executed successfully.
