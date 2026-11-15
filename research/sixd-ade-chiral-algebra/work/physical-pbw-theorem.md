# Physical Casimir independence and strong generation

Protected contour derivations give a general route to physical Casimir independence. Under the standard local SCFT and regular tensor-branch inputs stated below, every ordered normally ordered monomial in the holomorphic derivatives of the actual Casimir images is independent. An exact ordinary character bound then proves strong generation. The argument uses neither a proposed W-algebra OPE nor a map on all ultraviolet operators to a free theory.

This is a new physical derivation dated 2026-11-15, pending independent review. Its most substantial physical step is the large-radius evaluation of a protected linking response. This note proves the PBW/strong-generation part; the subsequent [full ADE synthesis](../output/ade-identification.md) supplies the separate quantum-OPE comparison.

## Physical input

The setting is the exact vacuum local cohomology in [the problem](../input/91-sixd-ade-chiral-algebra.md). The derivation uses:

1. The unitary SCFT local-operator framework, supersymmetry descent, separated-point Ward identities, and factorization of local products.
2. A fixed regular tensor-branch vacuum, preserving Poincaré supersymmetry and cluster decomposition, whose long-distance theory consists of rank-many free tensor multiplets with a nondegenerate constant kinetic metric and irrelevant higher-derivative interactions.
3. The specified primitive half-BPS operators have vacuum functions given by independent homogeneous Cartan invariant polynomials \(f_i\). The linear massless coupling of each insertion is the derivative of its vacuum function.

The regular tensor effective theory is the standard one developed, for example, in [Córdova–Dumitrescu–Yin, arXiv:1505.03850](https://arxiv.org/abs/1505.03850). The Casimir assignment is the input from supplied [BRvR Section 4](../input/arxiv-1404.1079v2/source/sections/S4_nonabelian_conjecture.tex). These inputs do not assume physical strong generation or a principal-W description.

## Protected response

The preserved Poincaré charge \(q=Q_{\mathbf1,3}+Q_{\mathbf2,4}\) has the same harmonic space as the specified chiral charge. The [product comparison](holomorphic-topological-product.md) proves

\[
A_{\mathrm{HT}}\cong\operatorname{gr}_R V
\]

as supercommutative differential algebras, with \(D=\partial_z\).

At a fixed regular vacuum \(a\), ordinary expectation gives a character \(\varepsilon_a\) of \(A_{\mathrm{HT}}\) and satisfies \(\varepsilon_aD=0\). Its multiplicativity follows by separating the HT product in a topological direction and using cluster decomposition. This requires only a constant physical vacuum.

The [source construction](holomorphic-source-construction.md) defines even derivations \(\delta_{i,n}\) by integrating \(z^n dz\) times the fourth supersymmetry descendant of the primitive operator over a linking five-sphere. Descent makes them well defined on actual cohomology. Splitting a linking contour proves the derivation rule, and translation gives

\[
[\delta_{i,n},D]=n\delta_{i,n-1}.
\]

Quantum numbers and Lorentz invariance of the vacuum give

\[
\varepsilon_a(\delta_{i,n}f_j)=\delta_{n,1}g_{ij}(a).
\]

The radius of this protected linking response can be taken into the free infrared regime. The single massless tensor contraction survives; multiple contractions and irrelevant interactions vanish by power counting. The four-descendant free residue is nonzero, as shown explicitly in the source note. Thus

\[
g_{ij}(a)=\kappa\sum_{u,v}
\partial_u f_i(a)\,\eta^{uv}\,\partial_v f_j(a),
\qquad \kappa\ne0.
\]

The Chevalley Jacobian is invertible at a regular Cartan point, so \(g(a)\) is invertible. No identification of this higher linking operation with a subleading chiral OPE bracket is needed.

## Independence theorem

The hypotheses of the [protected-derivation lemma](hamiltonian-jet-independence.md) now hold. Its formal characters

\[
\varepsilon_a\circ\exp\left(\sum_{i,m=0}^{M}t_{i,m}\delta_{i,m+1}\right)
\]

have an invertible Jacobian on any finite collection \(D^m f_j\). The lemma proves that every Casimir jet is algebraically independent in the actual \(A_{\mathrm{HT}}\).

Consider a finite linear relation between fixed-order, fixed-bracketing normally ordered monomials in \(\partial^m w_i\) in \(V\). At a fixed conformal weight, the R-filtration is bounded. Taking the highest nonzero R component would give a polynomial relation among the \(D^m f_i\) in \(\operatorname{gr}_R V\cong A_{\mathrm{HT}}\). The independence just proved rules this out. Therefore all the proposed PBW monomials are linearly independent.

In particular, without any index assumption,

\[
\operatorname{ch}V_{\mathfrak g}\ \geq\
P_{\mathfrak g}(q):=\prod_{i=1}^{r_{\mathfrak g}}\prod_{m\geq0}(1-q^{d_i+m})^{-1}
\]

coefficientwise in ordinary dimensions. This is a physical lower bound under the stated inputs, rather than a comparison of two candidate algebraic characters.

## Strong generation consequence

If an independent exact physical calculation supplies \(\operatorname{ch}V\leq P_{\mathfrak g}\), the independent monomials above saturate every graded space. They form a basis, and the actual \(w_i\) strongly generate \(V\). No extra generator can replace a missing composite, because no composite is missing.

For the A-series, the exact localized physical index used throughout this unit gives the required upper bound. The [parity argument](physical-completeness.md) converts it to an ordinary character. The D-series localized formula gives the same consequence. The subsequent [global index derivation](exceptional-global-index.md) supplies the upper bound uniformly across ADE on the standard sphere-factorization relation with physical six-dimensional BPS indices as its blocks. That framework fixes the meaning of the exceptional specialization; an arbitrary meromorphic patch prescription is not substituted for the physical index. The lower-bound argument above is independent of this localization input.

## Consequence for rank five

At \(A_5\), the degrees are \(2,3,4,5,6\) and the charge is \(845\). With the exact A-series index, the preceding argument establishes the physical strong-generating spectrum and PBW independence. The supplied BRvR [index section](../input/arxiv-1404.1079v2/source/sections/S41_index.tex) records uniqueness of the crossing solution with these generators in its \(A_5\) case, and states absence of additional vacuum nulls for the principal A-series algebra at the physical charge. Taking these mathematical reference results as inputs, the actual generating OPE defines an injective conformal homomorphism from \(\mathcal W^{-7}(\mathfrak{sl}_6,f_{\mathrm{prin}})\). The full character makes it surjective. Both target clauses therefore follow for \(A_5\) under the physical inputs of this note and the stated classification/simplicity input.

The separate [rank-five identification](rank-five-identification.md) combines its finite spectrum calculation, mode criterion, endpoint subalgebra, and module obstruction into a second proof without the general large-radius response argument. The endpoint exclusions use those explicit algebraic steps, not bounded character agreement alone.

## General identification

Strong generation and a PBW basis do not by themselves specify every singular OPE coefficient. The subsequent arguments supply that separate step. The [secondary comparison](secondary-ope-comparison.md) and [fixed-fiber universality](free-a-identification.md), followed by the [Newton/Ward parameter proof](a-principal-parameter.md), identify every A type under the retained physical inputs. The [D-series comparison](d-series-identification.md) identifies every D type with the explicit physical involution input. The [complete E6 reconstruction](e6-identification.md) and its independent [deformation argument](e6-deformation-cohomology.md) supply E6. The [E7 comparison](e7-identification.md) and the [E8 comparison](e8-identification.md) fix every generating OPE through Gram reconstruction and mode propagation. Thus both clauses of the ADE target hold in the assembled argument on the stated physical framework inputs; central charge and degree agreement have not been substituted for the quantum comparison.

The critical review points of this general result are the protected linking operation and its large-radius response. The proof records them explicitly so they can be examined without confusing the new derivation with an assumed free-field realization or an already-established principal-W correspondence.
