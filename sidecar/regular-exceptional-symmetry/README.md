# 六维全纯上同调上的正则例外对称性

**Regular exceptional symmetry on six-dimensional holomorphic cohomology**

《理论物理研究图谱》第 92 题，2026 年 10 月 22 日澄清版，修订号 `a722fedb9ed2`。匿名审阅稿。本文提出表示存在性的证明，尚无外部审定或形式验收。

Theoretical Physics Research Atlas, Problem 92, clarification of 22 October 2026, revision `a722fedb9ed2`. This anonymous manuscript proposes a proof at the level of representations. It has no external endorsement or formal acceptance.

| 文献 / Document | 中文 | English |
| --- | --- | --- |
| 论文全文与参考文献 / Article and bibliography | [PDF · 19 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 21 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| 重要性说明 / Significance | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

## 结论 · Result

在题设通常的幺正局域超共形场论含义下，定理 1.1 对每个相互作用单 ADE 型的物理局域算符上同调构造光滑正则 $E(3\vert6)$ 作用，保留宇称、指定残余作用和真空。原有超共形荷的三点 Ward 恒等式与总 $R$ 流通量给出数值配对。定理 4.1 用这些配对检验诱导模中的物理关系，在原空间上得到算符。证明不要求四点缝合、能层有限重数或已知的例外流作用。定理 9.1 给出 Schur 态的横向单态选择律。

For each interacting simple ADE theory in the usual sense of a unitary local superconformal field theory, Theorem 1.1 constructs a smooth regular $E(3\vert6)$ action on its physical local-operator cohomology, with the prescribed restriction, physical parity and vacuum. Separated three-point Ward identities for the original charges and the flux of the total $R$ current give scalar pairings. Theorem 4.1 uses these to test the physical relations in an induced module, producing operators on the original space without four-point sewing or finite energy multiplicities. Theorem 9.1 gives the transverse singlet rule for Schur states.

## 核对入口 · Reading guide

* [结论对照 / Proof map](SOURCE.md) records the physical input, algebraic implications, provenance and verification status. The article contains the full statement and arguments. No private reference is required.
* [固定版本与查重 / Literature record](PRIOR.md) identifies the two dated Saberi–Williams manuscripts, the change concerning the central cocycle, and the scope of the public literature search.
* [使用与归属 / Notice](NOTICE.md) gives the review and distribution boundary, font attribution and applicable terms.
* [第 4 节](tex/descent.tex)的式 (4.9) 是关系核稳定的关键。[第 5 节](tex/matrix.tex)在完整局域态域投影总流，[第 6 节](tex/ward.tex)补全通量，[第 7 节](tex/mixed.tex)推出式 (7.4) 的混合括号。[第 8 节](tex/taylor.tex)完成形式延拓并处理中心项。[第 9 节](tex/schur.tex)给出横向原像。[附录 A](tex/translation.tex)可用通常的平移通量取代总 $R$ 流通量输入。

## 单语入口 · Language selection

四个入口分别编译成四份单语 PDF。中文入口设置 `\Chinesetrue`，英文入口设置 `\Chinesefalse`，均在载入 [style.tex](tex/style.tex) 前完成。`\ifChinese` 控制字体和标题，`\lang{中文}{English}` 只取相应的一个参数。论文入口载入 [paper.tex](tex/paper.tex)，说明入口载入 [significance.tex](tex/significance.tex)。同一篇的两版共用公式与编号。参考文献题名保留原文。

Each master in the table produces one monolingual document. Its `\ifChinese` flag selects fonts and headings. The shared `\lang` macro selects its first argument for Chinese and its second for English. The article and significance note are separate documents. No parallel text is printed.

## 独立复现 · Standalone reproduction

保留本目录的相对布局即可。无需父目录、版本库历史、外部论文文件或网络连接。第一条命令核对文件摘要、语言开关、行内公式与引文。后两条分别检验正则括号及三点证明中的有限维代数计算。只需 Python 3.9 或较新版本和标准库。已装 Python 时也可用 `python3 -B` 代替 `uv run --no-project python -B`。

Keep the relative directory layout. No parent checkout, Git history, external paper or network service is needed. These commands check file integrity and bilingual math and reference pairs, then run the independent exact arithmetic checks. They need only Python 3.9 or later with its standard library.

```sh
uv run --no-project python -B verify.py
uv run --no-project python -B check.py
uv run --no-project python -B ward.py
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
uv run --no-project python -B verify.py --pdf --compiled
```

最后一条命令还使用 Poppler 的 `pdfinfo`、`pdffonts` 和 `pdftotext`，检查所附 PDF 和重编 PDF 的元数据、单语正文、嵌入字体、页数与外链，并核对编译日志、编号和引文。带有引擎标记识别、自动切换源目录及 `.aux` 输出约定的 latexmk 也可直接对单一入口运行，例如 `latexmk tex/paper-en.tex`。构建产物留在 `tex/.aux/`，不会覆盖审阅版。

The optional `--pdf` and `--compiled` checks use Poppler to inspect the distributed and rebuilt PDFs respectively. They check language, title, subject, author field, embedded fonts and public links. The build check also inspects logs, numbering and bibliography coverage. Rebuilds stay under `tex/.aux/` and leave the review PDFs intact. Pagination and binary hashes may vary with the font or package versions. The [source manifest](SHA256SUMS) and [PDF manifest](output/pdf/SHA256SUMS) identify the distributed files. Auxiliary files and logs can contain environment information and are outside the review set.
