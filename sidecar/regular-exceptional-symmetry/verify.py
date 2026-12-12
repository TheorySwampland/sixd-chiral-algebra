"""Check the paired text and review files. This is not a mathematical proof.

Use --pdf to inspect the four supplied PDFs with Poppler or --compiled
for the separate local builds under tex/.aux, including logs and references.
"""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import re
import subprocess

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
MASTER = ("paper-en", "paper-zh", "significance-en", "significance-zh")
PAIR = re.compile(r"\\lang\s*(?=\{)")
MATH = re.compile(r"\$([^$]+)\$")
REF = re.compile(r"\\(?:ref|eqref|cite|arxiv|swpdf)(?:\[[^\]]*\])?\{[^}]+\}")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def group(text, start):
    """Parse one balanced braced argument in this document's TeX convention."""
    while text[start].isspace():
        start += 1
    require(text[start] == "{", "missing language argument")
    depth = 1
    pos = start + 1
    while depth:
        if text[pos] == "\\":
            pos += 2
            continue
        depth += int(text[pos] == "{") - int(text[pos] == "}")
        pos += 1
    return text[start + 1:pos - 1], pos


def check_parallel():
    pairs = 0
    for source in sorted(TEX.glob("*.tex")):
        if source.name == "style.tex":
            continue
        text = source.read_text(encoding="utf-8")
        for hit in PAIR.finditer(text):
            zh, cursor = group(text, hit.end())
            en, _ = group(text, cursor)
            where = f"{source.name} line {text.count(chr(10), 0, hit.start()) + 1}"
            require(not re.search(r"[\u3400-\u9fff]", en), f"Chinese text in English in {where}")
            for name, pattern in (("inline math", MATH), ("reference", REF)):
                require(Counter(pattern.findall(zh)) == Counter(pattern.findall(en)),
                        f"different {name} in {where}")
            pairs += 1
    require(pairs > 0, "no parallel passages")
    for name in MASTER:
        master = (TEX / (name + ".tex")).read_text(encoding="utf-8")
        selector = r"\Chinesetrue" if name.endswith("-zh") else r"\Chinesefalse"
        require(selector in master, f"language setting in {name}")
        require(r"\input{" + name.split("-")[0] + "}" in master, f"entry in {name}")
    print(f"Paired passages with matching inline math and reference multisets: {pairs}")


def check_hashes(manifest):
    names = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        file = manifest.parent / name
        require(file.resolve().is_relative_to(ROOT) and not file.is_symlink(), name)
        require(name not in names and file.is_file(), name)
        require(sha256(file.read_bytes()).hexdigest() == digest, f"hash mismatch: {name}")
        names.add(name)
    print(f"{manifest.relative_to(ROOT)}: {len(names)} files match")
    return names


def output(*args):
    return subprocess.check_output(args, encoding="utf-8")


def check_document(pdf, name):
    """Inspect only text, links, metadata and font records, without rendering pages."""
    info = output("pdfinfo", pdf)
    require(not re.search(r"^Author:[ \t]*\S", info, re.M), f"author field in {name}")
    master = (TEX / (name + ".tex")).read_text(encoding="utf-8")
    for field in ("Title", "Subject"):
        expected = re.search(r"\\newcommand\{\\" + field + r"Text\}\{([^\n]+)\}", master)
        actual = re.search("^" + field + r":[ \t]*(.*)$", info, re.M)
        require(expected and actual and expected[1] == actual[1], f"{field} in {name}")
    urls = output("pdfinfo", "-url", pdf).splitlines()[1:]
    links = {row.split()[-1] for row in urls if row.strip()}
    public = ("https://arxiv.org/abs/", "https://doi.org/",
              "https://raw.githubusercontent.com/brianrwilliams/brianrwilliams.github.io/")
    require(links and all(url.startswith(public) for url in links), f"link in {name}")
    fonts = output("pdffonts", pdf).splitlines()[2:]
    require(fonts and all(line.split()[-5] == "yes" for line in fonts), name)
    text = output("pdftotext", "-layout", pdf, "-")
    require("??" not in text and "\ufffd" not in text, f"inspect text in {name}")
    require(all(key in text for key in ("ADE", "Schur", "Ward")), name)
    require(not re.search(r"file:/|/(?:Users|home|private|tmp)/", info + text), name)
    english = name.endswith("-en")
    tag = "Problem 92" if english else "第 92 题"
    require(tag in " ".join(text.split()), f"problem identifier in {name}")
    if english:
        require(not re.search(r"[\u3400-\u9fff]", text), f"language in {name}")
    else:
        # Bibliography titles retain their original languages.
        body = text.split("参考文献")[0]
        require(len(re.findall(r"[\u3400-\u9fff]", body)) > 500, f"language in {name}")
        require(not re.search(r"(?:\b[A-Za-z]{2,}[ \t]+){7}", body),
                f"check possible English passage in {name}")
    print(f"{name}: {text.count(chr(12))} pages, {len(links)} distinct public URLs")
    return links


def match_editions(records):
    for kind in ("paper", "significance"):
        en, zh = kind + "-en", kind + "-zh"
        require(records[en] == records[zh], f"edition mismatch in {kind}")


def check_pdfs(directory):
    links = {name: check_document(directory / (name + ".pdf"), name) for name in MASTER}
    match_editions(links)


def check_compiled():
    aux = TEX / ".aux"
    labels, cites = {}, {}
    warnings = re.compile(r"Overfull|Underfull|Missing character|Warning:|Undefined control"
                          r"|LaTeX Error|^! |Emergency stop|Fatal error", re.M)
    for name in MASTER:
        log = (aux / (name + ".log")).read_text(encoding="utf-8", errors="replace")
        require("Output written on" in log and not warnings.search(log), f"inspect {name}.log")
        data = (aux / (name + ".aux")).read_text(encoding="utf-8")
        labels[name] = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", data, re.M)
        cites[name] = re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", data, re.M)
        used = {key for row in re.findall(r"^\\citation\{([^}]+)\}", data, re.M)
                for key in row.split(",")}
        require(used == {k for k, _ in cites[name]}, f"bibliography coverage in {name}")
    match_editions(labels)
    match_editions(cites)
    check_pdfs(aux)
    equations = sum(key.startswith("eq:") for key, _ in labels["paper-en"])
    print(f"Matched {len(labels['paper-en'])} labels including {equations} equations"
          f" and {len(cites['paper-en'])} bibliography entries")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", action="store_true", help="inspect the supplied PDFs")
    parser.add_argument("--compiled", action="store_true", help="inspect the local build")
    args = parser.parse_args()
    check_parallel()
    files = check_hashes(ROOT / "SHA256SUMS")
    require(all("tex/" + item + ".tex" in files for item in MASTER), "source manifest")
    require(all("tex/" + item.name in files for item in TEX.glob("*.tex")), "TeX coverage")
    pdfs = check_hashes(ROOT / "output" / "pdf" / "SHA256SUMS")
    require(pdfs == {item + ".pdf" for item in MASTER}, "PDF manifest")
    if args.pdf:
        check_pdfs(ROOT / "output" / "pdf")
    if args.compiled:
        check_compiled()
