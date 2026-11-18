---
name: paper-export
description: Convert a Markdown paper (paper/*.md) to the journal's submission .docx (Disciplinarum Scientia template) and to a LaTeX PDF preview, render both to PDF with Word or LibreOffice and check them visually. Use when Luiz asks to export, submit, preview or format a paper as Word/PDF/LaTeX, or when the export breaks.
---

# Paper export

Decision (2026-11-16, details and comparison in `docs/06_export.md`): **Markdown → DOCX with pandoc and a reference document built from the journal template** is the submission route. Markdown → LaTeX → PDF is a second, independent preview. LaTeX → DOCX is rejected: it loses every figure and equation and duplicates table headers. No MCP server is needed; pandoc writes real Word styles and Word itself renders the check.

## Run

```bash
.venv/bin/python paper/export/build.py --preview                    # docx + latex, Word render, page previews
.venv/bin/python paper/export/build.py --targets docx --renderer libreoffice
.venv/bin/python paper/export/build.py other_paper.md --targets docx
```

Outputs go to `paper/export/out/` (gitignored): the `.docx` to submit, `*_word.pdf`, `*_libreoffice.pdf`, `*_latex.pdf`, and contact sheets in `out/preview/` (3 pages per image). The Windows copies are in `%TEMP%\astas_export`.

## Pieces

| File | Role |
|---|---|
| `make_reference.py` | Builds `reference.docx`: the template's page setup, header art and footer, with pandoc's named styles redefined to the template's values (Times 12, justified, 1.25 cm indent, 10 pt captions above, Source below, three-line tables). Edit `PARAGRAPH_STYLES` to change the look. |
| `journal.lua` | Maps the Markdown conventions to styles, for docx and LaTeX alike (see below). |
| `latex-header.tex` | The same styles as LaTeX environments, plus page backgrounds from the template. |
| `build.py` | Runs pandoc and tectonic, renders with Word (`word_to_pdf.ps1`, COM) or LibreOffice, checks the structure and writes previews. |

## Markdown conventions the filter expects

These are the academic-writing conventions, so a new paper written with that skill exports without changes.

- `# TITLE` then `# SECOND-LANGUAGE TITLE`, then the author line.
- `## ABSTRACT` and `## RESUMO`, each followed by its paragraph and the keywords line.
- A `---` line before the first numbered section (it becomes a page break).
- Sections as `## 1 INTRODUCTION`, subsections as `### 2.1 …` (headings carry their own numbers).
- Captions as their own italic paragraph `*Figure N - text.*` or `*Table N - text.*` directly before the image or table, and `*Source: the authors.*` directly after.
- Equations as `$$ expression \qquad (n) $$`; two in one block are split into two lines.
- `## REFERENCES` last, one entry per paragraph.
- A blockquote starting with `Draft` is dropped from the export.
- No author line in a blind submission: the filter only styles an author paragraph when one follows the two titles.
- Inline code is turned into 'quoted' text in the body font (the journal allows one font only); the paper itself should already use quotes.

## Checks after every export

1. `build.py` logs, for each DOCX, figures, tables and equations found versus the Markdown; any `MISMATCH` must be fixed.
2. Open the contact sheets in `out/preview/` with vision: page 1 (title clear of the header art, both abstracts fit), captions above with bold label, Source below, tables centered and readable, equations numbered at the right, references spaced, no blank pages.
3. Compare the Word and LibreOffice renders when the layout looks odd; they should differ by at most a page.

## Lessons

- Pandoc finds custom styles by **name**: style name and id must be equal for styles used with `custom-style`.
- Never put a font size on Normal or Compact: Word lets the paragraph style override the table style, so tables would lose their 10 pt.
- Page breaks go on the next heading (`pageBreakBefore`), not as an empty paragraph.
- Clear Markdown column widths so Word sizes table columns to the content.
- Tectonic loads fonts by file name (`texgyretermes`, `texgyretermes-math.otf`) and needs `-Zsearch-path` for images relative to the paper.
- Word over COM must be called with `ExportAsFixedFormat`, inside try/catch that prints the error, or failures are silent.
- Windows command output is not UTF-8; decode with `errors='replace'`.
- Asterisks inside quotes in the text ('1..*', '*') become italics in pandoc; escape them as `\*`.
- An image can be shrunk with a pandoc attribute after it, `![alt](path){width=60%}`, useful for screenshots when fitting the page limit.
- To count pages and see how full each one is, read the Word PDF with pypdfium2 (lines per page, last line of each page); floats move, so rebuild after every cut.

## Setup on a new machine

Binaries without sudo, from GitHub releases into `~/.local/bin`: pandoc 3.13, tectonic 0.17.0 (versions in `paper/export/requirements.txt`). Python packages from the same file into `.venv`. Word and LibreOffice are the Windows installs, reached from WSL.

## Still manual

Author footnotes and co-authors, the data availability link, and sending the figures as separate files (the PNGs in `images/`).
