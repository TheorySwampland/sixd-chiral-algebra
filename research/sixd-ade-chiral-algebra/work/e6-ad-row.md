# The E6 weight five and weight nine OPE

The complete singular \(AD\) OPE is determined by the fixed seed data, the [AC row](e6-ac-row.md), two rational correlators, and the primitive coefficient of the [BC row](e6-bc-row.md). Here \(A,B,C,D\) are unit-normalized real primary fields of weights \(5,6,8,9\), and \(E\) is the unit primary of weight twelve orthogonal to the two composite directions described below. The derivation retains the physical PBW and leading-bracket inputs of the exploration. It supplies actual coefficients rather than only a comparison criterion; new deductions dated 2026-11-15 await independent review.

## Basis and known data

Use the notation of [the seed calculation](e6-quantum.md):

\[
g=C_{AAB}>0,\quad j=C_{AAC}>0,\quad e=C_{ABD}>0,\quad
s=C_{AAS}>0,
\]

where \(S\) is the unit weight-ten primary projection of \(:AA:\). Also set \(q=C_{ACD}>0\), fixed in the AC calculation. Cyclic symmetry identifies the weight-six and weight-eight primary coefficients of \(AD\) as \(e\) and \(q\), respectively.

The full even primary-channel list in the singular \(AD\) OPE is

\[
B_6,\quad C_8,\quad S_{10},\quad
P_{AA,12},\ P_{BB,12},\ E_{12}.
\]

The last three span the entire even weight-twelve primary space. The first two are the primary projections of the weight-twelve \(AA\) and \(BB\) OPE coefficients. Their nondegenerate Gram matrix \(G\) was computed in the seed note. The PBW spectrum and R parity give no other singular primary channel; in particular there is no even weight-thirteen primary. Descendant coefficients are fixed by Virasoro Ward identities once these primary coefficients are specified.

## The first correlator

Consider

\[
F(z)=\langle D(\infty)A(1)A(z)A(0)\rangle.
\]

The only singular channels at zero and one are \(B,C\), with products \(ge,jq\). The rational principal-part construction has no polynomial ambiguity because \(F(z)=O(z^{-2})\) at infinity. The normalized function \(F/(ge)\) satisfies \(F(z)=z^{-6}F(1/z)\) for every value of \(r=jq/(ge)\); it does not fix \(q\) independently. The AC result fixes

\[
r=\frac{15376}{24633}.
\]

Subtracting all lower Virasoro families from its regular terms gives

\[
\frac{s C_{ADS}}{ge}
=\frac{913621655232}{288016555855},
\qquad
\frac{\langle P_{AA},AD\rangle}{ge}
=\frac{129368091017741335881}{52935200939984018725}.
\]

Here \(\langle P_{AA},AD\rangle\) denotes the weight-twelve primary pairing of the \(AD\) OPE coefficient with \(P_{AA}\), not a separate three-point normalization of the nonunit composite.

## The second correlator

Next use

\[
H(z)=\langle D(\infty)A(1)B(z)B(0)\rangle.
\]

Its origin channels are \(B,C,S\), with products \(ae,bq,vC_{ADS}\), where \(a=C_{BBB}\), \(b=C_{BBC}\), and \(v=C_{BBS}\) were fixed previously. Its channels at one are \(A,D\), with products \(ge,eC_{BDD}\). The allowed decay \(O(z^{-2})\) determines the sole new product. The resulting full rational function also satisfies the exchange identity

\[
H(z)=(1-z)^{-8}H\!\left(\frac z{z-1}\right).
\]

The result and its regular weight-twelve projection are

\[
\frac{C_{BDD}}g
=\frac{1865890223338449947}{6114408774202696500},
\qquad
\frac{\langle P_{BB},AD\rangle}{ge}
=\frac{18338478054666166235128504805269217}{3307516622707113905719271589000000}.
\]

In particular,

\[
C_{ADS}^2=\frac{31958312333572399104}{95286882216314900549375},
\qquad
C_{BDD}^2=\frac{6963092651100021246557769457248605618}{10178719217475381285462121528984367109375}.
\]

Their signs are fixed by the displayed positive products in the chosen basis.

## The full weight twelve coefficient

The composite part of the primary coefficient in \(AD\) is

\[
ge\left(\gamma_1P_{AA}+\gamma_2P_{BB}\right),
\]

where inversion of the known Gram matrix gives

\[
\gamma_1=\frac{1579055823049242467434361490991435}{17462278138638096495187785064636416},
\qquad
\gamma_2=\frac{91171886999051462009083813823886748875}{35485059969546058419377149554339409024}.
\]

The remaining direction is \(E\), chosen orthogonal to these composites with \(C_{BCE}>0\). Its coefficient is fixed by the primitive projection of the \(AAB\) Jacobi identity. The known \(D\)-family in \([A_\lambda B]\) is

\[
e\left(\lambda D+\frac49\partial D\right),
\]

and the \(C\)-family in \([A_\lambda A]\) is \(j(\lambda C+\tfrac12\partial C)\). Project Jacobi onto the weight-twelve primary \(E\) and take the coefficient of \(\lambda^2-\mu^2\). All lower composite terms have zero projection onto \(E\), leaving

\[
\frac49 e C_{ADE}=\frac12 j C_{BCE},
\qquad
C_{ADE}=\frac{9j}{8e}C_{BCE}.
\]

Thus the independently determined positive BC norm gives

\[
C_{ADE}^2=\frac{24532343852829541056994743}{2471298857699459979229941250}.
\]

The coefficient is positive in the selected sign convention. Together with \(e,q,C_{ADS}\) and the two composite coefficients, this exhausts the AD singular primary data. Its full descendant OPE follows without additional parameters.

## Reproduction and next row

Run `uv run research/sixd-ade-chiral-algebra/work/e6-ad-row.py`. The [script](e6-ad-row.py) constructs both rational functions using exact Virasoro blocks, checks the appropriate permutation identities, extracts the regular projections, inverts the weight-twelve Gram matrix, and computes the primitive norm from the exact Jacobi ratio. It was executed successfully. The BC primitive norm and AC coupling are explicit dependencies, not independently recomputed here.

The additional \(C_{BDD}\) result supplies a primitive coefficient for the BD row. The next independent task is the AE row; completing it and the other base rows is still required for the full E6 identification.
