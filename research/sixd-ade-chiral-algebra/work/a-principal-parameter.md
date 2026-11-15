# Principal parameter from the first Newton relation

The physical Cartan symbol of the first truncation, together with two Virasoro Ward identities, selects the principal parameter for every \(A_{N-1}\) for which the universal map has been established. In particular, the [physical PBW theorem](physical-pbw-theorem.md), [secondary OPE comparison](secondary-ope-comparison.md), and [universal admission](free-a-identification.md) now give the complete conditional A-series identification, using the earlier low-rank results for the remaining cases.

This is a new derivation dated 2026-11-15, pending independent review. It retains the physical inputs of the linked PBW and secondary-OPE arguments. Its parameter-selection step is algebraic and does not assume exhaustion of universal truncation curves.

## Algebraic setting

Fix \(N\geq4\). Write \(\mathcal U=\mathcal W(c,\lambda)\) in Linshaw's recursive convention,

\[
W^2=L,\qquad W^3_{(5)}W^3=\frac c3\mathbf1,
\qquad W^{j+1}=W^3_{(1)}W^j.
\]

Suppose a specialization of \(\mathcal U\) surjects onto an algebra \(V\) freely strongly generated in weights \(2,\ldots,N\). Assume its highest-R scalar symbols are the traceless type-A Casimir functions with the gradient second-pole bracket established in the secondary-OPE note. Derivatives preserve R degree, and \(W^j\) has parity \((-1)^j\).

The character comparison gives a first kernel vector in weight \(N+1\), unique up to scalar and monic in \(W^{N+1}\). No kernel exists in weights at most \(N\). These are the fixed-fiber conclusions of [the first-relation argument](free-a-identification.md).

Let

\[
p_s=\sum_{a=1}^{N}x_a^s,\qquad p_1=0,
\qquad
g(p_i,p_j)=ij\left(p_{i+j-2}-\frac{p_{i-1}p_{j-1}}N\right).
\]

The symbols of the recursive fields obey

\[
f_2=\frac12p_2,\qquad f_3=a p_3,\qquad
f_{j+1}=g(f_3,f_j).
\]

The [scalar seed calculation](a-cubic-normalization.md) proves

\[
a^2=\frac{2N\lambda}{9}.
\]

For \(j\geq3\), \(f_j\) has a nonzero triangular \(p_j\) coefficient and is homogeneous of degree \(j-2\) in \(a\). Newton's identity eliminates \(p_{N+1}\) and therefore fixes a polynomial \(F_{N+1}^{\mathrm{top}}\) in the lower recursive symbols. Fix a PBW ordering and bracketing and use the corresponding normal polynomial to define

\[
S_0=W^{N+1}-F_{N+1}^{\mathrm{top}}(L,W^3,\ldots,W^N).
\]

Every \(k\)-factor monomial in \(F_{N+1}^{\mathrm{top}}\) has total conformal weight \(N+1\) and coefficient proportional to

\[
a^{2k-2}=\left(\frac{2N\lambda}{9}\right)^{k-1}.
\]

There are at least two factors. Thus \(F_{N+1}^{\mathrm{top}}\) is polynomial in \(\lambda\) and vanishes at \(\lambda=0\).

The actual first kernel vector has the form

\[
S=S_0+\text{normal monomials with derivatives}.
\]

Its parity forces the total derivative count of every correction to be even. Hence the corrections start at two derivatives.

## Auxiliary filtration

Give the universal coefficient ring and generators the auxiliary degrees

\[
\deg_{\mathrm{aux}}\lambda=2,\qquad
\deg_{\mathrm{aux}}c=0,\qquad
\deg_{\mathrm{aux}}W^j=j-2,\qquad
\deg_{\mathrm{aux}}\partial=0.
\]

These degrees are separate from physical R degree. The universal OPE construction implies

\[
\deg_{\mathrm{aux}}(A_{(m)}B)
\leq\deg_{\mathrm{aux}}A+\deg_{\mathrm{aux}}B
\]

for every vertex product.

Here is the induction establishing this bound. It holds term by term for the initial OPEs of total generator weight at most seven in [Linshaw, equations (5.4)–(5.7)](https://arxiv.org/html/1710.02275v5#S5). Derivatives preserve the bound, normal products add the degrees, and skew symmetry preserves it. Borcherds' identities consequently preserve it when products involving known normal polynomials are evaluated.

At the next total generator weight \(M\), the Jacobi equations used in Linshaw's §5.2 have three input spins summing to \(M+2\). Their total auxiliary degree is \(M-4\), exactly the allowed degree of the new two-generator OPE. The triangular reconstruction in Lemmas 5.3–5.6 divides only by numbers depending on the integer indices. It introduces no inverse power of \(c\) or \(\lambda\). For the simple-pole stage, [the explicit three-by-three system](linshaw-pole-zero-recursion.md) has determinant

\[
\frac{2(M-2)(M-1)}{5(M-4)(M-3)}\ne0\qquad(M\geq8).
\]

The remaining simple poles follow by the same index-only recurrence. Thus solving every new stage preserves the degree bound. The defining normalization \(W^{j+1}=W^3_{(1)}W^j\) is compatible because \(1+(j-2)=j-1\).

In particular, every coefficient remains polynomial in \(\lambda\), with the stated auxiliary upper bound. This polynomial property is essential in what follows.

## Primitive Ward obstruction

Put \(h=N-1\), and extract two coefficients in the universal PBW basis:

\[
A_N(c,\lambda)
=[\partial W^h]\,L_{(2)}S_0,\qquad
B_N(c,\lambda)
=[W^h]\,L_{(3)}S_0.
\]

Here \(L_{(2)}\) and \(L_{(3)}\) are the usual Virasoro modes \(L_1\) and \(L_2\). Both \(S_0\) and each of its displayed monomials have auxiliary degree \(N-1\). The target fields have auxiliary degree \(N-3\). Therefore \(A_N\) and \(B_N\) are polynomials of degree at most one in \(\lambda\).

Consider a derivative correction to \(S\), with total derivative count \(d\) and \(k\) generator factors. Before multiplying by its scalar coefficient, its auxiliary degree is

\[
N+1-d-2k.
\]

If \(d\geq4\), or if \(d=2\) and \(k\geq2\), this is strictly below \(N-3\). Since \(L\) has auxiliary degree zero, its modes cannot take that monomial to either of the two selected primitive directions. The corresponding coefficients vanish identically. This statement holds even if the scalar multiplying the correction is an arbitrary rational function of \(c,\lambda\).

The only correction that can contribute is

\[
u\,\frac{\partial^2W^h}{2}.
\]

Virasoro commutators give its primitive contributions:

\[
[\partial W^h]\,L_{(2)}\left(\frac{\partial^2W^h}{2}\right)=2h+1,
\qquad
[W^h]\,L_{(3)}\left(\frac{\partial^2W^h}{2}\right)=3h.
\]

The other terms in these actions involve generators of lower weight and do not affect these coefficients. Since the first kernel has no lower-weight part, \(L_{(2)}S=L_{(3)}S=0\). Eliminating \(u\) gives the necessary condition

\[
\boxed{
R_N(c,\lambda):=
B_N(c,\lambda)-\frac{3(N-1)}{2N-1}A_N(c,\lambda)=0.
}
\]

The residual \(R_N\) is affine in \(\lambda\). It is independent of the choices of derivative correction. A change of normal ordering in the fixed top polynomial also changes only such corrections, and hence leaves this residual unchanged.

## Nonzero linear-fiber value

At \(\lambda=0\), all initial OPEs are linear, with noncentral coefficients independent of \(c\). Linshaw's reconstruction preserves both facts: an inner central term is killed by any outer nonnegative product or derivative, while a final central term contributes only to the vacuum coefficient. The index-only linear solves introduce no central-charge dependence into noncentral coefficients. See [the linear-fiber argument](linshaw-lambda-zero-ward.md).

The exact [free-boson and finite-sum derivation](linear-a-virasoro-coefficient.md) proves, for \(j\geq5\),

\[
[\partial W^{j-2}]L_{(2)}W^j
=\frac{j(j-1)(j-2)(j-3)(2j+1)}{24},
\]

\[
[W^{j-2}]L_{(3)}W^j
=\frac{j(j-1)(j-2)(j-3)(7j+2)}{24}
\]

at \(\lambda=0\), for every \(c\). These formulas come from a closed bilinear realization and a finite binomial-moment identity; they are not an interpolation in \(j\). The charge-two realization is used only for its faithful linear basis of bilinears and derivatives, whose singular OPEs close linearly. Its normal-product relations are allowed; no PBW character criterion is invoked at charge two.

Since \(F_{N+1}^{\mathrm{top}}\) vanishes at \(\lambda=0\), set \(j=N+1\) in these expressions. Their Ward combination is

\[
\boxed{
R_N(c,0)=C_N:=
\frac{N^2(N+1)^2(N-1)(N-2)}{3(2N-1)}\ne0.
}
\]

The restriction \(N\geq4\) avoids the separate weight-four normalization. The smaller physical cases already have independent identifications.

## Principal comparison determines the affine polynomial

For fixed integer \(N\), the generic principal \(\mathcal W^k(\mathfrak{sl}_N)\) gives a universal quotient at

\[
\lambda_N(c)
=\frac{N^2-1}
{(N-2)\bigl(3N^2-N-2+c(N+2)\bigr)}.
\]

This is [Linshaw's Theorem 7.4](https://arxiv.org/html/1710.02275v5#S7). Its first monic relation has the same Cartan Newton symbol used above. One can see the latter directly from the standard principal Miura realization: ignoring derivatives in the product of the first-order Cartan factors gives the elementary symmetric functions of \(N\) eigenvalues, and removing the rank-one Heisenberg factor imposes \(p_1=0\). The free-boson OPE contracts their leading symbols by the same Cartan metric. The normalized recursive cubic field then obeys \(a^2=2N\lambda_N(c)/9\), by the same scalar seed calculation. The displayed [Miura formula and free-field OPE in Procházka, §3.1, equations (66)–(67)](https://arxiv.org/html/1411.7697#S3.SS1) make this symbol comparison explicit.

Consequently the generic principal relation satisfies the two Ward identities above and

\[
R_N(c,\lambda_N(c))=0.
\]

The function \(R_N(c,\lambda)\) is already known to be a polynomial affine in \(\lambda\), with the nonzero constant term \(C_N\). Therefore the preceding generic identity determines it completely:

\[
\boxed{
R_N(c,\lambda)
=C_N\left(
1-
\lambda\frac{(N-2)\bigl(3N^2-N-2+c(N+2)\bigr)}{N^2-1}
\right).
}
\]

This is a polynomial identity in \(c,\lambda\), so it holds at every fixed specialization. The use of the generic principal family here determines an explicitly bounded-degree polynomial; it is not an extrapolation of quotient structure or a classification of exceptional fibers.

The physical relation must obey \(R_N=0\), and \(C_N\ne0\). Hence

\[
\lambda_*=\lambda_N(c).
\]

At \(c=c_N=4N^3-3N-1\), this becomes

\[
\boxed{\lambda_*=\frac1{4(N-2)(N+1)^2}.}
\]

## Physical consequence

For \(N\geq8\), the physical PBW character and derived weak generation satisfy Linshaw's literal universal-membership criterion. For \(N=7\), the parity refinement in [free-a-identification.md](free-a-identification.md) supplies the same universal map. The preceding Ward obstruction therefore selects the principal parameter for every \(N\geq7\), without a truncation-curve exhaustion theorem.

At the physical level \(k=-N-1\), the principal specialization is nonsingular. The no-null mathematical input retained in the [quotient-and-character argument](universal-a-route.md) says that the universal principal algebra coincides with its simple quotient and has the free PBW vacuum character at this level. The same argument now gives the required isomorphism to the simple algebra,

\[
V_{A_{N-1}}\cong
\mathcal W_{-N-1}(\mathfrak{sl}_N,f_{\mathrm{prin}})
\cong
\mathcal W^{-N-1}(\mathfrak{sl}_N,f_{\mathrm{prin}}),
\]

with the actual Casimir images freely strongly generating the algebra. Together with the previously established conditional \(A_1,\ldots,A_5\) results, this completes the A-series under the explicit physical inputs retained throughout the unit.

The previously unresolved cubic norm is now a consequence:

\[
n_3=\frac{6c_N(N-2)(N+1)^2}{N},
\]

in the fixed vacuum-function normalization of [a-cubic-normalization.md](a-cubic-normalization.md). No direct ultraviolet-to-infrared equality of two-point norms was assumed.

## Finite execution at weight nine

The uniform obstruction emerged from an independent exact computation for \(N=8\), \(c=2023\). The implementation [a-universal-modes.py](a-universal-modes.py) constructs all needed OPEs through total generator weight twelve from the initial seeds and Linshaw's Jacobi induction. Its PBW word \((j,d)\) denotes \(\partial^dW^j/d!\).

[a-eight-singular-lift.py](a-eight-singular-lift.py) uses the seven-term Newton top polynomial computed in [a-newton-symbol.py](a-newton-symbol.py). The weight-nine odd subspace has 26 PBW words. Fixing \(W^9\) and the seven derivative-free coefficients leaves 18 derivative coefficients.

The primitive Ward coefficients of its prescribed \(S_0\) are

\[
A_8(2023,\lambda)
=-\frac67(3432112\lambda-2793),
\qquad
B_8(2023,\lambda)
=-6(2254064\lambda-1365).
\]

Among all 18 derivative words, only \(\partial^2W^7/2\) contributes to these primitive components, with coefficients \(15\) and \(21\). Their elimination gives exactly

\[
B_8-\frac75A_8
=-\frac{24192}{5}(1944\lambda-1).
\]

Thus the finite Ward obstruction alone forces \(\lambda=1/1944\), including every value where a generic full-system solve could have a denominator.

The full solve also completed. Thirteen \(L_1\) equations and five \(L_2\) equations determine the 18 derivative coefficients generically. All remaining \(L\) and cubic-mode conditions have numerator gcd proportional to \(1944\lambda-1\). The generic solution denominator is

\[
75075(12474000\lambda+100253).
\]

At its only parameter-dependent zero, \(\lambda=-100253/12474000\), the exact coefficient and augmented ranks are \(18\) and \(19\), so there is no additional lift. At \(\lambda=1/1944\), every tested \(L_{(n)}S\), \(n\geq2\), and \(W^3_{(n)}S\), \(n\geq2\), vanishes; modes beyond the tested finite ranges vanish by weight.

Implementation validation also passed an exact comparison with the independently displayed second pole in Linshaw's (A.3), all 30 self-OPE skew identities for spins four through six, and six additional Jacobi identities not used in the reconstruction. The simple-pole recursion was derived from Jacobi identities rather than copied from the apparent sign typo in the appendix.

The complete calculation is reproducible with

~~~sh
uv run research/sixd-ade-chiral-algebra/work/a-universal-modes.py --pair-weight 12 --save /tmp/a-universal-c2023.pkl
uv run research/sixd-ade-chiral-algebra/work/a-eight-singular-lift.py --print-lift
~~~

The first command completed in about 31 seconds in the recorded run; the second completed in a few seconds. The temporary OPE cache is about 90 KB and is not a source artifact. The optional printed lift lists all 18 exact derivative coefficients at the principal parameter.
