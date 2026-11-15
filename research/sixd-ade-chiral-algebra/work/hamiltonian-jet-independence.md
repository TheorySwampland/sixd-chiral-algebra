# Casimir jet independence from protected derivations

A nondegenerate matrix of protected contour responses suffices to prove independence of all Casimir jets. The proof constructs formal characters by exponentiating derivations of the actual cohomology algebra; it does not require a map of the whole ultraviolet operator algebra to free fields, a nonconstant physical vacuum, or prior strong generation. The algebraic statement below is proved in full. Its physical application uses the linking operation and infrared response calculation specified below. This exploration result, dated 2026-11-15, awaits independent review.

## Algebraic criterion

Let \(A\) be a unital supercommutative algebra over \(\mathbb C\), with even derivation \(D\). Let \(f_1,\ldots,f_r\in A\) be even elements. Suppose there are even derivations \(\delta_{i,n}\), for \(1\leq i\leq r\) and \(n\geq0\), satisfying

\[
[\delta_{i,n},D]=n\delta_{i,n-1},\qquad [\delta_{i,0},D]=0.
\]

Suppose \(\varepsilon:A\to\mathbb C\) is a character with \(\varepsilon D=0\), and

\[
\varepsilon(\delta_{i,n}f_j)=
\begin{cases}
g_{ij},&n=1,\\
0,&n\ne1,
\end{cases}
\qquad\det g\ne0.
\]

Then all \(D^m f_i\), \(m\geq0\), are algebraically independent in \(A\).

No commutation assumption among the \(\delta_{i,n}\) is needed. They may take a Casimir expression to other elements of \(A\), including classes outside the differential subalgebra being tested.

## Proof

Iterating the translation commutator gives

\[
\delta_{i,n}D^m
=\sum_{k=0}^{\min(m,n)}\binom{m}{k}(n)_k
D^{m-k}\delta_{i,n-k},
\]

where \((n)_k=n(n-1)\cdots(n-k+1)\). Applying \(\varepsilon\) kills every term with \(m-k>0\). The remaining assumption on \(\varepsilon\delta f\) therefore yields

\[
\varepsilon(\delta_{i,n}D^m f_j)
=\delta_{n,m+1}(m+1)!\,g_{ij}.
\]

Fix \(M\geq0\), introduce \(r(M+1)\) formal parameters \(t_{i,m}\), and form the even derivation

\[
\mathscr D(t)=\sum_{i=1}^r\sum_{m=0}^{M}t_{i,m}\delta_{i,m+1}.
\]

Because \(\mathscr D(t)\) has positive formal-parameter order, \(\exp\mathscr D(t)\) is an automorphism of the \(t\)-adic extension of \(A\). This does not require local nilpotence on \(A\). Composing coefficientwise with \(\varepsilon\) gives an algebra homomorphism

\[
\varepsilon_t=\varepsilon\circ\exp\mathscr D(t):A\longrightarrow\mathbb C[[t]].
\]

The Jacobian at \(t=0\) of the \(r(M+1)\) functions \(\varepsilon_t(D^m f_j)\) is block diagonal, with blocks \((m+1)!g\). Its determinant is

\[
(\det g)^{M+1}\prod_{m=0}^{M}\big((m+1)!\big)^r\ne0.
\]

The formal inverse function theorem makes these functions, after subtracting their constant values, a system of formal coordinates. No nonzero polynomial in them can vanish. Consequently no polynomial relation among the \(D^m f_i\) with \(m\leq M\) can hold in \(A\). Every alleged relation uses a finite \(M\), proving the claim.

The proof constructs exactly the finite-jet test functionals needed in [the profile criterion](holomorphic-background-probe.md), entirely within the cohomology algebra. The parameters are formal algebraic sources, not an assertion that every value is a real supersymmetric spacetime configuration.

## Constant vacuum character

For the physical application, take \(A=A_{\mathrm{HT}}\) for the preserved Poincaré charge, and \(D=P_{12}\). The [product comparison](holomorphic-topological-product.md) identifies this algebra with \(\operatorname{gr}_R V\).

A fixed generic supersymmetric tensor-branch vacuum gives a natural candidate character \(\varepsilon_a\): take the vacuum expectation value of a closed operator. The ordinary supersymmetry Ward identity makes it vanish on exact operators. Translation invariance gives \(\varepsilon_aD=0\). The holomorphic-topological product can be defined by transverse separation; independence of that separation and cluster decomposition in the fixed vacuum make its expectation multiplicative. This uses a definite vacuum, rather than an average over moduli.

Unlike nonconstant profile probes, this step only uses an ordinary constant supersymmetric vacuum. Its values on the specified half-BPS scalars are the prescribed invariant polynomials \(f_i(a)\).

## Linking response required for the application

The needed derivations can be supplied by a protected linking operation in the holomorphic-topological theory. In the proposed normalization, the \(n\)-th mode is represented by a linking five-sphere integral of

\[
z^n\,dz\wedge\mathcal O_i^{(4)},
\]

where \(\mathcal O_i^{(4)}\) is the fourfold supersymmetric descendant of the primitive operator. Contour splitting gives the derivation identity; translation gives the mode commutator in the criterion. The four descendants lower R charge by two, so the operation is even. This is not the odd secondary operation obtained from three descendants on a transverse three-sphere.

The resulting mode on \(f_j\) has R charge \(d_i+d_j-2\) and holomorphic weight \(d_i+d_j-n-1\). In a Lorentz-invariant constant vacuum its expectation can be nonzero only for the scalar case \(n=1\). Thus the criterion reduces to invertibility of

\[
g_{ij}(a)=\varepsilon_a(\delta_{i,1}f_j).
\]

A radius-independent linking integral permits an infrared computation in the regular tensor vacuum. The [physical source construction](holomorphic-source-construction.md) supplies the descent and radius argument in detail. Its single massless contraction gives

\[
g_{ij}(a)=\kappa\sum_{u,v}
\frac{\partial f_i}{\partial a^u}(a)\,
\eta^{uv}\,
\frac{\partial f_j}{\partial a^v}(a),\qquad \kappa\ne0,
\]

with \(\eta\) the nondegenerate Cartan kinetic metric. The source note shows the suppression of multiple contractions and irrelevant interactions in the large-radius limit under the standard regular tensor EFT input. At a regular Cartan point, the Chevalley Jacobian is invertible, so this formula makes \(g\) invertible.

The algebraic criterion does not need this linking bracket to be identified with the R-drop-two bracket of the chiral vertex algebra. It only requires derivations of the already identified holomorphic-topological product, their translation relation, and the stated response matrix. This avoids adding a separate comparison of higher operations as a hypothesis.

## Consequence

With the protected linking operation and infrared response formula supplied by the source note, the criterion proves all Casimir jets independent in \(\operatorname{gr}_R V\) under its physical inputs. Taking the highest R part of any putative relation then proves the ordered normally ordered derivative monomials in the actual \(w_i\) independent in \(V\).

An exact ordinary character upper bound by the expected PBW product forces those monomials to span, proving physical strong generation. This final dimension argument applies to every ADE type for which that physical bound is available. It does not by itself determine the singular OPE coefficients or identify the principal W algebra. The original universal ADE proposition therefore still requires more than this criterion.
