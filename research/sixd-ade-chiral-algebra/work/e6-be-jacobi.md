# The last E6 row from the BBC Jacobi identity

Once the previously computed E6 rows \(AA,AB,BB,AC,AD,BC,BD\) and the propagated row \(CC\) agree with the principal candidate, the full \(BE\) singular OPE is forced by a single Jacobi identity. This comparison argument determines uniqueness of the row, including every composite channel, without requiring a separate high-point correlator calculation. It does not assert that the row or its forcing terms vanish. The deduction is dated 2026-11-15 and awaits independent review.

## Primary choice

Use unit primary fields \(A,B,C,D,E\) of weights \(5,6,8,9,12\). Choose \(E\) orthogonal to the weight-twelve composite primaries \(P_{AA},P_{BB}\), and choose the positive nonzero coefficient \(v=C_{BCE}\) computed in [the BC row](e6-bc-row.md). The entire \(E\) family in the singular BC bracket is

\[
[B_\lambda C]
=v\left(\lambda E+\beta\partial E\right)+R(\lambda),
\qquad
\beta=\frac{12+6-8}{2\cdot12}=\frac5{12}.
\]

The derivative coefficient is the Virasoro Ward value. The known remainder \(R\) contains only the vacuum-independent families of \(B,C,S_{10},P_{AA},P_{BB}\) and their descendants. In particular it contains no other \(E\) component. The polynomial expressions for the two weight-twelve composites use \(A,B\) and lower Virasoro families, so they require no unknown E row.

## Isolation of the unknown row

Apply the exact Jacobi identity

\[
[B_\lambda[B_\mu C]]-[B_\mu[B_\lambda C]]
=[[B_\lambda B]_{\lambda+\mu}C].
\]

On the left, brackets with \(R\) are known. Noncommutative Wick reduction of \(B\) against \(P_{AA}\) uses \(BA\) and then \(DA\), while reduction against \(P_{BB}\) uses \(BB,BC\) and the same lower composite operations. These are already matched rows. Virasoro descendants introduce only known stress-tensor operations.

On the right, the \(BB\) bracket contains only the vacuum, \(B,C,S_{10}\) families. Bracketing them with \(C\) uses \(BC,CC\), and the known composite expansion of \(S_{10}\) in \(AA\) and lower Virasoro families. Wick's integral term then uses \(AC,AD\) and already determined lower composites. It introduces no \(BE\) operation. These reductions take place below total elementary input weight eighteen; no commutative replacement of normal ordering is made.

Suppose two candidate algebras share the matched PBW basis and all these data. Let

\[
F(\lambda)=\Delta[B_\lambda E]
\]

be the difference of their BE brackets. Subtracting the two Jacobi identities and dividing by the common \(v\ne0\) gives the homogeneous equation

\[
\left(\mu+\beta(\lambda+\partial)\right)F(\lambda)
-\left(\lambda+\beta(\mu+\partial)\right)F(\mu)=0.
\tag{1}
\]

Here \(\partial\) acts on the coefficient states. Their identification is the fixed common PBW identification.

## Injectivity of the Jacobi operator

Locality makes \(F\) a polynomial in \(\lambda\). Set \(\mu=0\) in (1):

\[
\beta(\lambda+\partial)F(\lambda)
-(\lambda+\beta\partial)F(0)=0.
\tag{2}
\]

If \(F\) has positive degree \(N\), the coefficient of \(\lambda^{N+1}\) in (2) is \(\beta F_N\), where \(F_N\) is its leading coefficient. Since \(\beta\ne0\), this is impossible unless \(F_N=0\). Descending through the finite polynomial removes every positive-degree coefficient.

For the remaining constant \(F(\lambda)=F_0\), equation (1) becomes

\[
(1-\beta)(\mu-\lambda)F_0=0.
\]

Since \(\beta\ne1\), \(F_0=0\). Therefore the operator in (1) is injective for \(\beta=5/12\), and the complete BE row agrees.

The proof is vector-valued: it applies simultaneously to all PBW output states and does not require a list of their primary multiplicities. For an explicit coefficient computation, the same argument solves the inhomogeneous equation by descending powers of \(\lambda\); the comparison result only needs injectivity and existence of the two vertex algebras.

## Consequence

The BE row adds no independent quantum parameter once the stated lower rows are matched. Together with the separate AE/CD elimination and the remaining computed BD row, this closes the two base-row comparison required by [the E6 propagation lemma](e6-seed-propagation.md). Applying that final implication still requires checking that all of those prerequisite rows have actually been matched; the injectivity argument does not replace their calculations.
