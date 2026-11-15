# Locality route to transverse-spin exclusion

Status: exploratory route, 2026-11-15. No general exclusion theorem for all interacting ADE theories was obtained. The route narrows what an additional physical argument must prove and gives an explicit countermodel to several tempting two-dimensional arguments.

## Target

The algebraic work reduces the remaining spectral question to the absence of nonzero transverse \(SU(2)\) spin in the six-dimensional Schur sector. Abstract unitary superconformal representation theory permits the obstructed families listed in [the residual shortening note](residual-shortening.md). A physical exclusion therefore has to use more than the positivity of one superconformal multiplet.

The possible extra inputs examined here are local stress-tensor Ward identities, absence of flavor and higher-spin symmetries, the global spin/R-symmetry structure, the tensor branch, and the topological-holomorphic construction of the Schur sector.

## Spin/R constraint

The [spin-charge route](spin-charge-route.md) derives a partial restriction from the standard combined spin/R background used in the global-anomaly literature. Under that physical background prescription, a genuine local operator obeys

\[
c_1+c_3\equiv d_2\pmod2,
\]

where \((c_1,c_2,c_3)\) are Lorentz Dynkin labels and \((d_1,d_2)\) are SO(5) labels in the convention of 1606.00810. It eliminates scalar \(\mathcal D[d_1,1]\) multiplets and every odd transverse Schur label.

It leaves the possible obstructions

\[
\mathcal B[c_1\in2\mathbb Z_{>0},c_2,0;d_1,0],\quad
\mathcal C[c_1\in2\mathbb Z_{\geq0},0,0;d_1,0],\quad
\mathcal C[c_1\in2\mathbb Z_{\geq0}+1,0,0;d_1,1].
\]

Their transverse highest labels are even and positive. Thus the background structure cannot by itself supply the complete exclusion. The anomaly references present that background structure as physical input; they do not independently construct the exact interacting ADE local-operator spaces.

## Conserved-current limit

[Buican–Hayling–Papageorgakis, 1606.00810v4](https://arxiv.org/abs/1606.00810v4), Section 5 and its spectrum tables, distinguish shortening from actual differential conservation equations. For the families relevant here, the latter occur only for B with \(d_1=d_2=0\), C with \(d_1+d_2\leq1\), and a small low-R range of D. Their discussion of higher-spin and extra-supercurrent multiplets is correspondingly restricted.

Consequently, eliminating conserved higher-spin currents or extra supersymmetry does not eliminate the whole obstruction list: it leaves infinitely many larger-\(d_1\) shortened multiplets without such conservation equations. A blanket inference from “shortened and spinful” to “higher-spin symmetry” would discard precisely this distinction.

The surviving transverse \(SU(2)\) is inherited from spacetime rotations, not a six-dimensional flavor symmetry commuting with the entire superconformal algebra. Absence of six-dimensional flavor-current multiplets therefore does not directly set this rotation action to zero.

## A unitary vertex-algebra countermodel

Here is a direct construction showing that unitarity, absence of weight-one currents, a unique stress tensor, and a compact continuous automorphism group do not imply that the automorphism group acts trivially. No six-dimensional realization is asserted.

Let \(\mathcal H_4\) be the positive-definite rank-four Heisenberg vertex algebra, with real currents \(a^i(z)\) and modes

\[
[a_m^i,a_n^j]=m\delta^{ij}\delta_{m+n,0},
\qquad
\omega=\frac12\sum_i a_{-1}^ia_{-1}^i|0\rangle.
\]

Identify its real current space with the quaternions \(\mathbb H\). Let \(Q_8=\{\pm1,\pm i,\pm j,\pm k\}\) act by left multiplication and take the fixed subalgebra

\[
V=\mathcal H_4^{Q_8}.
\]

The usual positive Hermitian form and local vertex products restrict to \(V\). Right multiplication by unit quaternions commutes with \(Q_8\), preserves the conformal vector, and acts on \(V\). Its effective connected group is \(SO(3)\), since right multiplication by \(-1\) agrees with an element already projected out on the left.

There are no invariant vectors in \(\mathbb H\), so \(V_1=0\). At weight two, the derivative-current summand has no invariants. The invariant symmetric quadratic tensors are one-dimensional: the real endomorphisms commuting with left \(Q_8\) are right quaternion multiplications, and their self-adjoint part consists only of real scalar multiplication. Therefore

\[
V_2=\mathbb C\omega.
\]

Let \(A\) be any of the three antisymmetric matrices for right multiplication by an imaginary quaternion. The state

\[
J_A=\sum_{i,j}A_{ij}a_{-2}^ia_{-1}^j|0\rangle
\]

lies in \(V_3\). It is nonzero and has positive norm \(2\sum_{ij}A_{ij}^2\). The three such states form an \(SU(2)\) spin-one representation, with highest Dynkin label \(\ell=2\). They are Virasoro primary: \(L_1J_A\) vanishes by antisymmetry, \(L_2J_A=0\), \(L_3J_A\) is proportional to \(\operatorname{tr}A=0\), and higher positive modes vanish by weight.

Thus local fields of weight three transform nontrivially under a compact continuous symmetry even though there is no weight-one current and the stress tensor is the only weight-two field. Their OPE with the stress tensor obeys the usual primary Ward identity. The symmetry need not be generated by zero modes of fields inside the fixed algebra.

One can also adjust the central charge without changing those low-weight conclusions. Take \(N\) copies and project by \(Q_8^N\rtimes S_N\). The fixed algebra has central charge \(4N\), no weight-one states, one weight-two stress tensor, and the weight-three triplet \(\sum_{a=1}^N J_A^{(a)}\). For example, \(N=169\) gives \(c=676\), the value \(4\dim\mathfrak g\,h^\vee+\operatorname{rank}\mathfrak g\) at \(\mathfrak g=D_4\).

This is a countermodel only to deductions using the listed vertex-algebra properties. It is not a counterexample to #92 and does not satisfy an established six-dimensional uplift. In particular, its weight-three triplet would require checking the low-R conserved-current constraints before any six-dimensional interpretation. It demonstrates that extra six-dimensional information cannot be replaced by an assertion that continuous vertex-algebra automorphisms must be generated by weight-one currents.

## Tensor-branch limitation

On a generic tensor branch, the infrared massless fields are free tensors, whose exceptional action supplies the algebraic construction used elsewhere. This does not give an automatic injection of the conformal-origin Schur sector into the free-tensor sector. A tensor expectation value breaks conformal symmetry, while the Schur differential uses conformal as well as Poincaré supercharges. One must supply a compatible deformation or transport theorem before comparing the two cohomologies.

More generally, protected information supported at a singular locus need not be detectable by evaluating at a generic point of moduli space. Assuming such injectivity would already exclude the potential extra protected sector under investigation. This route therefore needs a theorem about tensor-branch transport or a direct spectral calculation, rather than only the existence of the tensor branch.

## Topological and Ward route

[Bobev–Bomans–Gautason, 2010.02267](https://arxiv.org/abs/2010.02267), Section 3, relates the Schur construction to an \(\Omega\)-deformed topological-holomorphic twist. Its supercharge-square relation imposes invariance under the specified twisted rotation. It does not identify that single equivariant condition with triviality of every generator of the surviving transverse \(SU(2)\).

A sufficient physical mechanism would be a Ward homotopy for each transverse rotation charge \(J_A\): on the exact local-operator complex, construct an odd operator \(G_A\) with

\[
J_A=[Q_{\mathrm{Schur}},G_A].
\]

Then the whole connected transverse rotation group would act trivially on Schur cohomology. In a local-current construction, this would require a fermionic current primitive whose integrated Ward action is well-defined on the physical algebraic state space, including null-state removal.

Neither the abstract superconformal shortening conditions nor ordinary stress-tensor conservation alone provide these primitives. The prospective extra exceptional modes are natural candidates for them, but assuming their action would be circular for the current problem. An independently established exact Ward homotopy remains a worthwhile all-ADE route.

## Outcome

The strongest new physical restriction obtained here is the conditional spin/R parity rule. It leaves even positive transverse spin. The most concrete unresolved route is an exact transverse-rotation Ward homotopy; the most concrete direct test remains the fully refined Schur character for the D and E theories. No general locality theorem excluding all remaining families has been proved in this note.
