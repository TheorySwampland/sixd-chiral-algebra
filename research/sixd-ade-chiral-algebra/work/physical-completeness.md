# Physical completeness

Status: exploratory derivation, 2026-11-15. The universal ADE conjecture is not proved here. The strongest new reduction is a parity lemma that converts even the one-variable physical index into an ordinary character when its expansion has only integral powers. The remaining issue is constructing the physical Casimir-generated subalgebra with enough independent states.

The later [physical PBW theorem](physical-pbw-theorem.md) supplies the independent-state lower bound using protected contour sources and the standard regular tensor infrared theory. The [global index argument](exceptional-global-index.md) supplies the upper bound across ADE on the standard factorization relation with physical local blocks, so strong generation follows on those inputs. General singular-OPE identification remains separate. The source-specific qualifications below accurately describe what the earlier papers themselves establish; the new index derivation does not recast their finite tests as a theorem from those papers.

## Source

* Beem–Rastelli–van Rees, [arXiv:1404.1079v2](https://arxiv.org/abs/1404.1079v2), supplied source [Section 2](../input/arxiv-1404.1079v2/source/sections/S2_chiral_symmetry.tex), [Section 4.1](../input/arxiv-1404.1079v2/source/sections/S41_index.tex), [Appendix C](../input/arxiv-1404.1079v2/source/appendices/A3_characters.tex), and [Appendix D](../input/arxiv-1404.1079v2/source/appendices/A4_schur_operators.tex).
* Hwang–Kim–Kim, [*M5-branes, orientifolds, and S-duality*, arXiv:1607.08557v2](https://arxiv.org/html/1607.08557), Section 4.3, equation (4.22).
* Duan–Nahmgoong, [*Bootstrapping ADE M-strings*, arXiv:2009.03626v2](https://arxiv.org/html/2009.03626v2), Section 4.2, PDF equations (4.26), (4.29)–(4.31); HTML equations (66), (69)–(71).

## Parity lemma

Let $V_h$ denote the physical chiral-cohomology subspace of holomorphic weight $h$. Assume the unitary six-dimensional local-operator representation theory used in BRvR and finite multiplicity at each weight. Then

$$
(-1)^F\big|_{V_h}=(-1)^{2h}\operatorname{id}.
$$

Consequently, writing the one-variable index as a formal series in $q^{1/2}$ gives

$$
[q^h]\mathcal I(q,1)=(-1)^{2h}\dim V_h.
$$

In particular, if an exact physical index is a series in integral powers of $q$, all half-integral-weight spaces vanish and the index is the ordinary graded character of $V$.

Proof. A harmonic Schur representative satisfies $E=2R+h_1$, hence $h=(E+h_1)/2=R+h_1$. BRvR Appendix D shows that it is an $\mathfrak{so}(5)_R$ highest weight with labels $[d,0]$, so $R=d\in\mathbb Z$. The six-dimensional spin-statistics theorem gives $(-1)^F=(-1)^{2h_1}$: the central $2\pi$ rotation acts by $+1$ on tensor representations and by $-1$ on spinor representations. Therefore $2h=2R+2h_1$ has the required parity. Holomorphic derivatives preserve this identity because they increase $h$ by one. The coefficient formula follows by tracing on $V_h$.

The explicit Appendix C character list provides a convenient independent formulation of the same representation-theoretic derivation. Let $\chi_n(s)$ be the $SU(2)$ character of highest weight $n$ and spin $n/2$. Its fermion parity is $(-1)^n$. The cohomology character of each supermultiplet is $q^{h_0}\chi_n(s)/(1-q)$, with:

| Multiplet | $h_0$ | $n$ |
| --- | --- | --- |
| $\mathcal B[c_1,c_2,0;d_1,0]$ | $4+d_1+c_1/2+c_2$ | $c_1$ |
| $\mathcal C[c_1,0,0;d_1,0]$ | $2+d_1+c_1/2$ | $c_1+2$ |
| $\mathcal C[c_1,0,0;d_1,1]$ | $7/2+d_1+c_1/2$ | $c_1+1$ |
| $\mathcal D[0,0,0;d_1,0]$ | $d_1$ | $0$ |
| $\mathcal D[0,0,0;d_1,1]$ | $3/2+d_1$ | $1$ |
| $\mathcal D[0,0,0;d_1,2]$ | $3+d_1$ | $0$ |

Every row satisfies $2h_0\equiv n\pmod2$. The identity applies equally to descendants and does not require assuming that only the unstarred rows in BRvR Table 1 occur.

The original refined argument gives extra information. If $\mathcal I(q,s)$ is independent of $s$, expansion into linearly independent $SU(2)$ characters shows that all nontrivial transverse $SU(2)$ representations vanish. The one-variable argument above proves the ordinary-character statement but does not exclude bosonic nontrivial integer-spin transverse representations.

## Index status

For $A_{N-1}$, BRvR Section 4.1 imports the localized five-dimensional index and removes the free center-of-mass tensor. The resulting formula is

$$
\mathcal I_{A_{N-1}}(q,s)=\prod_{d=2}^{N}\prod_{m\geq0}(1-q^{d+m})^{-1}.
$$

Taking this computation as an exact index of the specified six-dimensional theory gives an exact ordinary character; the parity lemma shows that a full retained $s$ refinement is stronger than necessary for that purpose. The physical identification between the localized calculation and the six-dimensional index remains an input from that framework, not a consequence of the present algebraic reasoning.

The inspected $D_N$ calculation in Hwang–Kim–Kim takes $m=1/2$ and round-sphere squashing parameters $a,b,c\to0$. After removing the Casimir prefactor, equation (4.22) gives

$$
\mathcal I_{D_N}(q)=\operatorname{PE}\left[\frac{q^N+\sum_{j=1}^{N-1}q^{2j}}{1-q}\right].
$$

Although that particular computation has no surviving transverse fugacity, the parity lemma suffices to interpret an exact physical version of this formula as an ordinary character. It does not imply transverse-spin triviality by itself.

The exceptional case requires more care. Duan–Nahmgoong derive the expected ADE product from special values of the complete string elliptic-genus sum, their equation (4.26). They establish these values only for computed charges and explicitly identify the resulting exceptional calculation as a partial check. Their discussion states that the maximal nonzero base degree $2\rho$ is out of computational reach; the broader bootstrap also uses a conjectured Gopakumar–Vafa vanishing bound. Thus equations (4.29)–(4.31) are not an unconditional all-degree physical character theorem for $E_6,E_7,E_8$. This is a separate gap from determining OPE coefficients or proving physical strong generation.

## Rank-one consequence

Assume the exact $A_1$ physical index above and the stress-tensor Ward identity with $c=25$. The stress tensor defines a vacuum-preserving homomorphism from the universal Virasoro vacuum algebra at $c=25$ into $V_{A_1}$. This Virasoro vacuum algebra is simple: at $c=25$, the Kac determinant weights are $h_{r,s}=1-(r+s)^2/4$; at vacuum highest weight zero the sole positive-integer solution is $r=s=1$, whose $L_{-1}|0\rangle$ submodule has already been removed in the vacuum algebra. Thus the homomorphism is injective. Its character is $\prod_{m\geq2}(1-q^m)^{-1}$, which equals the physical ordinary character by the parity lemma. Weightwise injectivity and equal finite dimensions imply surjectivity.

Therefore both conjecture clauses for $A_1$ follow from the exact physical index input, without assuming physical strong generation: the single primitive degree-two half-BPS field is the stress tensor itself. This is a conditional derivation, not an independent derivation of the localized index.

## Remaining completeness gap

Let $U\subseteq V$ be the span of normally ordered products of derivatives of the specified physical $w_i$. If all expected PBW monomials in these fields are independent, then the product character gives $\dim U_h=\dim V_h$ at every weight and therefore $U=V$. No further index argument is necessary. Equivalently, an injective conformal homomorphism from the predicted simple principal $\mathcal W$ algebra that sends its generators to the physical $w_i$ would settle completeness once the physical ordinary character is known.

The half-BPS ring input proves that each primitive $w_i$ is an indecomposable strong generator when it occurs, as BRvR Section 2 explains. It does not prove that every derivative composite is independent. At the first weight where expected derivative composites become dependent, an equally large additional space of physical states could compensate in the total character. This is a logical gap in character-only reasoning, not an exhibited physical counterexample. Calling the possible compensating states boson–fermion cancellations would be incorrect here.

## Tensor-branch obstruction

A promising sufficient condition is a differential-symbol map to polynomials on Cartan jets sending the symbols of $w_i$ to the invariant Casimir polynomials. On the regular Cartan locus the Chevalley Jacobian is invertible; its successive jet extensions have block-triangular Jacobian, proving algebraic independence of the Casimir jets. Such a map would therefore provide the missing PBW lower bound without needing to be injective on the entire physical cohomology.

The physical existence of the map is not automatic. The fixed $\mathbb Q_\chi$ includes a conformal supercharge, while a generic tensor-branch vacuum breaks conformal and R symmetry. An ordinary restriction or low-energy RG map consequently need not descend through $\mathbb Q_\chi$-exact expressions. Even a conformal map to free tensors would need to explain the background-charge improvement: the ultraviolet charge is $r+4h^\vee\dim\mathfrak g$, whereas the free tensor charge is $r$. One must construct a preserved twisted supercharge, identify harmonic representatives before restriction, or establish a compatible filtration theorem. Merely evaluating the half-BPS ring on tensor-branch vevs does not supply this additional structure.

## Next step

The most focused physical target is an exact operation on local operators that produces the differential-symbol map or an actual $\mathcal W$ embedding. A full derivation of protected half-BPS correlators could also construct the embedding, provided reconstruction controls the physical null space and the adjoint on the generated subalgebra. For exceptional type, an all-degree derivation of the special elliptic-genus identities remains an additional independent spectral target.

The subsequent [Poincaré tensor map](poincare-tensor-map.md) bypasses the conformal-supercharge obstruction with a preserved Poincaré charge, and [the special-mass index argument](exceptional-index-identity.md) reduces the exceptional identity to a regulated supersymmetric pairing or pole cancellation. The low-rank conditional identification now extends to [A3](rank-three-closure.md), using only the indicated Casimir-product independence in addition to the exact character and mathematical W4 input.
