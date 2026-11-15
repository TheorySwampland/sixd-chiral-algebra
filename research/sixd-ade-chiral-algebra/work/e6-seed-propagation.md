# E6 propagation from two OPE rows

The direct E6 calculation in [e6-quantum.md](e6-quantum.md) fixes the three singular OPEs among the primary fields \(A=w_5\) and \(B=w_6\). Those three OPEs alone have not been shown to determine the algebra. A sufficient remaining comparison is smaller than the full strong-generator table: match the six additional pairs \(AC,AD,BC,BD,AE,BE\), in the recursive basis below. Every other singular pair then follows from the iterate identity and the grading.

This gives a concrete finite criterion for the exceptional identification. Equivalently, matching all vacuum correlators of the weight-five seed with at most ten insertions is sufficient, with arbitrary insertion points and all necessary Laurent coefficients. Neither the six additional pairs nor those correlators have been evaluated in this note. The propagation argument is a new deduction dated 2026-11-15 and awaits independent review.

## Recursive basis

Retain the physical PBW spectrum \(2,5,6,8,9,12\), charge \(3750\), and the nonzero couplings established in [the direct calculation](e6-quantum.md) and [the gradient calculation](exceptional-seed.md). The actual primary fields \(A,B\) have weights five and six. Choose raw higher generators

\[
C=A_{(1)}A,\qquad D=A_{(1)}B,\qquad E=B_{(1)}C.
\tag{1}
\]

Their weights are eight, nine, and twelve. Each has nonzero coefficient on the corresponding primitive generator. Lower-weight composites and descendants in these raw fields do not matter: (1) is a triangular change of strong generators. Thus

\[
T,A,B,C,D,E
\]

are freely strong generators. In particular, a fixed ordered, bracketed PBW basis in their derivatives can be used to compare all OPE coefficients. The raw fields need not be Virasoro primary.

There is an internal involution

\[
\sigma(T,A,B,C,D,E)=(T,-A,B,C,-D,E).
\tag{2}
\]

For the physical algebra this follows from R parity. The corresponding principal E6 algebra has the same diagram involution, and the recursive choices respect it. Translation commutes with \(\sigma\).

For strong generators \(u,v\) of weights \(a,b\), the zero product has weight \(a+b-1\) and involution eigenvalue \((-1)^{a+b}\). An undifferentiated strong generator at that weight would have the opposite eigenvalue. Therefore

\[
u_{(0)}v\in C_1,
\qquad
C_1=\partial V+\operatorname{span}\{:fg:\mid f,g\in V_{>0}\}.
\tag{3}
\]

This is a structural input used in the simple-pole step below; omitting it would leave a boundary term in the weight induction.

## Triangular calculation with normal products

The following two elementary observations use the noncommutative Wick identity, sesquilinearity, and quasi-associativity. Fix a total weight bound \(s\), and suppose all singular products of pairs of strong generators of total weight less than \(s\) are known.

First, a singular product of states of total weight at most \(s\), one of which is a derivative or a normal product, reduces to elementary generator pairs of total weight less than \(s\). The only exception is an explicitly exposed pair of undifferentiated strong generators of total weight \(s\). Derivatives lower the elementary input weight when removed by sesquilinearity. In a normal product, an ordinary contraction omits another positive-weight factor. A nested Wick contraction has intermediate input weight at least one lower than the original total. Reordering the final normal products only requires brackets at smaller total weight, since the singular output has weight at most \(s-1\).

Second, suppose \(u\) is a strong generator, \(f\in C_1\), and

\[
\operatorname{wt}(u)+\operatorname{wt}(f)=s+1.
\]

For \(m\geq1\), the product \(u_{(m)}f\) is determined by the row of \(u\) through total weight \(s\), together with elementary pairs of total weight less than \(s\). To see the only delicate term, write a normal-product summand as \(:ab:\). The integral part of the Wick identity contains iterated terms

\[
(u_{(j)}a)_{(k)}b,\qquad j+k=m-1.
\]

Their intermediate total weight is \(s-j\). Terms with \(j>0\) are strictly below the bound. For \(j=0\), (3) says that \(u_{(0)}a\) is itself a derivative or composite, so the first observation reduces this remaining term below \(s\). If a factor is differentiated, commute its derivative through the zero mode first. Derivative summands \(f=\partial^r a\), \(r>0\), use only the elementary pair \(u,a\), of total weight at most \(s\). Iteration treats longer normal products.

These observations are statements about exact vertex-algebra identities. No commutative replacement of normal ordering or omission of the Wick integral is made.

## Propagation lemma

Suppose two vertex algebras have the same freely generated PBW basis, involution (2), and recursive definitions (1). Assume every singular product involving \(T,A\), or \(B\) and any strong generator agrees in that basis. Then every singular product of every strong-generator pair agrees.

Proceed in increasing total input weight \(s\). At a fixed \(s\), determine the rows of \(C,D\) first and the row of \(E\) afterwards. The exact iterate identity is

\[
\begin{aligned}
(u_{(1)}v)_{(n)}z={}&
u_{(1)}(v_{(n)}z)-u_{(0)}(v_{(n+1)}z)\\
&+v_{(n+1)}(u_{(0)}z)-v_{(n)}(u_{(1)}z),
\qquad n\geq0.
\end{aligned}
\tag{4}
\]

Here \(u,v,z\) are even vertex-algebra states; the signs in (2) are internal symmetry signs and do not change the Borcherds formula. More generally, the proof applies whenever both \(u,v\) have weight greater than two and their rows have already been treated at the current total input weight.

Set \(x=u_{(1)}v\) and \(s=\operatorname{wt}(x)+\operatorname{wt}(z)\). In each application in (1), \(u\) is a base field \(A\) or \(B\), and \(v\) is either a base field or the already treated field \(C\). The inner products \(v_{(n)}z\) and \(u_{(n)}z\) have smaller elementary input sums than \(s\), because every base weight is greater than two. Thus their PBW expansions are already known.

The first outer product on the right of (4) has total weight \(s+1-n\). For \(n\geq1\), the first observation applies, and its only elementary products at total weight \(s\) belong to the known row of \(u\). For \(n=0\), its inner argument is \(v_{(0)}z\in C_1\), so the second observation applies.

The second outer product has total weight \(s-n\) and uses the known row of \(u\). The third has total weight \(s+1\), but its inner argument is \(u_{(0)}z\in C_1\), and its mode number is \(n+1\geq1\); the second observation reduces it to the already known row of \(v\) through weight \(s\). The fourth has total weight \(s\) and again only requires that row of \(v\), plus smaller input pairs.

For \(x=C\) or \(D\), both \(u,v\) are base fields. For \(x=E\), \(v=C\), whose row at this total weight has just been determined. Therefore the induction closes. Skew symmetry supplies the reversed orientations. If primary rather than raw generators are used, their known triangular corrections are derivatives or composites and are covered by the first observation.

Once all strong-generator brackets agree, the freely generated vertex algebras agree. This final step is the nonlinear Lie-conformal reconstruction of [De Sole–Kac, arXiv:math-ph/0312042v3, Theorem 3.9 and §6](https://arxiv.org/html/math-ph/0312042v3). Their theorem is used after propagation has supplied all generating brackets; it does not assert that the original three seed pairs suffice.

## Finite remaining table

The stress-tensor row is determined by Ward identities and the recursive definitions. Among the non-Virasoro generators there are fifteen unordered pairs. The nine pairs in the two base rows are

\[
AA,\ AB,\ BB,\ AC,\ AD,\ BC,\ BD,\ AE,\ BE.
\]

The first three are fixed in the direct calculation. The six remaining comparisons have the following maximal singular-output weights.

| Pair | Total input weight | Maximal output weight |
| --- | --- | --- |
| AC | 13 | 12 |
| AD | 14 | 13 |
| BC | 14 | 13 |
| BD | 15 | 14 |
| AE | 17 | 16 |
| BE | 18 | 17 |

The propagated pairs are \(CC,CD,DD,CE,DE,EE\), with total input weights \(16,17,18,20,21,24\). In particular, the unknown weight-twelve primitive first enters the base-row comparison \(BC\). The nonzero gradient supplies its existence and the raw definition of \(E\); it does not determine every coefficient of that row.

An explicit principal E6 comparison object can be obtained from [Keller–Mekareeya–Song–Tachikawa, arXiv:1111.5624v4, Appendix D.1](https://arxiv.org/html/1111.5624v4#A4.SS1). Their recursive generator construction follows these same pole orders, with normalization changes. That construction supplies a candidate and independent generators, not the physical equality of the six remaining rows.

## Ten seed insertions suffice

The nonzero \(AA\to B\) coupling expresses \(B\) using two \(A\) insertions and stress descendants. Definitions (1) then give maximal \(A\)-occurrence lengths

\[
\ell(T,A,B,C,D,E)=(0,1,2,2,3,4).
\]

Every nonzero length obeys \(\ell(w_d)\leq d/3\). Derivatives do not increase it, and normal products add it. A PBW state of weight \(h\) can therefore be represented using at most \(\lfloor h/3\rfloor\) seed occurrences. By (2), that occurrence number can be chosen even for even states and odd for odd states.

To determine a singular OPE coefficient, pair its output with a PBW basis of the same weight and involution. The input pair contributes the sum of its generator lengths. The maximal counts for the six new rows are

| Pair | Input seed count | Maximal output seed count of the required parity | Total |
| --- | --- | --- | --- |
| AC | 3 | 3 | 6 |
| AD | 4 | 4 | 8 |
| BC | 4 | 4 | 8 |
| BD | 5 | 3 | 8 |
| AE | 5 | 5 | 10 |
| BE | 6 | 4 | 10 |

Their Gram matrices need at most ten seed insertions as well. Inserting \(T\) adds no independent data, because \(A\) is primary and the stress Ward identities apply. Thus exact agreement of the vacuum \(A\) correlation functions through ten insertions determines all nine base-row brackets, including their composite channels. The propagation lemma then determines the full singular strong-generator table.

With the established physical PBW spectrum, this produces the conformal comparison with the universal principal algebra; equal all-weight characters make the map an isomorphism, and physical simplicity identifies the specified simple quotient. The sufficient criterion concerns complete meromorphic functions and all required Laurent coefficients. A selected set of low-point correlators or finitely sampled insertion configurations does not satisfy it.

The direct seed calculation currently fixes fewer functions than this exhaustive criterion requests. The remaining task is therefore concrete: compute the six specified rows, or provide the corresponding complete seed-correlator data through ten insertions.

## Other exceptional application

The same argument applies to the established exceptional gradient graphs. In general, take a base set and obtain every other strong generator by a pole-two product of previously constructed generators, up to triangular lower composites. Treat the rows in that construction order at each total input weight. The proof only needs both input rows in (4) to be already known, not that the first input belong to the original base. All inputs in the following graphs have weight greater than two. In E7 and E8 every strong-generator weight is even, so every zero product has odd weight and automatically lies in \(C_1\).

For E7, use base fields \(A_6,B_8\) and raw generators

\[
C_{10}=A_{(1)}A,\quad D_{12}=A_{(1)}B,\quad
E_{14}=A_{(1)}C,\quad F_{18}=A_{(1)}E.
\]

Their total base-occurrence lengths are \(1,1,2,2,3,4\). Each obeys \(\ell_d\leq2d/9\). All two-base-row pairs have total input weight at most \(8+18=26\), so their singular outputs have weight at most twenty-five and base-occurrence count at most five. The input pair has at most five occurrences too. Thus complete mixed vacuum correlators of \(A_6,B_8\) with at most ten total insertions suffice for this row comparison and hence the full algebra. No new E7 coefficient or single-seed claim is made here.

For E8, retain base fields \(A_8,B_{12}\) and define

\[
\begin{aligned}
C_{14}&=A_{(1)}A,&D_{18}&=A_{(1)}B,&E_{20}&=A_{(1)}C,\\
F_{24}&=B_{(1)}C,&G_{30}&=C_{(1)}D.
\end{aligned}
\]

Assuming the [single-seed input](exceptional-single-seed.md), these have \(A_8\)-occurrence lengths \(1,2,2,3,3,4,5\). Each is bounded by \(d/6\). The two-base-row comparison has total input weight at most \(12+30=42\), output weight at most forty-one, and thus output length at most six. The maximal input length is seven. It follows that complete \(A_8\) vacuum correlators through thirteen insertions suffice; their output Gram matrices require at most twelve. This improves the earlier nineteen-insertion sufficient bound by propagating the remaining strong-generator pairs instead of evaluating their matrix elements separately.

These are comparison criteria, not evaluations of the required correlators. Their physical premises are precisely the previously recorded strong-generation, nonzero-gradient, and any separately used single-seed premises. The candidate's recursive fields must also be genuine strong generators at the comparison point, as can be established by its explicit realization or by the matched finite Gram matrices.
