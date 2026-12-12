# 使用与归属 · Notice

这套材料供匿名审阅。正文、说明、TeX 与核对脚本沿用原审阅范围，此处没有授予新的公开分发许可。发表、署名和源代码的分发方式另行决定。题面的完整副本、第三方论文原文、上游源码、字体文件与 TeX 宏包均未作为独立文件随附。论文用自己的表述说明问题与论证，已在[参考文献](tex/reference.tex)及[文献记录](PRIOR.md)注明既有成果。

This material is prepared for anonymous review. No public redistribution licence for the article, notes, TeX or verification scripts is granted here. Publication, attribution and any release licence remain separate decisions. The package does not redistribute a copy of the problem entry, third-party papers, third-party source trees, standalone fonts or TeX packages. The [bibliography](tex/reference.tex) and [literature record](PRIOR.md) identify the sources of prior results.

## 复用 · Reuse

本稿沿用此前匿名稿的五变量实现、下降与通量计算、正则延拓及应用，并吸收三点证明修订稿的配对判据、两次投影论证和有限维核对代码。具体来源与改写位置见[结论对照](SOURCE.md)。[正则括号检验](check.py)、[配对和投影检验](ward.py)及[文档检验](verify.py)均只依赖 Python 标准库。文档检验的可选 PDF 检查调用另行安装的 Poppler。

The [proof map](SOURCE.md) identifies the earlier arguments and the source of the adapted matrix, weight and linear-system code in [ward.py](ward.py). The exterior-product test is included with that code. No third-party research paper, source package or proof library is bundled. Poppler and the TeX distribution are separately installed tools.

## Font · 字体

The PDFs contain embedded subsets from the following TeX Live fonts. The accompanying licence texts apply to the respective fonts. The typesetting sources refer to fonts by their standard distribution names.

| Font | Attribution | Terms |
| --- | --- | --- |
| [STIX Two Text and Math](https://ctan.org/pkg/stix2-otf) | © 2001–2021 The STIX Fonts Project Authors. Portions © 1998–2003 MicroPress, Inc. STIX Fonts is a trademark of IEEE. | [SIL OFL 1.1](license/ofl.txt) · [package notice](https://mirrors.ctan.org/fonts/stix2-otf/OFL.txt) |
| [Libertinus Sans](https://ctan.org/pkg/libertinus-fonts) | © 2012–2024 The Libertinus Project Authors. | [SIL OFL 1.1](license/ofl.txt) · [package notice](https://mirrors.ctan.org/fonts/libertinus-fonts/OFL.txt) |
| [Inconsolatazi4 Regular](https://ctan.org/pkg/inconsolata) | © 2006–2012 Raph Levien, 2011–2012 Cyreal, 2013–2016 Michael Sharpe. | [SIL OFL 1.1](license/ofl.txt) · [package notice](https://mirrors.ctan.org/fonts/inconsolata/doc/OFL.txt) |
| [Fandol Song, Kai and Hei](https://ctan.org/pkg/fandol) | © 2012–2013 the Fandol team. | [GPLv3 with the font exception](license/fandol.txt) · [package notice](https://mirrors.ctan.org/obsolete/fonts/fandol/COPYING) |

The [OFL text](https://openfontlicense.org/open-font-license-official-text/) and the last paragraph of the Fandol terms address documents using embedded fonts. The included texts come from the TeX Live distribution. End-of-line spaces in the Fandol exception were removed.

PDF 仅嵌入排版所用的字体子集。所附 [SIL 开放字体许可](license/ofl.txt) 与 [Fandol 许可及末段字体例外](license/fandol.txt) 各自适用于对应字体。构建环境另行提供 TeX Live。可选的定理宏包仅在本地存在时加载，缺省替代代码在 [style.tex](tex/style.tex) 中。未随附任何用户 TeX 配置或自定义宏包文件。
