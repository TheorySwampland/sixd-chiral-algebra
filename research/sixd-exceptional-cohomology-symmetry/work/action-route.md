# Action route

Status: exploratory reduction, 2026-11-15. This route does not establish or refute Physics Atlas #92.

Subsequent result: [the direct stress-mode argument](../output/report.md) supplies the binary Ward action isolated below by using exact stress OPE selection, universal three-point normalization, and separated-point descent. It does not rely on the stronger interacting background-coupling premise whose gap this note records.

## Finding

The available local-symmetry calculation identifies the candidate acting algebra. It does not by itself construct its action on the exact interacting ADE state space specified in the question. A quantum Ward-action theorem would bridge this gap. The representation-only formulation permits a weaker bridge than a complete current or factorization-algebra construction, but the weakened bridge still needs proof.

## Source boundary

The prescribed [input authority](../input/README.md) and [question](../input/92-sixd-exceptional-cohomology-symmetry.md) govern this note. The following reference was additionally consulted on 2026-11-15:

* Ingmar Saberi and Brian R. Williams, [*Exceptional symmetry in six-dimensional superconformal quantum field theory*](https://brianrwilliams.github.io/papers-for-website/e36.pdf), manuscript dated September 2, 2026, 79 pages. Page references below use printed page numbers.

The manuscript's introduction and Theorem 3.1, pp. 2 and 18, distinguish the general proposed action from its abelian construction. Theorem 5.3, p. 42, is a quantum Noether theorem stated for free BV theories; Proposition 5.5, p. 43, applies it to the tensor multiplet. Section 5.4, pp. 46–47, extracts a state-space representation from an already exceptional-structured factorization algebra and states that the central cocycle vanishes on its regular exceptional subalgebra. Section 6.8, p. 69, also discusses a general supersymmetric factorization algebra's classical background. That passage does not supply an exact interacting quantization theorem or an identification with the physical cohomology in #92. Its Theorem 6.22 assumes the required conformal factorization-algebra structure. These are conditional constructions, consistent with the scope explicitly stated in the introduction.

The [author's current publication list](https://brianrwilliams.github.io/) describes the manuscript as a proposed enhancement with an abelian realization. A targeted search found no additional theorem giving the exact ADE action; this search result is evidence about the consulted sources, not a proof of mathematical openness.

## Background calculation

In [*Local superconformal algebras*, v2](../input/arxiv-2410.08176v2/source/conformalsugra.tex), the physical interpretation at source lines 247–257 starts from a theory equipped with a local symmetry or a coupling to the associated backgrounds. Its Noether discussion then produces a current map, allowing a local central extension. Thus the current map is conditional on the theory-level symmetry/background data; it is not produced solely from the abstract existence of the local algebra.

The six-dimensional calculation at source lines 1904–1920 identifies the holomorphic component model

\[
\Omega^{0,\bullet}(T)\oplus
\Pi\bigl(\mathbb C^2\otimes\Omega^{1,\bullet}\bigr)
\oplus\bigl(\mathfrak{sl}_2\otimes\Omega^{0,\bullet}\bigr),
\]

with the appropriate canonical-bundle weights implicit in the geometric presentation. On the formal three-disk, its degree-zero holomorphic algebra is the prescribed exceptional algebra. This determines a symmetry object and its brackets. It does not determine the images of those brackets as operators on every interacting theory.

In particular, the following attempted inference has a missing premise:

\[
\text{twisted background algebra}\simeq E
\quad\Longrightarrow\quad
E\longrightarrow\operatorname{End}(H_{\mathfrak g}).
\]

The missing datum is an action of the background algebra on the particular exact theory, compatible with twisting and with the physical state-space identification. An equivalence between two abstract algebras can transport an existing module structure; it cannot create a module structure on a previously specified vector space.

## Sufficient Ward statement

Here is a precise algebraic bridge that would suffice and does not require an OPE-compatible current realization. This is a direct derivation, independent of the cited papers' stronger framework.

Let \((C,d)\) be a supercomplex whose cohomology is identified with the exact \(H_{\mathfrak g}\), including physical parity and the removal of physical null states. For example, one may take the algebraic local-operator complex with \(d=Q_{\mathrm{hol}}\), provided all operations below act on that complex. For each homogeneous \(x\in E\), suppose there is an operator \(T_x\) of parity \(|x|\), linear in \(x\), satisfying

\[
[d,T_x]=0.
\]

Suppose for every homogeneous pair \(x,y\) there is an operator \(K_{x,y}\), of parity \(|x|+|y|+1\), such that

\[
[T_x,T_y]-T_{[x,y]}=[d,K_{x,y}].
\tag{1}
\]

Every bracket here is the supercommutator. Then

\[
\rho(x)[v]=[T_xv]
\tag{2}
\]

is well-defined: if \(dv=0\), then \(dT_xv=0\), and changing \(v\) by a boundary changes \(T_xv\) by a boundary. Equation (1) gives the Lie-superalgebra identity after passing to cohomology, since \([d,K_{x,y}]v=d(K_{x,y}v)\) for a cocycle \(v\). Only these first action identities are needed for the representation; constructing the whole hierarchy of current products is unnecessary for this implication.

To obtain precisely #92, the bridge must also establish:

* **Physical restriction:** for \(a\in\mathfrak{osp}(6|2)\), \(T_{\iota(a)}\) induces the prescribed residual operator, including its normalization.
* **Vacuum:** if \(\mathbf1\) represents the vacuum, then \(T_x\mathbf1\) is a boundary for every \(x\).
* **Taylor locality:** for every cohomology class \([v]\), some \(m\) makes \(T_xv\) a boundary for every \(x\in F^mE\).
* **State-space control:** the induced operators act on the algebraic finite-energy direct sum itself. Identifying a completed perturbative observable space or a formal power series space with \(H_{\mathfrak g}\) is insufficient.

The last two conditions are deliberately stated at cohomology level: the question does not require the chain-level operators themselves to be smooth, or even to preserve a chosen harmonic representative. A proof that they do would be stronger than necessary.

The subsequent [topology reduction](topology-reduction.md) sharpens this sufficient criterion for the physical state space: after a polynomial action with the required residual restriction is constructed on the algebraic cohomology, vacuum invariance and the unique smooth formal extension follow automatically. They need not be separately imposed on the chain-level operators.

## Anomaly distinction

This section is a logical analysis of the sufficient identities, rather than a claim of an interacting anomaly calculation.

If the right-hand side of (1) contains an additional scalar term \(c(x,y)\operatorname{id}\), the induced operators define a projective action unless that scalar cocycle vanishes or can be removed. Knowing that a particular regular-mode restriction has vanishing central cocycle removes that particular obstruction once an action has been constructed. It does not construct the operators \(T_x\), and it does not show that every possible failure of an interacting Ward identity is central.

Conversely, a nonzero anomaly of the full local symmetry or punctured mode algebra does not refute #92. The question asks only for an ordinary representation of regular formal \(E\), and it does not prescribe a quantum current. The two tasks have different hypotheses and conclusions. The absence of a need to specify a central charge in #92 should therefore be retained; replacing the target by anomaly cancellation would change the problem.

## Next step

The most economical construction route is to prove (1) directly for the regular modes of the twisted stress-tensor Ward operators on the exact interacting cohomology, or to prove a theorem that exact superconformal background covariance supplies those identities after twisting. One must track the finite-energy direct sum and residual embedding through that argument. A theorem for the free tensor or a proposed holographic complex does not finish this step for simple ADE theories.

The literature inspected here supports this route's motivation and supplies an abelian model. It does not presently settle the exact representation-only proposition. No obstruction to that proposition has been derived in this note.
