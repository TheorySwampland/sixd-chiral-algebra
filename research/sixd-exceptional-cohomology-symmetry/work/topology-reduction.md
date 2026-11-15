# Reduction of the formal extension problem

Status: derived in the initial exploration on 2026-11-15; not independently reviewed. The result below does not establish the existence of an exceptional action.

## Statement

For the physical cohomology in [the question](../input/92-sixd-exceptional-cohomology-symmetry.md), an algebraic representation of the polynomial algebra \(E_{\mathrm{pol}}(3|6)\) extending the specified residual action extends uniquely to a representation of the full formal algebra \(E(3|6)\). The resulting representation is smooth and fixes the vacuum. Conversely, any algebraic representation of the full formal algebra with the specified residual restriction is automatically smooth and fixes the vacuum.

Thus the topology and vacuum requirements introduce no further obstruction after a polynomial exceptional extension has been constructed. The substantive open step is constructing that algebraic extension on the exact physical module.

## Physical grading

Write \(S=J_1+J_2+J_3\), \(R=R_1+R_2\), and

\[
D=\frac{3H+S}{4}.
\]

The assigned charges of \(Q_{\mathrm{hol}}\) give \([D,Q_{\mathrm{hol}}]=0\). On its harmonic representatives, unitarity and the anticommutator in the question give

\[
H-S-2R=0.
\]

Apply an even sign flip in the rotation Weyl group, keeping the R-symmetry weight fixed. The three corresponding supercharge anticommutators are nonnegative:

\[
H-J_i+J_j+J_k-2R\geq0,
\qquad \{i,j,k\}=\{1,2,3\}.
\]

Subtracting the harmonic equality yields \(2(J_j+J_k)\geq0\). Summing proves \(S\geq0\), hence

\[
D\geq\frac34H\geq0.
\]

The finite-energy condition in the question gives an algebraic sum of simultaneous compact-charge eigenspaces. On harmonic states \(H=S+2R\) belongs to a discrete half-integral lattice, because rotation and R-symmetry weights do. Since \(H\leq4D/3\), each fixed \(D\)-eigenspace is a finite sum of finite-dimensional energy eigenspaces. In particular, \(D\) is diagonalizable with nonnegative spectrum on the required algebraic state space. Under the usual unique-vacuum property of the stated SCFT, its zero eigenspace is the vacuum line; the arguments below only need nonnegative spectrum and residual invariance of the vacuum.

Let \(e=\sum_i z_i\partial_i\). In the embedding fixed in [2210.07910v1, Section 3.2.1](https://arxiv.org/abs/2210.07910v1), \(\partial_i\) acts by a retained holomorphic translation \(P_i\). Since \([e,\partial_i]=-\partial_i\) and \([D,P_i]=P_i\), the residual action has \(\rho(e)=-D\). The residual odd raising generators have \(D\)-degree \(1/2\). The centralizer of \(\mathfrak{sl}_3\oplus\mathfrak{sl}_2\) inside the residual even algebra is the one-dimensional span of this grading generator, so there is no independent scalar or R-symmetry shift to add to this identification.

## Taylor weight

For a homogeneous coefficient of polynomial degree \(r\), the \(\operatorname{ad}e\)-weights are

| Component | Euler weight |
| --- | --- |
| Vector field \(f\partial_i\) | \(r-1\) |
| Current \(f a\), \(a\in\mathfrak{sl}_2\) | \(r\) |
| Odd form \(f\,dz_i\otimes K^{-1/2}\otimes u\) | \(r-\tfrac12\) |

The last weight follows from the form contribution \(+1\) and the half-density contribution \(-3/2\). Consequently all weights are at least \(-1\), each weight space is finite-dimensional, and every weight in \(F^mE\) is at least \(m-1\). An element of Euler weight \(\lambda\) maps physical degree \(d\) into degree \(d-\lambda\).

## Automatic continuity lemma

Suppose an algebraic representation \(\rho:E\to\operatorname{End}(V)\) is already given, with \(\rho(e)=-D\), where \(V=\bigoplus_{d\geq0}V_d\). No continuity of \(\rho\) is assumed.

Fix \(v\in V_d\) and an integer \(m\) with \(m-1>d\). For every target degree \(b\geq0\), define

\[
T_b:F^mE\longrightarrow V_b,
\qquad T_b(x)=\operatorname{pr}_{V_b}\rho(x)v.
\]

The representation identity gives

\[
T_b\bigl((\operatorname{ad}e-(d-b))x\bigr)=0.
\]

On \(F^mE\), the operator \(\operatorname{ad}e-(d-b)\) is invertible: divide each homogeneous coefficient by its nonzero scalar weight difference. This inverse is a well-defined operator on formal series, because every weight is at least \(m-1>d\geq d-b\). It follows that \(T_b=0\) for every \(b\), and therefore \(\rho(F^mE)v=0\).

For a finite sum of degree eigenvectors, take the largest degree occurring. An explicit sufficient bound is

\[
m(v)=\lfloor d_{\max}(v)\rfloor+2.
\]

This proof treats full formal tails directly. It does not interchange a representation with an infinite sum before continuity has been proved.

## Extension from polynomial modes

Conversely, suppose only \(\rho_{\mathrm{pol}}\) is given. If \(x=\sum_{\lambda\geq-1}x_\lambda\) is a formal element and \(v\in V_d\), set

\[
\rho(x)v=\sum_{\lambda\leq d}\rho_{\mathrm{pol}}(x_\lambda)v.
\]

This is a finite sum; homogeneous terms with \(\lambda>d\) must annihilate \(v\). It defines a linear action on the algebraic direct sum without completing the state space. The Lie identity follows by truncating both inputs sufficiently far: all algebra weights are bounded below by \(-1\), so terms in either input of weight greater than \(d+1\) cannot contribute to either a bracket or either ordered composition on \(v\). The polynomial representation identity then applies to these finite truncations. This is equally valid for the supercommutator.

The automatic continuity lemma proves uniqueness among all algebraic extensions with this Euler action. Every such extension agrees with its polynomial truncation on each vector.

## Vacuum

Every positive Euler-weight mode annihilates \(|0\rangle\), since it would create a negative \(D\)-degree. All nonpositive Euler-weight modes of \(E\) are already in the fixed residual algebra: constant vector fields, constant odd forms, linear vector fields, and constant \(\mathfrak{sl}_2\). They annihilate the vacuum by residual invariance. Smoothness handles a full formal series. Thus the vacuum condition follows as well.

## Consequence for the next step

One may work with polynomial modes and finite grading levels when constructing an extension. A failure to construct such an action cannot be repaired merely by changing the Taylor prescription, while a successful polynomial construction requires no new completion of \(H_{\mathfrak g}\).

The separate [algebraic route](algebra-extension.md) addresses generalized Verma modules and stability of their physical null relations. None of the arguments here assumes the holographic candidate complex equals exact interacting cohomology, or that an index determines an actual parity-graded module.

## Residual complete reducibility

The positive inner product after removing physical null states restricts to harmonic representatives. The residual algebra is the centralizer of \(Q_{\mathrm{hol}}\) and its radial adjoint, modulo the generator acting trivially on harmonic states; its image is closed under radial adjoint. Consequently an algebraic residual submodule \(W\subset H_{\mathfrak g}\) has an algebraic invariant orthogonal complement. Indeed, \(D\)-invariance decomposes \(W\) into its intersections with the finite-dimensional \(D\)-eigenspaces, and the sum of their orthogonal complements is a complement inside the same algebraic direct sum. If \(w\in W\), \(v\in W^\perp\), and \(x\) is a residual generator, then \(\langle w,xv\rangle=\langle x^\dagger w,v\rangle=0\), with the appropriate physical super-adjoint convention. No Hilbert closure is used.

Choose an irreducible compact \(\mathfrak{sl}_3\oplus\mathfrak{sl}_2\) summand \(F\) at the smallest remaining \(D\)-level. All residual lowering modes annihilate it. The residual cyclic module generated by \(F\) is irreducible: any proper submodule cannot meet \(F\), and its invariant orthogonal complement would contain \(F\), hence the entire cyclic module, forcing the submodule to vanish. Splitting off this module and repeating at each occupied degree decomposes the physical space algebraically into residual irreducibles. The discrete grading and finite-dimensional degree spaces ensure that every finite-degree state is reached after finitely many preceding degree levels and finitely many splits at each level.

This verifies the complete-reducibility hypotheses used by the semisimple reduction in [the algebraic route](algebra-extension.md), under the physical unitarity and radial-quantization assumptions already specified in the question. In particular, arbitrary mixing of residual summands by extra exceptional generators cannot rescue a nonextendable residual irreducible type.
