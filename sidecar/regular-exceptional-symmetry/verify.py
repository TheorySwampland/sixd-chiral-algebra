"""Check the paired text and review files. This is not a mathematical proof.

With --compiled, also inspect the four local builds in tex/.aux using Poppler.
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
            for name, pattern in (("inline math", MATH), ("reference", REF)):
                require(Counter(pattern.findall(zh)) == Counter(pattern.findall(en)),
                        f"different {name} in {where}")
            pairs += 1
    require(pairs > 0, "no parallel passages")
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


def check_compiled():
    aux = TEX / ".aux"
    links, labels, cites = {}, {}, {}
    warnings = re.compile(r"Overfull|Underfull|Missing character|Warning:|Undefined control"
                          r"|LaTeX Error|^! |Emergency stop|Fatal error", re.M)
    for name in MASTER:
        pdf = aux / (name + ".pdf")
        log = (aux / (name + ".log")).read_text(encoding="utf-8", errors="replace")
        require("Output written on" in log and not warnings.search(log), f"inspect {name}.log")
        data = (aux / (name + ".aux")).read_text(encoding="utf-8")
        labels[name] = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", data, re.M)
        cites[name] = re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", data, re.M)
        info = output("pdfinfo", pdf)
        require(not re.search(r"^Author:[ \t]*\S", info, re.M), f"author field in {name}")
        urls = output("pdfinfo", "-url", pdf).splitlines()[1:]
        links[name] = {row.split()[-1] for row in urls if row.strip()}
        require(all(url.startswith("https://") for url in links[name]), name)
        fonts = output("pdffonts", pdf).splitlines()[2:]
        require(fonts and all(line.split()[-5] == "yes" for line in fonts), name)
        text = output("pdftotext", "-layout", pdf, "-")
        require("??" not in text and "\ufffd" not in text, f"inspect text in {name}")
        require("ADE" in text and "Schur" in text and "Ward" in text, name)
        print(f"{name}: {text.count(chr(12))} pages, {len(links[name])} distinct URLs")
    for kind in ("paper", "significance"):
        en, zh = kind + "-en", kind + "-zh"
        for check in (links, labels, cites):
            require(check[en] == check[zh], f"edition mismatch in {kind}")
    print(f"Matched {len(labels['paper-en'])} labels and {len(cites['paper-en'])} bibliography entries")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiled", action="store_true")
    args = parser.parse_args()
    check_parallel()
    files = check_hashes(ROOT / "SHA256SUMS")
    require(all("tex/" + item + ".tex" in files for item in MASTER), "source manifest")
    pdfs = check_hashes(ROOT / "output" / "pdf" / "SHA256SUMS")
    require(pdfs == {item + ".pdf" for item in MASTER}, "PDF manifest")
    if args.compiled:
        check_compiled()
