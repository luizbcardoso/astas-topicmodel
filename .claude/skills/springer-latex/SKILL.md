---
name: springer-latex
description: Build a clean Springer Nature LaTeX project and PDF (sn-jnl template, APA 7 references for Scientometrics) from a Markdown paper, its figures and a .bib, and validate every reference against its DOI (authors, year, title, volume, issue, pages). Use when Luiz asks for LaTeX, a PDF for a Springer journal, the SN template, a .bib, or to check references.
---

# Springer LaTeX

Markdown stays the source. The build turns paper.md + front.yaml + references.bib + images/ into a LaTeX folder anyone can open, edit or upload, and compiles it with tectonic (no TeX Live needed). References live only in the .bib; the paper cites keys.

## Run

```bash
S=.claude/skills/springer-latex/scripts
.venv/bin/python $S/check_bib.py paper/references.bib paper/paper.md        # every DOI checked online
.venv/bin/python $S/build_latex.py paper/paper.md --front paper/front.yaml --bib paper/references.bib --out paper/latex
.venv/bin/python $S/get_template.py                                          # only to refresh the template
.venv/bin/python $S/doi2bib.py 10.1007/s11192-024-05218-6                    # draft entry for a new reference
```

Output in `paper/latex/` (gitignored, rebuilt every time): `main.tex`, `references.bib`, `main.bbl`, `sn-jnl.cls`, `sn-apacite.bst` (patched), `figures/Fig1…`, `main.pdf`. Zip this folder for the submission system.

## Files

| File | Role |
|---|---|
| `template/` | Springer Nature template v12 (sn-jnl.cls, sn-apacite.bst, sample, manual) and `main_template.tex`, the skeleton the build fills. `SOURCE.txt` has the URL and date. |
| `scripts/get_template.py` | Downloads the template zip and keeps the class, the .bst and the sample. |
| `scripts/build_latex.py` | Markdown to LaTeX with pandoc (`--natbib`), figures and tables converted, bst patched, tectonic run, checks. |
| `scripts/check_bib.py` | Required fields per type, DOI resolves, first author, year, title, volume, issue and first page against Crossref or DataCite, duplicate keys and DOIs, keys cited but missing and entries never cited. |
| `scripts/doi2bib.py` | Writes a draft BibTeX entry from a DOI, to be edited into the house style below. |
| `scripts/bibtools.py` | Small BibTeX parser and DOI fetcher shared by the two scripts. |

## Markdown conventions

- `# Title` on line 1; the author block under it is for the Markdown reader only. Authors, emails, ORCID and affiliations come from `front.yaml`.
- `## Abstract` with one paragraph and `**Keywords:** a, b, c`. The build checks 150 to 250 words and 4 to 6 keywords (Scientometrics).
- Sections `## 1 Introduction`, `### 2.1 …`; the numbers are dropped and LaTeX numbers them. At most three heading levels.
- Figure: a paragraph `**Fig. N** caption` (no final period), a blank line, then `![alt](../images/name.png)`, optionally `{width=60%}`. The build copies it as `figures/FigN`, using `name.pdf` instead when it exists next to the PNG.
- Table: `**Table N** caption`, a blank line, a pipe table. Column widths follow the longest cell.
- Citations as pandoc keys: `[@blei2012; @egger2022]` prints (Blei, 2012; Egger & Yu, 2022); `@hoyle2021` prints Hoyle et al. (2021). Never type a citation by hand.
- `## Statements and Declarations` with `**Funding.** text` paragraphs, then `## References` (left empty; the list comes from the .bib).
- Figures and tables must be numbered 1..n in order of appearance; the build fails otherwise.

## The .bib house style

- Keys: first author surname in ASCII + year, a/b for the same pair (`mu2024a`).
- `doi` is the bare DOI. An entry without DOI has a `url`.
- Titles in sentence case as published, every capital protected in braces (`{OpenAlex} topic classification`), because the style lower-cases titles. `booktitle` is wrapped whole in a second pair of braces.
- Article numbers as `pages = {Article 102131}`. Page ranges with `--`.
- Two works whose short labels would collide (same surname, year, different people) get `key = {A. Yang et al.}` so the citation shows the initial, as APA 7 asks.
- A DOI whose registry record cannot match (a concept DOI that resolves to the latest software release) gets `checked = {reason}`; the checker then reports warnings instead of errors.
- Preprints and online-first articles: cite the year of the version cited; the checker compares with the print year when there is one.

## APA 7 on top of Springer's APA style

sn-apacite follows APA 6 and Springer's habits. Kept small and explicit:
- `main_template.tex` turns off natbib's `longnamesfirst` (so "et al." from the first citation of three or more authors) and empties "Retrieved from".
- `build_latex.py` patches a copy of the .bst (`BST_PATCHES`): up to 20 authors, "&" before the last author, DOI last on every entry type. If a new template version changes the code, the build stops and names the patch.

## Checks before handing over

1. `check_bib.py` with the paper: 0 errors. Read every WARN.
2. `build_latex.py`: no ERROR lines. Raster figures are listed: Springer asks 300 dpi or more (600 for combined art) or vector, so save figures as PDF from the figure code when the paper is final.
3. Open the PDF pages with vision: title block, tables not cramped, figures inside the margins, reference list in APA 7 (authors, year, title, venue in italics, volume(issue), pages, DOI link).
4. Overfull lines are reported as a count; look at them, most are long URLs or words.

## Lessons

- The SN class loads apacite with `natbibapa`, which loads natbib; use `\citep`/`\citet`, not apacite's `\shortcite`.
- Tectonic cannot include EPS; use PDF or PNG.
- Tectonic downloads packages on first run, so the first build needs the network.
- The Springer guidelines page needs JavaScript; WebFetch it through the redirect URL it returns.
