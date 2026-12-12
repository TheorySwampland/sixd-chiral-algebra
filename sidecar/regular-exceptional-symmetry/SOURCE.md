# 结论对照 · Proof map

**论文定理 1.1 是对每个满足第 2 节输入的相互作用单 ADE 理论的条件定理。** 量词指向该理论自己的物理上同调。未把候选复形、自由空间、超迹或无穷能层的直积代入。未构造各 ADE 量子场论，也未从更少的公理逐一建立其全部物理输入。

**Theorem 1.1 is conditional for every interacting simple ADE theory satisfying the inputs in Section 2.** The construction acts on that theory's physical cohomology. No candidate complex, free state space, supertrace or product completion replaces it. Neither construction of the underlying theories nor a derivation of their physical inputs from more primitive axioms is claimed.

## 逻辑依赖 · Dependency

* [第 2 节](tex/radial.tex)固定态空间、原超共形 Ward 恒等式、有限范数径向缝合和标准应力多重态。这里的输入三只要求总 $R$ 流的普通通量定标。它不预设下降积分是这个流的荷。
* [第 3 节](tex/algebra.tex)重述标准正则代数。引理 3.2 由五变量实现核算括号和滤过。式 (3.7)–(3.8) 固定射影嵌入。文献中的半倍基向量在论文中写为 $s_j/2$。
* [定理 4.1](tex/reconstruction.tex)是独立的代数结果。仅给平移、常数超荷、常数 $\mathfrak{sl}_2$、一个多项式流和一级短化。先证常数奇元的协变性，加入式 (1.4) 后才断言所有括号闭合。
* [引理 5.2–5.3](tex/sphere.tex)给出双下降、径向极限与平移协变性。[引理 6.1](tex/ward.tex)把半通量和梯度补成完整物理荷，式 (6.6) 给短化。引理 6.2 识别物理特殊超荷。至此已能识别所有线性向量场。
* [引理 7.1–7.2](tex/collision.tex)证明带任意旁观态的交换式。两流内留数的旋转权 $-|\gamma|$ 排除全部正阶项，留下式 (1.4)。结合定理 4.1 得到多项式表示。
* [引理 8.1 与定理 1.1 的证明](tex/taylor.tex)给出逐向量的形式延拓、指定残余限制和真空湮灭。双输入核对须截到 Euler 权 $d+1$，在单个向量上求值只需到 $d$。唯一性限于已固定的多项式作用。
* [引理 8.2 与式 (8.4)](tex/taylor.tex)分别处理普通标量二余循环分裂和已知四次流余循环在正则输入上的限制。这两项提供独立复核。给定表示的严格闭合已由算符恒等式证明。
* [定理 9.1](tex/schur.tex)给出横向单态选择律。式 (9.3) 只需 (4.5) 及特殊超荷的识别，可独立于第 7 节。引理 9.2 计算常数奇元的伴随上同调，作用到 Schur 空间时使用完整表示。未推导 $W$ 代数等同。

The purely algebraic reconstruction in Section 4 uses a current, its covariance and one shortening relation. Section 6 establishes the physical normalization and the skew-linear modes. Only Section 7 uses a double integral to prove the current commutator with an arbitrary spectator. Section 8 proves automatic continuity and treats the distinct central questions. The transverse singlet implication in Section 9 needs only the single-sphere part, whereas the action of regular vector fields on a line uses the full representation.

## 既有论证与复核 · Earlier argument and revision

下表用固定研究稿 `ba5abeafa97e73d44df94899c013d0d6796f4dd6` 的短文件名及 Git 对象前缀定位。它们仅供有原稿的审阅者对照。每一步证明均在论文内，独立阅读和构建均不需要原仓库。版本与文献归属另见 [PRIOR.md](PRIOR.md)。

The earlier working manuscript is identified by revision and file object below. Those objects are provenance markers for readers with the earlier draft. They are not build or proof dependencies. Every argument used here is stated in the article or attributed to a fixed reference.

| 原稿 / Earlier file | Git blob | 复用、改动及限度 / Disposition |
| --- | --- | --- |
| `output/report.md` | `f1c3d60e931c` | 保留全类型、同一态空间、只问表示的目标。原稿的肯定判断改为明确列出三项物理输入的定理 1.1。 |
| `work/topology-reduction.md`, lines 11–96 | `b8472cf39a6a` | 直接沿用 Weyl 正性、逐权延拓、形式尾部可逆性与真空证明，补上嵌入中的 $D$ 和滤过微分估计。 |
| `work/stress-mode-route.md`, lines 11–139 | `9847c9db525f` | 沿用球面双下降与三点围道。明确形式符号与定向，用式 (5.4) 的强极限和式 (7.4) 的外态 Ward 转移补足有限能量问题。只需两个偶流。 |
| `work/stress-ope-closure.md`, lines 19–86 | `3c7068797259` | 复用次数公式。原稿考察全部应力流自乘积，本文只需标量对。以旋转权排除正阶项，免用高自旋缺席和三点系数转移。 |
| `work/stress-current-identification.md`, lines 135–181 | `a6ecd38e83f1` | 量子因子化映射与物理下降的逐场相容性，以及跨理论的残余 Ward 认同，不能仅由自由实现得出。第 4、6、7 节改由物理流构造。原第 171 行的中心引文不作前提。 |
| `work/algebra-extension.md` and `work/spectral-route.md` | `baf1a2436ea7`, `f089337fccfd` | 保留常数奇元与额外线性奇元给出横向算符的思路和荷字典。第 9 节直接给原像。未采用由谱分类反推可延拓性的逆命题，也不声称核准原稿全部旁支。 |

## 核验层次 · Verification status

| 项目 / Item | 状态 / Status |
| --- | --- |
| Mathematical arguments | 双语纸面证明，物理输入见第 2 节。Conventional proof under explicit hypotheses, awaiting scholarly review. |
| [整数系数复核](check.py) | 检查 95,040 个有序喷射三元组、108 个指定嵌入的奇配对和 3 个横向原像。另检验 8 个一维提升、64 个配对及 1 个射影原像。它只检查所编码的代数公式。 |
| Lean formalization | 无。No Lean theorem for these claims is supplied. |
| Lean compilation | 无。No Lean build or replay was performed. |
| Comparator acceptance | 无。No accepted statement or proof is claimed. The problem record marks formalization as `Blocked`. Its recorded review concerns that assessment. |

The two article editions share 76 labels, including 51 numbered equations, and 20 bibliography entries. The source checker also pairs 197 bilingual passages by inline math and references. The four XeLaTeX masters were built both with the local theorem package and, in a separate source tree without user configuration, with standard `amsthm`. Both builds gave 15 and 16 pages for the Chinese and English articles and two pages per note. No missing characters, overfull boxes, unresolved references or missing citations occurred in the final logs. Font substitution and line breaking can change with the TeX installation. The distributed hashes refer to the first build.

The integer check uses twice the bracket to avoid division. A nested bracket has total differential order at most two in the three coefficients. At a point the monomials through total degree two in the nine input coordinates give $1+9+45=55$ ordered jet choices. With twelve generator types this gives $55\cdot12^3=95{,}040$. Translation to the origin explains this particular test set. The script does not model spherical integration, positivity or the interacting state space. Section 3 contains the separate mathematical proof.

对应的题面记录快照为 `e9f369ec3c7d63978e6af2a16a0481c44c794d27`，条目 `0092-sixd-exceptional-cohomology-symmetry`，状态日期 2026-11-26。缺少逐个物理态空间、指定残余作用及正则超代数的联合形式化。既有的评审通过标记针对阻塞原因。无本题编译证明或 Comparator 通过记录可映射。
