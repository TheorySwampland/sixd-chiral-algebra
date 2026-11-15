# E6 Virasoro covariance reduction

The high negative-R tail of the E6 infinitesimal deformation problem vanishes. Combining the mixed-Virasoro calculation with the matrices below proves that conformally homogeneous PVA cohomology is zero in every additional R-loss sector \(\ell\geq8\). Consequently the physical parity-even problem can survive only at losses \(2,4,6\). No E6 metric coefficient and no Jacobi identity with three nonstress generators is needed for this reduction. The subsequent [global cohomology certificate](e6-deformation-cohomology.md) imposes the remaining seed Jacobi identities and reduces these candidates to the single central class.

For the remaining even sectors, the exact kernels after fixing the stress-tensor row have dimensions \(219,94,15\), respectively. These are covariance candidates, not full PVA cocycles. Together with the ten possible even stress-row parameters from the mixed calculation, they give an upper bound of 338 parameters before imposing the remaining Jacobi identities and residual gauge equivalence. The result is dated 2026-11-15 and awaits review.

## Grading and covariance equation

Let \(w_d\), for \(d=2,5,6,8,9,12\), be differential generators with conformal weight and R degree \(d\), and write \(T=w_2\). The leading Coxeter bracket obeys

\[
\{T_\lambda w_d\}_0=(D+d\lambda)w_d.
\]

An infinitesimal correction of additional R loss \(\ell\) has

\[
R\bigl(Q(w_h{}_\mu w_k)\bigr)=h+k-2-\ell,
\qquad
\operatorname{wt}\bigl(Q(w_h{}_\mu w_k)\bigr)=h+k-1,
\]

where \(\lambda,\mu,D\) have weight one and R degree zero. The total number of derivatives and powers of \(\mu\) in a coefficient monomial is therefore \(\ell+1\).

Suppose the entire stress-tensor row is zero: \(Q(T,{-})=0\). The linearized Jacobi identity on \((T,w_h,w_k)\) then becomes

\[
\boxed{
\{T_\lambda Q(w_h{}_\mu w_k)\}_0
-(D+\mu+k\lambda)Q(w_h{}_\mu w_k)
-((h-1)\lambda-\mu)Q(w_h{}_{\lambda+\mu}w_k)=0.
}
\]

The \(D\) in the second term is necessary: right sesquilinearity gives \(Q(w_h{}_\mu Dw_k)=(D+\mu)Q(w_h{}_\mu w_k)\).

For \(\ell>12\), the zero stress row is automatic because its output R degree would be negative. For every \(\ell\geq7\), [the exact mixed-Virasoro calculation](e6-deformation-count.json) shows that its \((T,T,w_d)\) cocycles are generator-change coboundaries. Thus any full cocycle in these sectors can first be gauged to zero stress row. This uses the mixed calculation, not just the degree count.

## Scalar vanishing lemma

Let \(a,b\) have integer primary weights \(h,k>1\), and assume the stress row is fixed. A scalar correction has the form

\[
Q(a_\mu b)=c\mu^{h+k-1}.
\]

Its covariance equation is

\[
c\left[((h-1)\lambda-\mu)(\lambda+\mu)^{h+k-1}
+(\mu+k\lambda)\mu^{h+k-1}\right]=0.
\]

Setting \(\mu=0\) forces \((h-1)c=0\), hence \(c=0\). This kills the loss-19 scalar term on \((w_9,w_{12})\) and the loss-22 scalar term on \((w_{12},w_{12})\).

The Virasoro central cocycle is not a counterexample: it changes \(Q(T,T)\), contrary to the fixed-row hypothesis. There is no exceptional weight-two scalar term for a different primary while that row remains fixed.

## Linear primary vanishing lemma

More generally let the output lie in the derivative span of a primary \(u_q\) of nonzero integer weight \(q\):

\[
Q(a_\mu b)=F(\mu,D)u_q,
\qquad
\deg F=N=h+k-q-1.
\]

If \(N\geq3\), then \(F=0\). To prove this, write \(F(0,z)=A z^N\), with \(z\) representing the derivative on \(u_q\). The covariance equation at \(\mu=0\) determines every coefficient:

\[
F(\mu,z)
=\frac{A}{(h-1)\mu}
\left[(z+q\mu)(z+\mu)^N-(z+k\mu)z^N\right].
\]

If \(A=0\), this already gives \(F=0\). Otherwise, substitute this expression into the covariance equation at \(z=0\), and cancel the nonzero scalar factor. The resulting necessary identity is

\[
\left[\lambda^2+(q-h+1)\lambda\mu+\mu^2\right](\lambda+\mu)^N
-(\lambda+k\mu)\lambda^{N+1}
-(\mu+k\lambda)\mu^{N+1}=0.
\]

Its \(\lambda^N\mu^2\) coefficient would require

\[
N(N+2q-2h+1)+2=0.
\]

Since all weights are integers, this implies \(N\mid2\), contradicting \(N\geq3\).

For loss 20, \(h=k=12\), \(q=2\), and \(N=21\). The ansatz consists of the 22 terms \(\mu^{21-r}D^rT\), \(0\leq r\leq21\). The contradiction coefficient above is \(22\), before multiplication by two. Therefore all 22 coefficients vanish using covariance alone, without imposing self-skew symmetry.

## Polynomial block calculation

For nonlinear output monomials, the calculation uses only the explicit primary action

\[
\{T_\lambda D^r w_d\}_0
=\sum_{s=0}^{r+1}
\left[\binom rs+d\binom r{s-1}\right]
\lambda^sD^{r+1-s}w_d,
\]

with out-of-range binomial coefficients zero, together with the Leibniz rule. This action preserves the multiset of underlying generators in a monomial. Consequently each input pair and each output factor type, such as \(T^4\), \(Tw_6\), or \(w_8\), gives a separate finite matrix. The constant and linear powers of \(\lambda\) cancel identically by translation and conformal weight; matrix rows need only retain powers at least two.

[e6-high-loss.py](e6-high-loss.py) constructs these matrices over the integers. Gaussian elimination modulo \(1{,}000{,}000{,}007\) proves full column rank for all sectors \(8\leq\ell\leq22\). A nonzero maximal minor modulo a prime is also nonzero over \(\mathbb Q\), so these are characteristic-zero vanishing certificates. No inference from a deficient modular rank is used to claim vanishing.

| Additional R loss | Nonstress coefficient count | Certified rank |
| --- | ---: | ---: |
| 8 | 2169 | 2169 |
| 9 | 1735 | 1735 |
| 10 | 1675 | 1675 |
| 11 | 1111 | 1111 |
| 12 | 1093 | 1093 |
| 13–22 combined | 1847 | 1847 |
| Total | 9630 | 9630 |

The largest factor-type block has 441 columns. [The result file](e6-high-loss-result.json) stores the modular pivot rows and pivot values. These high-loss blocks have full rank before self-skew symmetry is added; [the skew result file](e6-high-loss-skew-result.json) also records the lower-sector calculation.

It follows that a full cocycle of loss at least eight is first gauged to zero stress row and then vanishes identically by the covariance matrix. This proves cohomological vanishing, rather than merely eliminating one selected ansatz. There are no still higher sectors: the maximal possible loss is \(12+12-2=22\).

## Remaining covariance kernel

At lower loss, covariance has a nonzero kernel. Self-skew symmetry on a repeated input is imposed by

\[
Q(w_h{}_\mu w_h)+Q(w_h{}_{-\mu-D}w_h)=0.
\]

[e6-witt-kernel.py](e6-witt-kernel.py) computes exact rational nullspaces for every deficient block at losses \(2,4,6,7\), converts their vectors to primitive integer vectors, and checks each vector against every matrix row. The dimensions are therefore exact, not just modular upper bounds.

| Additional R loss | Nonstress coefficient count | Covariance and skew kernel dimension |
| --- | ---: | ---: |
| 2 | 1106 | 219 |
| 4 | 1871 | 94 |
| 6 | 2309 | 15 |
| 7 | 2077 | 2 |

The loss-seven kernel lies entirely in the \((w_{12},w_{12})\) block with output factor type \(T^5w_5\). It is excluded by physical R parity; no claim that its two vectors satisfy the remaining Jacobi identities is made.

[The exact kernel file](e6-witt-kernel-result.json) provides a basis for every block. A cochain basis entry records its power of \(\mu\) and its factors \((d,r)\), meaning \(D^r w_d\). Each kernel vector is a sparse list of integer coefficients indexed into that basis. This is directly usable as a reduced ansatz for the nonstress Jacobi identities.

The even fixed-row kernels have total dimension \(219+94+15=328\). The mixed calculation leaves at most ten even stress-row parameters, including the central term. For each admissible row, the set of completions satisfying stress covariance is either empty or an affine space modeled on the corresponding fixed-row kernel. Hence 338 is a bound before residual gauge and further Jacobi constraints. It does not assert that all ten rows extend, or that any of these 328 vectors is a full deformation cocycle.

## Reproduction

~~~sh
uv run research/sixd-ade-chiral-algebra/work/e6-high-loss.py --count-only
uv run research/sixd-ade-chiral-algebra/work/e6-high-loss.py
uv run research/sixd-ade-chiral-algebra/work/e6-high-loss.py --minimum-loss 1 --self-skew
uv run research/sixd-ade-chiral-algebra/work/e6-witt-kernel.py
~~~

The computations use one process and bounded factor-type matrices. They do not assemble or solve the full 21,483-coefficient E6 Jacobi problem.
