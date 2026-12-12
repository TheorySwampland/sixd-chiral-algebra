# 结论对照 · Proof map

**审阅对象为第 92 题的表示存在性证明。** 按通常幺正局域超共形场论理解题设的每个相互作用单 ADE 型理论。[定理 1.1](tex/paper.tex) 在其实际局域算符上同调上给出指定的正则延拓。这里用到现有理论的物理性质，未从纯代数公理构造这些理论。公开文献、题面版本及归属见 [PRIOR.md](PRIOR.md)。

**This is a proposed proof of the representation statement in Problem 92.** The physical setting is the given interacting theory of each simple ADE type in the usual sense of a unitary local superconformal field theory. Its own algebraic space of local states, modulo physical nulls and including descendants, supplies all endpoints. The construction neither replaces this space with a candidate complex nor builds the underlying theories.

## 论证 · Argument

| 位置 / Location | 使用的事实与所得结论 / Input and conclusion |
| --- | --- |
| [§1](tex/paper.tex), (1.1)–(1.4) | 原空间、真空、固定嵌入和逐向量截断。The finite Taylor bound is $m>1+d_{\max}(v)$, with $D=(3H+J_1+J_2+J_3)/4$. |
| [§2](tex/radial.tex), Lemma 2.1 | 紧致权格、正性和普通径向伴随给出代数调和代表。Weyl bounds give local finiteness on individual vectors, even with infinite multiplicities. The residual algebra is represented by charges commuting with $Q$ and its adjoint in the graded sense. |
| [§3](tex/algebra.tex), (3.4), (3.7)–(3.10) | 五变量实现固定括号、半密度和射影嵌入。The half-normalized skew form in the cited basis corresponds to $s_j/2$. Linear odd modes together with the residual subalgebra generate every polynomial mode. |
| [§4](tex/descent.tex), Theorem 4.1 | 正定 Hermitian 配对第一槽反线性、偶奇正交。仅在单个循环子模的有限维次数片取正交补。PBW identifies the restriction of (4.6) with residual induction. The formula for the surjection (4.7) applies to the negative-word PBW description. |
| [§4](tex/descent.tex), (4.2), (4.8)–(4.9) | 对常数奇元按字长归纳，证明新生成元保持全部关系。The retained pairing tests the degree difference $-1/2$ within one $L(d)$. For a relation $m$ take $l=\pi(ym)$ in (4.9). Positivity kills the image without a Riesz assumption for arbitrary functionals. Conversely, parity orthogonality makes the pairing supplied by an extension odd. |
| [§5](tex/matrix.tex), Lemmas 5.1–5.2 | 在完整局域态域上施行三点 Ward 恒等式，投影前不限制端点。The adjoint Casimir is four. The total flux survives the projection and the only admissible bottom has $h=4$, scalar spin and $R$ type $\mathbf{14}$. |
| [§6](tex/ward.tex), Lemmas 6.1–6.2 | 由低层分支和非零范数确定对应标量。梯度补全另一半通量。The sphere integral is a number for each pair of harmonic endpoints. Its normalization uses (6.3), (6.8) and (6.9), including the orientation of the complex volume form. |
| [§7](tex/mixed.tex), Lemmas 7.1–7.2 | 特殊超荷确定反对称部分，再用常数奇荷与取迹得到全部混合括号。Equation (7.4) is exactly (4.2) for a basis of the linear odd modes. The only operators applied to the forms are original charges. |
| [§8](tex/taylor.tex), Lemma 8.1 and proof of Theorem 1.1 | 取稳定商，逐元恢复指定残余作用，并证明真空湮灭。The $H$ and $D$ shifts agree. Truncate at weight $d$ on one input and $d+1$ on two. Uniqueness concerns extension of a fixed polynomial action only. |
| [§8](tex/taylor.tex), Lemma 8.2 and (8.4) | 严格闭合来自商模。Ordinary scalar two-cocycles split on the polynomial algebra and, for continuous cochains, on its completion. The separate residue calculation concerns only the indicated higher current cocycle on regular arguments. |
| [§9](tex/schur.tex), Theorem 9.1 and Lemma 9.2 | 横向单态可由 (7.4) 直接得出，亦有 (9.3) 的三个显式原像。The line action uses the full representation. No vertex algebra identification, multiplicity formula or Laurent extension follows here. |
| [Appendix A](tex/translation.tex), (A.1)–(A.2) | 平移通量可以替代总 $R$ 流通量。Apply the superconformal projection, act twice by special supercharges, then take the ordinary conformal projection. Simultaneous rotation averaging on the endpoints reduces the remaining derivative integrals to fluxes of conserved vectors. |

**物理输入。** 题设的通常含义包括态算符对应、非负能量的径向幺正性、紧致旋转与 $R$ 对称、原超共形荷在分离点的分次 Ward 恒等式及物理流的通常定标。它们用在 (2.1)、(2.8)、(5.4)、(5.5)，其中 (5.5) 可由 (A.1) 替代。一个抽象残余模本身没有这些局域场数据。正向证明不以例外 Ward 恒等式或标准应力多重态的全表为输入。

**Scope of the action.** Once the mixed identity is known, the induced quotient supplies operators satisfying all brackets. No product of two integrated insertions is needed. The action need not reproduce matrix elements of the original stress multiplet between distinct $L(d)$, and no OPE-compatible realization is asserted. Neither four-point sewing nor a completeness or density assertion for multi-insertion states enters the proof.

## 版本 · Provenance

以下提交与文件对象只供原稿持有人对照，不是构建依赖。The identifiers below distinguish the arguments of the successive drafts. The paper can be read without access to any of them.

* 初稿 `ba5abeafa97e73d44df94899c013d0d6796f4dd6` 的 `output/report.md`（`f1c3d60e931c`）给出原主张。复用 `topology-reduction.md`（`b8472cf39a6a`）的正性与尾部估计、`algebra-extension.md`（`baf1a2436ea7`）的诱导问题、`spectral-route.md`（`f089337fccfd`）的荷字典。不依赖 `stress-mode-route.md`、`stress-ope-closure.md`、`stress-current-identification.md` 中的中间态展开、自乘积闭合或由自由映射转移物理荷的步骤。
* 此前审阅稿 `cc9f50773060efcb7ea2f7845cab4495b26e9ac3` 的 `algebra.tex`、`sphere.tex`、`ward.tex`、`reconstruction.tex` 提供五维实现、二次下降、梯度补全、特殊超荷和混合括号的计算。保留 `taylor.tex` 的形式拓扑与中心分裂及 `schur.tex` 的横向原像。旧 `collision.tex` 的双球面交换式未收入本稿。若另问该交换式，需要独立处理四点核、分隔球面的缝合和能量本征态与局域态的识别。
* 三点证明早稿 `b24b0b9329996cf7335184552fd962e20d4dad86`，`proof.md` 对象 `804e26ef6acf`。两份内部数学核对涉及这个版本的物理输入与代数下降。查验的三点末节和代数核对全文的 SHA-256 前缀分别为 `b273f6ce9bf9`、`d0612985b539`。已明写宇称正交、权格来源及 PBW 满射的定义域。这两份核对不涵盖后来新增的两种 Casimir 投影，也不代表外部评审或验收。
* 本次合稿采用修订稿 `710b438e623821e43bd60d15877a402554704d20`。`proof.md`（`30491de8b602`）§§1–3 对应本文 §§2–4，§4 对应 §5，§§5–6 对应 §§6–7，§7 对应 §8。`translation.md`（`e03908a07cd4`）对应附录 A。版本与归属另对照 `source.md`（`9f5da5f34c5d`）。`sewing.md` 中的加强论证不作本文前提。

The three-point argument in the last revision supplies the quotient criterion, the superconformal selection and the alternate translation-flux derivation. The earlier article supplies the field descent, the skew and mixed computations, the topology and the applications. The current text works through all retained steps, including the vector normalization and the tests of the physical kernel. The two earlier checks concerned the initial three-point draft only. No priority or external review claim is made.

## 核验 · Verification

| 项目 / Item | 范围 / Scope |
| --- | --- |
| [check.py](check.py) | 95,040 个有序喷射三元组，108 个指定嵌入的奇配对，3 个横向原像，8 个一维提升、64 个括号和 1 个射影原像。Exact integer bracket checks. |
| [ward.py](ward.py) | 70 个伴随基向量、10 个 $R$ 生成元、792 组受界候选权、普通共形筛选、体积与 3 个收缩。The rational linear system has 360 rows, rank 108. Every solved mixed bracket agrees with (7.4), including the current coefficient $-1/2$. |
| Lean formalization | 本稿的数学结论均未作 Lean 形式化。No Lean theorem for these claims is supplied. |
| Lean compilation | 未编译、未重放。No compiled Lean proof is claimed. |
| Comparator acceptance | 无。No accepted proof. The recorded review concerns a blocked formalization assessment. |

整数检查采用两倍括号。嵌套括号对三个系数的总微分阶不超过二，所以在一点只需九个变量中总次数至多二的 $1+9+45=55$ 组单项式。十二种生成元给出 $55\cdot12^3=95{,}040$。`ward.py` 中的矩阵、权与线性系统沿用上述修订稿 `check.py`（`fe47fcffe839`），另加高斯整数上的外积定向检验。脚本均不模拟物理态空间、Ward 恒等式的物理有效性或诱导模下降。

The record for Problem 92 at revision `6075d18f74b1de0a0e95d4037415c7732f467233` has status object `6f7b6c76ddf3`, dated 26 November 2026, and review object `1637e59afdfd`. The missing joint formalization includes the exact physical cohomology, its residual action, the regular exceptional bracket, filtration and embedding. Its `Blocked` status and review of that assessment do not certify a statement or proof.

[verify.py](verify.py) checks 243 language pairs for matching inline mathematics and references. The two paper editions have 90 matching labels, including 63 equations, and 22 cited bibliography entries. The four XeLaTeX masters were built with the local theorem package and separately with standard `amsthm`, no user configuration and an empty user TeX tree. Both builds gave 19 pages in Chinese, 21 in English and two pages per note. Final checks found no missing glyphs, overfull or underfull boxes, unresolved references, uncited entries or missing citations. The [review hashes](output/pdf/SHA256SUMS) identify the first build. Pagination and binary hashes can vary between installations.
