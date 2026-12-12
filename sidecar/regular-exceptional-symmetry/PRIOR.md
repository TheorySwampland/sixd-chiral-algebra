# 文献与版本核对 · Literature and version record

核对日期为 2026 年 12 月 12 日 UTC。本文比较的是同一物理上同调上的正则表示。判断是否覆盖它，须同时保留实际相互作用理论、指定超荷与嵌入、物理宇称、代数直和、真空以及逐向量光滑性。检索没有发现覆盖这些条件的独立发表证明。这个判断只限于以下版本与公开检索范围，不构成优先权声明。

The comparison concerns a regular representation on the actual interacting cohomology with the specified charge, embedding, physical parity, algebraic state space, vacuum and vectorwise smoothness. The material examined on 12 December 2026 UTC did not supply a separate published proof with all of these features. The scope of a search cannot establish priority.

## 题面 · Question

* Theoretical Physics Research Atlas, Problem 92, *Exceptional symmetry on exact six-dimensional holomorphic cohomology*, clarified 22 October 2026. The checked revision was `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The entry `research/problems/92-sixd-exceptional-cohomology-symmetry.md` had Git blob `9c2d169059e1b130880148bb6e93362c416ecc0d`. The accompanying admission audit calls the open status uncertain. The paper states all data needed for the argument and requires no access to the Atlas.
* 与早期题面 `8de03b0e1cfa5d3eea3c967a032385b5aec6e49d` 的输入副本逐字比对，恢复在副本中展开的相对链接后文本相同。问题是存在性。它不包括完整量子流作用、穿孔模、指标计算、二维代数鉴定或所有可能延拓的唯一性。

## 同址改稿 · Two manuscripts at one URL

I. Saberi and B. R. Williams, *Exceptional symmetry in six-dimensional superconformal quantum field theory*. The [author’s link](https://brianrwilliams.github.io/papers-for-website/e36.pdf) is mutable. The bibliography links directly to the following two Git objects. The September file agrees byte for byte with the earlier reference copy. The November file agreed with the live link on the date above.

| 版本 / Edition | 固定文件 / Pinned PDF | SHA-256 |
| --- | --- | --- |
| 2026-09-02 · 79 pp. | [0f1e4b2c3914](https://raw.githubusercontent.com/brianrwilliams/brianrwilliams.github.io/0f1e4b2c391490fb1874d556ab96115af24214e0/papers-for-website/e36.pdf) | `0e783d22a92b7fc2fa12319b56b98a7885e5a1860e5533ddb62c617befa08f1a` |
| 2026-11-25 · 68 pp. | [acdc2ed02fb4](https://raw.githubusercontent.com/brianrwilliams/brianrwilliams.github.io/acdc2ed02fb4612773cf7c7aac835a5ecd274414/papers-for-website/e36.pdf) | `6cdaf072b80b65295dbf10d460c46325f00b2aaa3edf69108df73823e6d33312` |

| 项目 / Item | 九月 / September | 十一月 / November |
| --- | --- | --- |
| One-input even and odd currents | (4.21), (4.33) | (4.20), (4.32) |
| Mixed and odd identities | (4.38), (4.46) | (4.37), (4.45) |
| Free classical current | Theorem 4.10 | Theorem 4.10 |
| Free quantum current | p. 43, Proposition 5.5, (5.17)–(5.18) | p. 37, Proposition 5.5, (5.15)–(5.16) |
| Quartic current anomaly and higher extension | pp. 43–44, (5.20)–(5.22) | p. 37, (5.18)–(5.20) |
| Punctured modes | p. 47, after (5.43) and (5.44) | p. 40, §5.4, unnumbered |

旧版在式 (5.43) 后断言中心余循环在所谓非负缩放模上消失。新版该节保留穿孔模、多项式截面和原点完备化的关系，删去这句话和旧式 (5.44) 的态空间构造。删改本身没有判定断言真假。本文第 3 节和第 8 节按通常 Euler 权计算，常向量场为 $-1$，常奇一形式为 $-1/2$。两者都是 Taylor 正则模。

The paper separates three questions. First, the given operators obey strict brackets by the sphere identity and reconstruction. Second, ordinary scalar two-cocycles split on regular polynomials and continuous formal modes by Lemma 8.2. Third, for the indicated current summand the [Faonte–Hennion–Kapranov residue](https://arxiv.org/abs/1701.01368v3), (1.5.5) and Theorem 3.2.1, selects bidegree $(3,2)$. Four regular holomorphic arguments yield $(3,0)$. This calculation does not trivialize an arbitrary punctured or local anomaly. The free quantum map, its anomaly calculation and localization to a curve are credited to their authors.

## 学术范围 · Scholarly comparison

* [Raghavendran–Williams, v1](https://arxiv.org/abs/2210.07910v1), §3.2.1, specifies the projective and skew-linear embedding. The supergravity representation and holographic proposal do not identify the exact modules of every interacting theory. [Hahner–Raghavendran–Saberi–Williams, v2](https://arxiv.org/abs/2410.08176v2), §6.4.2, identifies the twisted local symmetry algebra. An abstract algebra alone gives no operators on a prescribed physical space.
* [Chen et al., v1](https://arxiv.org/abs/2601.17114v1), (24)–(26), fixes the minimal charge convention. [Bhattacharya et al., v2](https://arxiv.org/abs/0801.1435v2), (3.13)–(3.14), uses the opposite sign for the third angular Cartan. [Kac–Rudakov II, v1](https://arxiv.org/abs/math-ph/0012050v1), §1, gives the five-variable algebra and includes an instance of the transverse odd bracket in (1.5). We do not claim a new presentation or classification of the algebra.
* [Córdova–Dumitrescu–Intriligator, v1](https://arxiv.org/abs/1612.00809v1), (5.132), [Buican–Hayling–Papageorgakis, v4](https://arxiv.org/abs/1606.00810v4), §5.8.3, and [Drukker–Probst–Trépanier, v1](https://arxiv.org/abs/2009.10732v1), §3.1, give the stress multiplet data. The latter displays both the current and the gradient in (3.5)–(3.7). Our normalization uses the ordinary total-current Ward identity and a projection in that multiplet. It does not require a numerical ratio taken from a defect correlation function.
* [Beem–Lemos–Rastelli–van Rees, v1](https://arxiv.org/abs/1507.05637v1), §§2.3–2.4, provides a useful comparison for the older three-point and channel argument. The present proof avoids a full self-OPE classification, including the need to exclude a higher-spin tower. [Pappadopulo et al., v3](https://arxiv.org/abs/1208.6449v3), §§3–4, motivates the radial norm estimates. The precise sewing and Ward properties for the spinning fields in this paper are physical inputs.
* [Secondary products](https://arxiv.org/abs/1809.00009v1), [holomorphic currents in four dimensions](https://arxiv.org/abs/2311.04304v2) and [the four-dimensional binary identity](https://arxiv.org/abs/2509.16737v1), Appendix C, (C.10), explain the background of descent. The proof here uses the even two-step descent in complex dimension three, a separated eleven-chain and a spectator of arbitrary parity.
* [Beem–Rastelli–van Rees, v2](https://arxiv.org/abs/1404.1079v2), §4.1, derives transverse neutrality for type A using an index. The current argument supplies explicit primitives under the stated hypotheses. It uses no classification by Schur characters, so the character discrepancy in [Buican et al.](https://arxiv.org/abs/1606.00810v4) is immaterial here. Their (5.14) and (5.21) use $\chi_{c_1+1}$ where (D.10) uses $\chi_{c_1}$. The highest component in [Beem et al., Appendix D, item i](https://arxiv.org/abs/1404.1079v2) has transverse Dynkin label $c_1$, consistent with (D.10). The charge dictionary and the joint kernel are displayed in Section 9.
* [Okazaki, v1](https://arxiv.org/abs/2612.01663v1) proposes index formulas including a D-type extension. [Bullimore–Mouland, v1](https://arxiv.org/abs/2612.04211v1) proposes an index for coincident M5-branes and proves stated special cases and limits. Neither supplies the required operators on each ADE cohomology. The present result does not determine the character. The recent thesis of [Woolley, v1](https://arxiv.org/abs/2612.00104v1), §§4.3–4.4, reduces selected correlators to a chiral plane and discusses a conjectural $W$-algebra identification. This is a different question from constructing all regular modes on minimal-supercharge cohomology. The [INSPIRE citations to the holographic proposal](https://inspirehep.net/literature/2165680) and [to the local algebra](https://inspirehep.net/literature/2839009) were also checked by title and abstract.

已核对上述条目的 arXiv 版本历史、两份作者手稿与相关勘误线索。未发现改变本文所用输入的另行勘误。未把未检得勘误当作对任何物理假设的证明。

## 查重范围 · Public catalogue check

| 资源 / Resource | 检索边界 / Scope |
| --- | --- |
| [OpenAI manuscript map](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) and [formalization index](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml) | `231fff3d`, 736 manuscripts in 376 families. Titles, summaries and formalization entries. |
| [Anthropic formal-math](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) | `6bb031d7`, six listed projects. The [spinless modular bootstrap](https://hexagonmath.org/2611.00174v1) and [weak-coupling Hawking–Page analysis](https://hexagonmath.org/2611.00175v1) concern different observables. |
| [DeepMind formal-papers](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md) and [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/README.md) | `6fbdced1` and `0647711a`. The [public catalogue](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json) contained 24,807 records. The [superconformal character match](https://arxiv.org/abs/2301.04028v2) concerns $N=4$ modules. |
| [Hexagon](https://hexagonmath.org/api/v1/works) | 34 pages, 3,335 distinct identifiers during 04:14–04:16 UTC. A front-page update at 04:56 UTC added six new identifiers, all checked separately. Search over titles, abstracts, comments and available arXiv metadata. The [Ramond twisted Zhu analysis](https://hexagonmath.org/2612.00585v1) uses four-dimensional theories. |
| [Palomar](https://data.palomar-registry.org/api/v1/results) | Supplemental update only. First 25 entries of revision 2520, including the newest entries at that snapshot. No claim of a full scan at this revision. |

The DeepMind catalogue had SHA-256 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`. Catalogue terms included spelling and punctuation variants of $E(3|6)$, $\mathfrak{osp}(6|2)$, exceptional symmetry, holomorphic twist or cohomology, superconformal, six-dimensional $(2,0)$, Schur index, M5-brane, chiral algebra and the principal arXiv identifiers. The comparison concerns public descriptions and selected papers. It did not involve compiling or replaying a proof library. An unindexed, unpublished or differently named result can escape these checks.
