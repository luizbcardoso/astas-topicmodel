"""Build a clean Springer Nature LaTeX project and its PDF from a Markdown paper.

Usage:
    python build_latex.py paper/paper.md --front paper/front.yaml --bib paper/references.bib --out paper/latex [--no-pdf]

The Markdown follows the academic-writing conventions:
- first line '# Title'; the author block below it is ignored (authors come from --front);
- '## Abstract' with one paragraph and a '**Keywords:** a, b, c' line;
- numbered sections '## 1 Introduction', '### 2.1 ...' (numbers are dropped, LaTeX numbers them);
- a figure is a '**Fig. N** caption' paragraph followed by '![alt](path)';
- a table is a '**Table N** caption' paragraph followed by a pipe table;
- citations as pandoc keys, [@key; @key2] for (Author, year) and @key for Author (year);
- '## Statements and Declarations' with '**Name.** text' paragraphs;
- '## References' last (ignored, the list comes from the .bib).

Output in --out: main.tex, references.bib, sn-jnl.cls, the .bst, figures/FigN.*, main.pdf.
"""
import pathlib
import re
import shutil
import subprocess
import sys

import yaml

SKILL = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = SKILL / "template"
BST = "sn-apacite.bst"


# sn-apacite.bst follows APA 6 and Springer's house habits. Four edits bring the
# reference list to APA 7, as Scientometrics asks: up to 20 authors (19, an
# ellipsis and the last), '&' before the last of three or more authors, and the
# DOI printed last for every entry type (moved from journal articles to the
# common entry ending).
BST_PATCHES = [
    ("numnames  #7  >\n    { #7        'format.num.names := }",
     "numnames  #20  >\n    { #20        'format.num.names := }"),
    ("{ no.and.before.last  write$",
     "{ and.before.last  write$"),
    ("  doi empty$\n    'skip$\n    { output.new.block\n      format.doi\n    }\n  if$\n     %\n    % if not empty, insert howpublished.",
     "     %\n    % if not empty, insert howpublished."),
    ("{ %doi empty$\n  %  'skip$\n  %  { output.new.block\n  %    format.doi\n  %  }\n  % if$\n  output.end.block",
     "{ output.end.block\n  doi.block"),
]


def patched_bst():
    text = (TEMPLATE / BST).read_text(encoding="latin-1").replace("\r\n", "\n").replace("\r", "\n")
    for old, new in BST_PATCHES:
        if text.count(old) != 1:
            sys.exit("bst patch does not apply (new template version?): " + old.splitlines()[0])
        text = text.replace(old, new)
    return text


def pandoc(markdown, inline=False):
    """Markdown to LaTeX with natbib citations."""
    result = subprocess.run(
        ["pandoc", "-f", "markdown-auto_identifiers", "-t", "latex", "--natbib", "--wrap=none"],
        input=markdown, capture_output=True, text=True, check=True,
    )
    latex = result.stdout.strip()
    if inline:
        latex = latex.replace("\n\n", " ")
    return latex


def section(markdown, heading):
    """Text after '## heading' up to the next '## ' heading."""
    match = re.search(r"^## " + re.escape(heading) + r"\s*\n(.*?)(?=^## |\Z)", markdown, re.S | re.M)
    return match.group(1).strip() if match else ""


def author_block(front):
    lines = []
    for author in front["authors"]:
        star = "*" if author.get("corresponding") else ""
        affils = ",".join(str(a) for a in author["affiliations"])
        line = "\\author" + star + "[" + affils + "]{\\fnm{" + author["first"] + "} \\sur{" + author["last"] + "}}"
        if author.get("email"):
            line += "\\email{" + author["email"] + "}"
        lines.append(line)
    affiliations = []
    for i, affil in enumerate(front["affiliations"], start=1):
        star = "*" if i == 1 else ""
        address = "\\city{" + affil["city"] + "}, \\state{" + affil["state"] + "}, \\country{" + affil["country"] + "}"
        affiliations.append("\\affil" + star + "[" + str(i) + "]{\\orgdiv{" + affil["orgdiv"] + "}, \\orgname{" + affil["orgname"] + "}, \\orgaddress{" + address + "}}")
    return "\n".join(lines), "\n".join(affiliations)


def figure_file(source, number, paper_dir, out_dir):
    """Copy the figure as figures/FigN, preferring a vector PDF next to the PNG."""
    path = (paper_dir / source).resolve()
    pdf = path.with_suffix(".pdf")
    if pdf.exists():
        path = pdf
    if not path.exists():
        sys.exit("figure not found: " + str(path))
    target = out_dir / "figures" / ("Fig" + str(number) + path.suffix)
    shutil.copyfile(path, target)
    return "figures/" + target.name, path


def convert_figures(body, paper_dir, out_dir, report):
    pattern = re.compile(r"^\*\*Fig\. (\d+)\*\* (.+?)\n\n!\[[^\]]*\]\(([^)]+)\)(\{width=(\d+)%\})?[ \t]*$", re.M)

    def replace(match):
        number, caption, source, _, width = match.groups()
        report["figures"].append(int(number))
        name, used = figure_file(source, number, paper_dir, out_dir)
        report["figure_files"].append(used)
        fraction = str(int(width) / 100) if width else "1"
        caption_tex = pandoc(caption, inline=True)
        return ("```{=latex}\n\\begin{figure}[htbp]\n\\centering\n\\includegraphics[width=" + fraction + "\\linewidth]{" + name + "}\n"
                "\\caption{" + caption_tex + "}\\label{fig" + number + "}\n\\end{figure}\n```")

    return pattern.sub(replace, body)


def column_widths(table):
    """Set the dashes of the header separator in proportion to the longest cell.

    Pandoc gives a wide pipe table the full text width and splits it by the
    number of dashes per column; equal dashes give equal, cramped columns.
    """
    rows = [line.strip().strip("|").split("|") for line in table.splitlines()]
    separator = 1
    longest = [0] * len(rows[0])
    for i, row in enumerate(rows):
        if i == separator:
            continue
        for j, cell in enumerate(row[:len(longest)]):
            # A column is never narrower than its longest word plus some air.
            words = cell.split() or [""]
            longest_word = max(len(word) for word in words)
            longest[j] = max(longest[j], len(cell.strip()), longest_word + 5, 12)
    total = sum(longest) or 1
    dashes = []
    for j, cell in enumerate(rows[separator][:len(longest)]):
        count = max(6, round(100 * longest[j] / total))
        align = cell.strip()
        left = ":" if align.startswith(":") else ""
        right = ":" if align.endswith(":") else ""
        dashes.append(left + "-" * count + right)
    lines = table.splitlines()
    lines[separator] = "|" + "|".join(dashes) + "|"
    return "\n".join(lines)


def convert_tables(body, report):
    pattern = re.compile(r"^\*\*Table (\d+)\*\* (.+?)\n\n((?:\|.*\|[ \t]*\n?)+)", re.M)

    def replace(match):
        number, caption, table = match.groups()
        report["tables"].append(int(number))
        return column_widths(table.rstrip("\n")) + "\n\n: " + caption + "\n\n"

    return pattern.sub(replace, body)


def declarations_tex(text):
    """'**Name.** text' paragraphs as \\bmhead{Name} text, under 'Statements and Declarations'."""
    parts = ["\\section*{Statements and Declarations}"]
    for paragraph in text.split("\n\n"):
        match = re.match(r"^\*\*(.+?)\.\*\* (.*)$", paragraph.strip(), re.S)
        if match:
            parts.append("\\bmhead{" + match.group(1) + "}\n" + pandoc(match.group(2)))
        elif paragraph.strip():
            parts.append(pandoc(paragraph))
    return "\n\n".join(parts)


def check_order(report):
    problems = []
    for kind in ("figures", "tables"):
        numbers = report[kind]
        if numbers != list(range(1, len(numbers) + 1)):
            problems.append(kind + " are not numbered 1..n in order: " + str(numbers))
    return problems


def main():
    args = sys.argv[1:]
    options = {"--front": None, "--bib": None, "--out": None}
    for name in options:
        if name in args:
            options[name] = args[args.index(name) + 1]
    paper_path = pathlib.Path(args[0])
    paper_dir = paper_path.parent
    out_dir = pathlib.Path(options["--out"] or paper_dir / "latex")
    front = yaml.safe_load(open(options["--front"], encoding="utf-8"))
    bib = pathlib.Path(options["--bib"])

    markdown = open(paper_path, encoding="utf-8").read()
    title = re.match(r"^# (.+)$", markdown, re.M).group(1).strip().rstrip("¹²³⁴⁵⁶⁷⁸⁹⁰")
    abstract = section(markdown, "Abstract")
    keywords_match = re.search(r"^\*\*Keywords:\*\*\s*(.+)$", abstract, re.M)
    keywords = keywords_match.group(1).strip().rstrip(".")
    abstract = abstract[:keywords_match.start()].strip()

    start = re.search(r"^## 1 ", markdown, re.M).start()
    end_body = re.search(r"^## Statements and Declarations", markdown, re.M).start()
    body = markdown[start:end_body]
    declarations = section(markdown, "Statements and Declarations")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "figures").mkdir(parents=True)

    report = {"figures": [], "tables": [], "figure_files": []}
    body = re.sub(r"^(#{2,4}) [\d.]+ ", r"\1 ", body, flags=re.M)
    body = re.sub(r"^#(#{1,3}) ", r"\1 ", body, flags=re.M)
    body = convert_figures(body, paper_dir, out_dir, report)
    body = convert_tables(body, report)
    body_tex = pandoc(body)

    authors, affiliations = author_block(front)
    main_tex = (TEMPLATE / "main_template.tex").read_text(encoding="utf-8")
    fills = {
        "@@SHORTTITLE@@": front.get("short_title", title),
        "@@TITLE@@": pandoc(title, inline=True),
        "@@AUTHORS@@": authors,
        "@@AFFILIATIONS@@": affiliations,
        "@@ABSTRACT@@": pandoc(abstract, inline=True),
        "@@KEYWORDS@@": keywords,
        "@@BODY@@": body_tex,
        "@@DECLARATIONS@@": declarations_tex(declarations),
    }
    for placeholder, value in fills.items():
        main_tex = main_tex.replace(placeholder, value)
    (out_dir / "main.tex").write_text(main_tex, encoding="utf-8")
    shutil.copyfile(bib, out_dir / "references.bib")
    shutil.copyfile(TEMPLATE / "sn-jnl.cls", out_dir / "sn-jnl.cls")
    (out_dir / BST).write_text(patched_bst(), encoding="latin-1")

    print("figures:", len(report["figures"]), "tables:", len(report["tables"]))
    for used in report["figure_files"]:
        if used.suffix == ".png":
            print("WARN raster figure (Springer asks 300 dpi or more, vector preferred):", used.name)
    problems = check_order(report)
    leftover = re.findall(r"^\*\*(?:Fig\.|Table) \d+\*\*.*$", body, re.M)
    problems += ["caption not converted: " + line[:80] for line in leftover]
    words = len(re.findall(r"\w+", abstract))
    if not 150 <= words <= 250:
        problems.append("abstract has " + str(words) + " words, Scientometrics asks 150 to 250")
    count = len(keywords.split(","))
    if not 4 <= count <= 6:
        problems.append(str(count) + " keywords, Scientometrics asks 4 to 6")

    if "--no-pdf" not in args:
        result = subprocess.run(["tectonic", "-X", "compile", "--keep-intermediates", "main.tex"], cwd=out_dir, capture_output=True, text=True)
        log = result.stdout + result.stderr
        # Keep main.bbl (Springer asks for it with LaTeX sources); drop the rest.
        for suffix in (".aux", ".blg", ".log", ".out", ".xdv", ".toc"):
            leftover_file = out_dir / ("main" + suffix)
            if leftover_file.exists():
                leftover_file.unlink()
        for line in log.splitlines():
            if re.search(r"undefined|Citation .* undefined|not found|error", line, re.I):
                problems.append("tectonic: " + line.strip())
        overfull = len(re.findall(r"Overfull \\hbox", log))
        if overfull:
            print("WARN", overfull, "overfull lines (text past the margin); look at the PDF")
        if result.returncode != 0:
            problems.append("tectonic failed, see the log above")
            print(log[-3000:])
        else:
            print("pdf:", out_dir / "main.pdf")

    for problem in problems:
        print("ERROR", problem)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
