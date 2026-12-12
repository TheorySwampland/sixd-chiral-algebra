# 六维全纯上同调上的正则例外对称性

**Regular exceptional symmetry on six-dimensional holomorphic cohomology**

| 阅读入口 / Document | 中文 | English |
| --- | --- | --- |
| 论文全文与参考文献 / Article and bibliography | [PDF · 15 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 16 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| 重要性说明 / Significance | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

**范围。** 定理 1.1 在第 2 节明确的物理输入下，对每个相互作用单 ADE 理论构造同一物理上同调上的光滑正则 $E(3\vert6)$ 表示。输入是幺正径向量子化与态算符对应、分离点 Ward 恒等式与有限范数缝合、包含总 $R$ 流的标准应力多重态。它不假定相互作用例外流，不构造各个理论或鉴定其手征代数。定理 9.1 给出横向单态选择律。这是待审阅的条件证明，没有 Lean 形式化或 Comparator 验收。

**Scope.** Theorem 1.1 constructs the smooth regular $E(3\vert6)$ action for each simple interacting ADE theory under the inputs of Section 2. These are unitary radial quantization and the state-operator correspondence, separated Ward identities and finite-norm sewing, and the standard stress multiplet containing the total $R$ current. The action is on the actual physical cohomology. No interacting exceptional current map is assumed. The paper does not construct the theories or identify their chiral algebras. Theorem 9.1 gives a transverse singlet selection rule. This is a conditional proof for review, without Lean formalization or Comparator acceptance.

## 核对入口 · Reading guide

* [结论对照 / Proof map](SOURCE.md) records the dependency of each conclusion, which earlier arguments survive, which steps have been replaced, and the exact verification status.
* [固定版本与查重 / Literature record](PRIOR.md) identifies two dated versions at one author URL, their hashes, the specific change in Section 5.4 and the scope of the literature search.
* [使用与归属 / Notice](NOTICE.md) gives the review and distribution boundary, font attribution and the applicable font terms.
* 两版正文共用[文章结构](tex/paper.tex)、[数学记号](tex/notation.tex)和[参考文献](tex/reference.tex)。从[定理 4.1](tex/reconstruction.tex)读代数重建，从[引理 6.1](tex/ward.tex)读物理荷归一化，从[引理 7.1](tex/collision.tex)读带任意第三态的交换式。中心项见[第 8 节](tex/taylor.tex)，横向原像见[式 (9.3)](tex/schur.tex)。
* The two articles share section, theorem and equation numbers. Their page breaks differ. The [significance text](tex/significance.tex) is independent of the article.

## 独立复现 · Standalone reproduction

保留本目录的相对布局即可。无需父目录、版本库历史、外部论文文件或网络连接。已有 PDF 的摘要和双语行内公式、引文对应关系可用第一个命令核对。第二个命令只检验所编码的代数恒等式。两者只需 Python 3.9 或较新版本和标准库。已装 Python 时也可用 `python3 -B` 代替 `uv run --no-project python -B`。

Keep the relative directory layout. No parent checkout, Git history, external paper or network service is needed. These commands check file integrity and bilingual math and reference pairs, then run the separate integer coefficient checks. They need only Python 3.9 or later with its standard library.

```sh
uv run --no-project python -B verify.py
uv run --no-project python -B check.py
```

排版使用 XeLaTeX 与 latexmk。参考构建采用 TeX Live 2025、STIX Two Text 和 Math、Libertinus Sans、Inconsolata 及 Fandol。中文所需的 [Fandol 0.3](https://ctan.org/pkg/fandol) 可由 TeX Live 2025 提供。若使用其他发行版，先确认这些 OpenType 字体在 TeX 的检索路径内。定理环境优先调用 `yurie-thm`，未安装时由[样式文件](tex/style.tex)提供标准 `amsthm` 分支。无需 BibTeX、Biber 或 shell escape。

The reference build uses XeLaTeX and latexmk from TeX Live 2025 with the fonts listed in [NOTICE.md](NOTICE.md). The article also builds with the standard `amsthm` branch when the optional theorem package is absent. The bibliography is typeset directly. The following commands use standard latexmk without a user configuration. Each invocation builds one document. From this directory, run in a POSIX shell.

```sh
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
(
    cd tex
    for name in paper-en paper-zh significance-en significance-zh
    do
        latexmk -norc -xelatex -outdir=.aux -interaction=nonstopmode -halt-on-error "$name.tex" || exit 1
    done
)
uv run --no-project python -B verify.py --compiled
```

最后一条命令还使用 Poppler 的 `pdfinfo`、`pdffonts` 和 `pdftotext`，检查新构建的日志、嵌入字体、页数、双语编号与外链。带有引擎标记识别、自动切换源目录及 `.aux` 输出约定的 latexmk 也可直接对单一入口运行，例如 `latexmk tex/paper-en.tex`。构建产物留在 `tex/.aux/`，不会覆盖审阅版。

The optional `--compiled` check needs Poppler. It inspects the build logs, embedded fonts, page counts, bilingual numbering and links. Rebuilds stay under `tex/.aux/` and leave the review PDFs intact. Pagination and binary hashes may vary with the font or package versions. The [source manifest](SHA256SUMS) and [PDF manifest](output/pdf/SHA256SUMS) identify the distributed files. Auxiliary files and logs can contain environment information and are outside the review set.
