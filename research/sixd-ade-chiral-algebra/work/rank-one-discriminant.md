# Rank-one central class at the reflection divisor

For the rank-one hydrodynamic PVA, the Virasoro central cocycle is globally nontrivial but becomes a coboundary after the discriminant coordinate is inverted. An explicit primitive is

\[
F=\frac14D^2\log t
=\frac14\left(\frac{D^2t}{t}-\frac{(Dt)^2}{t^2}\right).
\]

The logarithm is notation only: \(F\) belongs to the localized differential algebra \(\mathbb C[t,t^{-1},Dt,D^2t,\ldots]\). Its double pole along \(t=0\) is forced in the relevant homogeneous class. This gives a concrete version of the discriminant obstruction discussed in [the Cartan quantization note](cartan-quantization.md), without invoking a general global cohomology theorem.

## Convention and coboundary

Let

\[
A=\mathbb C[t,Dt,D^2t,\ldots],
\qquad
\{t_\lambda t\}=2t\lambda+Dt.
\]

The corresponding Hamiltonian differential operator is \(H=2tD+Dt\), with coefficients written to the left of \(D\). For an evolutionary coordinate change \(s=t+\varepsilon F\), let \(D_F=\sum_j(\partial F/\partial D^jt)D^j\) be the Fréchet derivative. Expressing the pushed-forward bracket in \(s\) gives

\[
\delta_FH=D_FH+HD_F^*-\bigl(2FD+DF\bigr).
\]

This fixes the coboundary sign used below. The last \(DF\) in parentheses is the derivative of the coefficient \(F\), not its Fréchet derivative.

For

\[
F=a\frac{D^2t}{t}+b\frac{(Dt)^2}{t^2},
\qquad
Q=4\frac{D^2t}{t}-5\frac{(Dt)^2}{t^2},
\]

direct composition gives

\[
\delta_FH
=4aD^3-2(a+b)\left(QD+\frac12DQ\right).
\]

Here \(DQ\) in the last term again denotes the derivative of the coefficient. Consequently

\[
\boxed{\delta_{\frac{\kappa}{4}D^2\log t}H=\kappa D^3.}
\]

Thus \(s=t-\varepsilon\kappa D^2\log t/4\) removes a deformation \(H+\varepsilon\kappa D^3\) to first order. The opposite sign introduces it. This is an infinitesimal PVA statement; no convergence or all-orders vertex-algebra equivalence is asserted.

The cocycle condition is explicit. The central part of the linearized Jacobi identity is

\[
(\lambda+2\mu)\lambda^3-(\mu+2\lambda)\mu^3
-(\lambda-\mu)(\lambda+\mu)^3=0.
\]

In fact \(H+\varepsilon\kappa D^3\) is the usual Virasoro PVA bracket for every formal \(\varepsilon\), so the infinitesimal deformation is unobstructed.

## Global nontriviality

Let \(I=(t,Dt,D^2t,\ldots)\subset A\). For any polynomial evolutionary field \(F\), every coefficient of \(D_FH+HD_F^*\) lies in \(I\), since every coefficient of \(H\), and every derivative of such a coefficient, lies there. The remaining term \(2FD+DF\) has differential order at most one.

Therefore the coefficient of \(D^3\) in every polynomial coboundary vanishes at the zero jet. It cannot equal the nonzero constant \(\kappa\). This proves that \(\lambda^3\) is not exact over \(A\), even if one allows arbitrary polynomial evolutionary fields without imposing the homogeneous restrictions below.

Restriction to \(A[t^{-1}]\) kills this class by the displayed primitive. In this precise sense the class is detected at the reflection divisor. Variational cohomology is not being treated as an ordinary \(A\)-module: no claim that multiplication by a power of \(t\) annihilates the class is needed or implied.

## Graded component and forced pole order

The relevant grading is

\[
\operatorname{wt}(t)=2,\qquad
\operatorname{wt}(D)=\operatorname{wt}(\lambda)=1,
\qquad
R(D^jt)=2,\qquad R(\lambda)=0.
\]

The hydrodynamic bracket on \((t,t)\) has weight three and output \(R=2\). The central correction has the same conformal weight three and output \(R=0\). Thus its extra negative degree is the filtration degree \(R\), not conformal weight: it lowers total input \(R\) by four, compared with the leading bracket's decrease of two.

A polynomial two-cochain in this specified sector is necessarily \(\kappa\lambda^3\): output \(R=0\) excludes every jet of \(t\), and weight three fixes the power of \(\lambda\). It satisfies Jacobi and is globally nonexact. Hence this homogeneous component of variational \(H^2\) is one-dimensional. This is a computation of that component, not a classification of every graded piece of \(H^2\).

A homogeneous primitive after inverting \(t\) must have weight two and \(R=0\). Its total derivative degree is therefore two, and its most general form is precisely

\[
F=a\frac{D^2t}{t}+b\frac{(Dt)^2}{t^2}.
\]

The coboundary formula forces \(a=\kappa/4\) and \(b=-\kappa/4\). In particular, the double pole is unavoidable for nonzero \(\kappa\).

The conclusion also holds in the larger order-two ansatz

\[
F=a(t)D^2t+b(t)(Dt)^2,
\]

with rational coefficients. The \(D^3\) coefficient of \(\delta_FH\) is \(4ta(t)\), so \(a(t)=\kappa/(4t)\). The lower coefficients then force \(b(t)=-\kappa/(4t^2)\). There is no alternate order-two primitive with only a simple pole. The minimality statement concerns this homogeneous derivative-order-two class; it is not a claim about arbitrary inhomogeneous higher-order representatives.

## Reflection cover

On the cover \(t=x^2/2\), the undeformed bracket is \(\{x_\lambda x\}=\lambda\). Lifting \(\delta t=F\) gives \(\delta x=G=F/x\), hence

\[
G=\frac{\kappa}{2}
\left(\frac{D^2x}{x^2}-\frac{(Dx)^2}{x^3}\right).
\]

This vector field is odd under \(x\mapsto-x\), so it is equivariant for the reflection. It has pole order three along \(x=0\). The original primitive \(F\), viewed as a scalar on the cover, has pole order two; the extra inverse power in \(G\) comes from the Jacobian \(dt/dx=x\).

The central cocycle itself pulls back to the Hamiltonian operator

\[
\kappa\,x^{-1}\circ D^3\circ x^{-1}.
\]

Its leading coefficient is \(\kappa/x^2\), and its constant coefficient is

\[
\kappa\left(
-\frac{D^3x}{x^3}
+6\frac{(Dx)(D^2x)}{x^4}
-6\frac{(Dx)^3}{x^5}
\right).
\]

The free-boson coboundary of \(G\) is exactly this pulled-back operator. Both the cocycle and its primitive are meromorphic at the reflection hyperplane; neither belongs to the polynomial Cartan complex used in the cover-rigidity argument. This explicitly explains how polynomial Weyl-equivariant cover rigidity can coexist with a nontrivial global Virasoro central class on the quotient.

The calculation also extends to a direct product with tangential free bosons, leaving those coordinates fixed. It identifies the transverse local model at one smooth reflection component. It does not settle compatibility at intersections of reflection divisors or determine higher-rank global cohomology.

## Reproduction

Run the following command:

    uv run research/sixd-ade-chiral-algebra/work/rank-one-discriminant.py

The [script](rank-one-discriminant.py) checks differential-operator composition, formal adjoints, the localized primitive, the central Jacobi identity, uniqueness in the general order-two ansatz, and the reflection-cover pullback. The argument above supplies the global non-exactness proof independently of those symbolic checks.
