# Central charge pairing for the exceptional index

The required special-mass zero has a stronger explanation than differentiating a noncompact heat trace. At fixed positive instanton charge, a twist-neutral broken supercharge acts as a bounded Clifford generator on the physical BPS sector. Its anticommutator is a nonzero central constant. This forbids unpaired physical boundary states, including pointlike instantons. The analogous string-charge pairing explains the other special-mass identity.

The distinction that remains is between an actual physical supercharacter and a coordinate-relative or localization prescription for a divergent trace. The former vanishes by a representation-theoretic theorem; the latter need not, as an explicit counterexample below shows. This refines the possible boundary ambiguity in [the regulator note](exceptional-index-regulator.md). Status: derived research result dated 2026-11-15, awaiting independent review.

The subsequent [global index derivation](exceptional-global-index.md) uses the standard factorization relation in its documented physical-block sense. On that framework input, this pairing theorem applies directly and yields the full ADE product after the finite Weyl–Gaussian evaluation. The relative-trace distinction below remains necessary if a different patch prescription is proposed or factorization itself is being proved.

## The central algebra fixes the pairing

[Hwang–Kim–Kim, arXiv:1607.08557v2](https://arxiv.org/html/1607.08557), equations (2.1)–(2.3), displays the five-dimensional maximal supersymmetry algebra with instanton central charge

\[
K=\frac{4\pi^2k}{g_5^2}>0
\]

and electric central charge \(E=\operatorname{Tr}(\alpha\cdot\Pi)\). It distinguishes supercharges \(Q^A_{\dot\alpha},Q^a_{\dot\alpha},Q^A_\alpha,Q^a_\alpha\), under \(SU(2)_{1L}\times SU(2)_{1R}\times SU(2)_{2L}\times SU(2)_{2R}\). Positive-electric W particles preserve the first and fourth sets; positive instantons preserve the first and second. Their common BPS bound is \(H=K+E\).

Diagonalizing the central terms gives the four nonnegative anticommutator blocks, up to a shared positive normalization:

| Supercharge block | Anticommutator |
| --- | --- |
| \(Q^A_{\dot\alpha}\) | \(H-K-E\) |
| \(Q^a_{\dot\alpha}\) | \(H-K+E\) |
| \(Q^A_\alpha\) | \(H+K+E\) |
| \(Q^a_\alpha\) | \(H+K-E\) |

Choose the index differential from the first block and put \(H_Q=H-K-E\). On its harmonic BPS space, an appropriate complex component \(S_I\) of \(Q^a_\alpha\) satisfies

\[
S_I^2=0,\qquad \{S_I,S_I^\dagger\}=2K\,\mathbf1.
\]

The electric central charge cancels. Thus the argument covers dyonic instanton–W bound states as well as pure half-BPS instanton particles. The opposite R-chirality makes this component anticommute with the original differential and its adjoint, so it acts on the same harmonic sector rather than on an unrelated cohomology.

Likewise, a component \(S_E\) of \(Q^a_{\dot\alpha}\) obeys

\[
S_E^2=0,\qquad \{S_E,S_E^\dagger\}=2E\,\mathbf1
\]

on that space. On the tensor-branch chamber used for the string expansion, \(E=\mathbf n\cdot\mathbf v>0\) for every nonempty positive string charge \(\mathbf n\). This second Clifford pair therefore exists in every such sector.

These algebraic consequences use the common centrally extended maximal supersymmetry algebra. They do not require an ADHM construction, an exceptional instanton resolution, or a constituent picture of a pointlike BPS state.

## Fugacity matching

The index insertion in Hwang–Kim–Kim equation (2.13) is

\[
U=t^{2(J_{1R}+J_{2R})}u^{2J_{1L}}v^{2J_{2L}}w^{2\Pi},
\qquad
t=e^{-\epsilon_+},\quad u=e^{-\epsilon_-},\quad v=e^{-m}.
\]

The \(Q^a_\alpha\) block has weights \(u^{\pm1}v^{\pm1}\) and no \(t\) or gauge weight. At \(m=\epsilon_-\), choose opposite signs so that the weight is \(u/v=1\); at \(m=-\epsilon_-\), choose the \(uv=1\) component. Thus \(S_I,S_I^\dagger\) commute with \(U\) exactly at the desired instanton-vanishing loci.

The \(Q^a_{\dot\alpha}\) block has weights \(t^{\pm1}v^{\pm1}\). Its corresponding neutral component is available at \(m=\pm\epsilon_+\). The two mass specializations therefore neutralize different positive-central-charge Clifford pairs.

This matches the Goldstino loci of [Okuda–Pestun, arXiv:1004.1222v1](https://arxiv.org/html/1004.1222): their Nekrasov parameter obeys \(m_N=m+\epsilon_+\), so \(m=\pm\epsilon_-\) becomes \(m_N=\epsilon_1,\epsilon_2\). The present argument uses the five-dimensional algebra directly; it does not infer a finite-radius result by silently promoting their four-dimensional limit. The corresponding worldsheet enhancements are described in [M-Strings, Section 2.3.1](https://arxiv.org/html/1305.6322v2).

## Bounded Clifford lemma

**Lemma.** Let \(\mathcal H\) be a graded Hilbert space, and let \(S\) be a closed odd operator with a common dense invariant domain on which

\[
S^2=0,\qquad \{S,S^\dagger\}=c\,\mathbf1,\qquad c>0.
\]

Then \(S\) extends as a bounded operator on all of \(\mathcal H\), and

\[
a=\frac{S}{\sqrt c},\qquad J=a+a^\dagger
\]

satisfy \(a^2=0\), \(aa^\dagger+a^\dagger a=1\), and \(J=J^\dagger=J^{-1}\). In particular, \(J\) is an odd unitary that intertwines the even and odd subspaces. Every even operator commuting with \(S,S^\dagger\) has the same spectral representation on those two subspaces.

**Proof.** The anticommutator gives

\[
\|S\psi\|^2+\|S^\dagger\psi\|^2=c\|\psi\|^2.
\]

Both operators are bounded on the dense domain. Their bounded extensions coincide with the closed operators, and the identities extend by continuity. The projection \(a^\dagger a\) gives

\[
\mathcal H=\ker a\oplus a^\dagger\ker a
\cong\mathbb C^{1|1}\widehat\otimes\ker a.
\]

An even commuting observable preserves \(\ker a\) and acts identically on its \(a^\dagger\) copy. This proves the statement, including for continuous spectra.

It follows that an actual trace-class supertrace vanishes, as does every coefficient of a formal character with finite joint-charge multiplicity. Any well-defined spectral or distributional character invariant under unitary equivalence also vanishes. No integration by parts at spatial infinity is used.

Off the BPS locus, the same conclusion follows if the full operator realization obeys \(D=S_I+S_I^\dagger\), \(D^2=H_Q+2K\) and the relevant strong-commutation/domain conditions. Functional calculus gives the bounded odd unitary \(J=D(H_Q+2K)^{-1/2}\). The strict lower bound \(2K\) removes a kernel ambiguity in this normalization.

## What this excludes physically

An extra collection of physical states at a small-instanton singularity still has fixed \(k\), \(E\), and the same supersymmetry algebra. If it belongs to the indexed BPS space, it must carry the Clifford pair above. Hence it cannot add a nonzero supercharacter at \(m=\pm\epsilon_-\). The arbitrary boundary class \(\mathcal B_y\) exhibited in the regulator note is not automatically a physically admissible supersymmetric insertion: a nonzero specialization would fail to represent this full physical pairing.

Under the physical-supercharacter interpretation, both special identities now follow without an additional conjecture about the high-charge spectrum. Positive \(k\) sectors cancel at \(m=\pm\epsilon_-\), leaving the known zero-instanton perturbative Weyl denominator. Positive string-charge sectors cancel at \(m=\pm\epsilon_+\), leaving the pure momentum contribution. The coefficientwise perturbative reduction is written out in [the special-mass note](exceptional-index-identity.md).

## Why a local relative trace is a different object

The bounded-pairing theorem does not assert that every regularization of two divergent traces is invariant under its intertwiner. An elementary example makes the remaining distinction exact.

On \(L^2(\mathbb R_+)\), take \(A=\partial_x+a\), \(a>0\), with \(\operatorname{Dom}A=H^1_0\) and \(\operatorname{Dom}A^\dagger=H^1\). Then \(H_D=A^\dagger A\) is \(-\partial_x^2+a^2\) with Dirichlet boundary condition, while \(H_R=AA^\dagger\) has Robin boundary condition \(f'(0)=af(0)\). Neither has a zero mode; both have a positive gap \(a^2\). Polar decomposition of \(A\) supplies a bounded unitary intertwiner, hence an odd Clifford pairing of the two sectors.

Nevertheless the relative diagonal-kernel heat trace is

\[
\operatorname{Tr}_{\rm rel}(e^{-\beta H_R}-e^{-\beta H_D})
=\frac a\pi\int_0^\infty
\frac{e^{-\beta(p^2+a^2)}}{p^2+a^2}\,dp
=\frac12\operatorname{erfc}(a\sqrt\beta).
\]

The first equality follows from the relative scattering phase \(\delta(p)=\arctan(p/a)\), whose density contribution is \(\delta'(p)/\pi\); the second is the elementary Gaussian integral. Each individual heat operator is non-trace-class. The finite relative trace compares kernels in a coordinate identification, not through the unitary spectral intertwiner, and is nonzero at finite \(\beta\). It tends to zero in the ground-state limit. This example illustrates the scattering-density mechanism studied in [Dabholkar–Jain–Rudra, arXiv:1905.05207](https://arxiv.org/html/1905.05207), Section 3.

Thus continuity of the spectrum is not itself an exception to the Clifford lemma. The precise possible exception is a prescription that does not compute its unitary-invariant supercharacter. Likewise, meromorphic continuation through a fugacity value is not automatically the value of an otherwise divergent specialized trace; a neutral bosonic divergence could invalidate exchanging these operations.

## Consequence for the research route

The centrally extended algebra closes the proposed loophole of additional *physical* singular-sector BPS states violating the special-mass cancellation. The remaining comparison, if required by the intended level of rigor, is between the physical symmetry-compatible character and the specific localized/meromorphically continued exceptional genus used in the sphere integral. One must not list an arbitrary coherent boundary class as an independent physical possibility without checking its Clifford symmetry.

If the standard physical-index interpretation of those localization building blocks is accepted, the argument is an all-ADE spectral derivation within that framework. If that identification is being proved rather than imported, the relative-trace example shows why central-charge positivity alone does not finish it. In either interpretation, the original physical chiral-algebra OPE and strong-generation problem remains separate from this spectral result.
