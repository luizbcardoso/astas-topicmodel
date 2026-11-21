# 02b Full texts

Notebook `02b_fulltext.ipynb`. Inputs: `data/astas.duckdb` (file list of each work), `data/corpus_en.jsonl`. Outputs: `data/pdf/` (one PDF per file), `data/pdf_downloads.csv`, `data/markdown/` (one Markdown file per work), `data/fulltext_sections.jsonl`, `data/corpus_fulltext.jsonl`, `data/preprocess_fulltext.pkl`. Run: 2026-11-18.

## Why

The abstracts are short (median 342 words in English) and formulaic. Luiz asked whether the full texts would give better topics. Whole theses (median of about 14 thousand words from introduction to conclusion) are dominated by methods, results and literature reviews, full of detail and citations. The introduction and the conclusion state the problem and the findings in the authors' words, so they became a third input, longer than the abstract but still about the subject.

## Steps and counts

First version, run on 2026-11-18. The section rules were revised on 2026-11-20 (next sections); this table keeps the first counts for comparison.

1. **Files.** The database lists 291 PDF files for the 244 works (1.08 GB); 47 works list two, usually the complete text and a partial version ('VersaoParcial', 42 files named so).
2. **Download** from TEDE, one file at a time, 1 s pause, 120 s timeout, 3 tries, generic User-Agent. 281 files came as PDF; 10 answered with something else (the complete versions of restricted works, served as a page instead of the file).
3. **One file per work**: the complete text when downloaded, otherwise the partial version. All 244 works had a PDF; 7 use the partial version.
4. **PDF to Markdown** with pymupdf4llm 2.1 (PyMuPDF), which marks headings by their font: 244 files in 79.1 min on the i7-13700, none failed. The tool warned that RapidOCR is not installed, which only matters for scanned pages.
5. **Sections.** Headings are Markdown heading lines or lines entirely in bold, normalized (formatting removed, upper case).
   - Introduction: a heading that starts with 'INTRODUÇÃO' (or 'INTRODUCTION'), with at most a chapter number before it; the occurrence followed by the most words is taken, which skips the table of contents.
   - Conclusion: the last heading that starts with 'CONCLUSÃO', 'CONCLUSÕES', 'CONSIDERAÇÕES FINAIS' or 'DISCUSSÃO GERAL E CONCLUSÕES' (or the English forms), with at most a chapter number before it.
   - Each ends at the next main chapter: a heading with a single chapter number or a known chapter name (review, methods, results, objectives as a chapter, references, appendices, annexes).
   - Lines with figures, tables, images or page numbers are dropped.
6. **Language** of each section: English when English function words outnumber Portuguese ones.

| Count | Value |
|---|---|
| Works with Markdown | 244 |
| Introduction found (at least 100 words) | 230 |
| Conclusion found (at least 50 words) | 231 |
| Both found | 225 |
| Median words, introduction / conclusion | 1,066 / 378 |
| Introductions in English / Portuguese / undetermined | 21 / 209 / 14 |
| Conclusions in English / Portuguese / undetermined | 14 / 217 / 13 |
| Partial versions without a conclusion | 6 of 7 |
| Bodies found (introduction to end of conclusion) | 219, median 14,028 words |
| **Works in the full-text input** | **196** |

## Decisions found while testing

- **Attached articles.** Some theses end with their published articles, each with its own "Conclusão". The first version took the last conclusion heading of the file and, in one test thesis, got 2,196 words of an attached article in English, ending with a declaration about the use of AI. The heading patterns were then anchored at the start, allowing only a chapter number before the word, which excludes the bulleted ('o CONCLUSÃO') and subsection ('4.3 Conclusão') headings of attached articles. On the three test files, the sections then matched the chapters by reading.
- **Who enters the input.** A work enters when both sections were found and both are in Portuguese: 196 of 244 in the first version, 237 after the revision of 2026-11-20. The bag-of-words models cannot mix languages, and the works written in English are mostly collections of articles. The 48 works left out are the main limit of this input: they are not a random sample (theses in article format and restricted works are over-represented).
- **Embedding long texts.** Introduction and conclusion together can pass the 8,192 tokens BGE-M3 reads, so each is embedded separately and the work gets the mean of the two vectors.

## Section extraction revised (2026-11-20)

A code review found that the first extraction (table above) missed or mangled sections in a known set of works. Causes and fixes, in `02b_fulltext.ipynb` (section cell):

| Problem | Example works (handle number) | Fix |
|---|---|---|
| Chapter numbers written '1 - ', '1 – ', '1) ' or '1- ' were not accepted | 1217, 1313, 332, 531, 289, 306, 571 ('2 – REVISÃO' did not end the introduction, which ran to 15,157 words) | prefix accepts a number followed by '.', ')', '-' or '–' |
| LaTeX PDFs give accents as separate characters ('INTRODUC¸ AO˜', 'disserta¸c˜ao') | 353, 292, 320, 570, 579 | text normalized first: accents put back on their letters, Unicode NFKC; headings compared without accents |
| The longest introduction was taken, which in theses made of articles was an article's English introduction | 1004, 1066, 1073, 1165, 1175 | the first introduction heading followed by at least 100 words, skipping table-of-contents entries (dotted leaders or a final page number) |
| The last conclusion of the file could be that of an attached article, in English | 1013, 525, 569, 570, 580 | only conclusions before the first 'APÊNDICE'/'ANEXO' and before the last reference list in Portuguese |
| Headings written as plain lines | 323 ('Introdução') | a plain line holding only a section name counts as a heading |
| Reference list misspelled | 557 ('RFERÊNCIAS'; its conclusion ran to 4,281 words) | 'RE?FERÊNCIAS' ends a section |
| 'HEADING_MARKS' removed the letters 'mark' from any heading | | only Markdown marks and HTML tags are removed |

Introductions now keep at most 6,000 words and conclusions 3,000 (logged when cut). After the fixes no section reaches either limit; before the reference fix, the conclusion of 557 was the only one cut. The extraction was rerun on 2026-11-20 over the 244 Markdown files only (no download or conversion):

| Count | First version | Revised |
|---|---|---|
| Introduction found (at least 100 words) | 230 | 243 |
| Conclusion found (at least 50 words) | 231 | 238 |
| Both found | 225 | 238 |
| Introductions in English / Portuguese / undetermined | 21 / 209 / 14 | 1 / 242 / 1 |
| Conclusions in English / Portuguese / undetermined | 14 / 217 / 13 | 1 / 237 / 6 |
| Median words, introduction / conclusion | 1,066 / 378 | 1,056 / 380 |
| Bodies found, median words | 219, 14,028 | 238, 14,004 |
| **Both found and both in Portuguese (full-text input)** | **196** | **237** |

41 works enter the input and none leaves (196 + 41 = 237). The 7 left out: 1314, a partial version with neither section; 1447, 1456, 1468 and 1498, partial versions without a conclusion; 1458, written in English; and 530, whose conclusion heading appears only in the table of contents. Of the 225 works with both sections before, 164 introductions and 161 conclusions are unchanged character for character; most of the others changed only by the normalization. The largest sections are now 4,374 words (introduction) and 1,525 (conclusion).

## The full-text corpus

Text: the introduction followed by the conclusion. Tokens: `preprocess.py` with spaCy 'pt_core_news_sm', as the Portuguese abstracts. The spelling map and the pairs are saved for the reference corpus (notebook 05a).

| Count | First version (196 works) | Rerun of 2026-11-20 (237 works) |
|---|---|---|
| Lemmas | 117,511 | 136,544 |
| Spellings unified (occurrences) | 312 (857) | 301 (912) |
| Tokens after two-word terms | 105,193 | 121,365 |
| Vocabulary of the models (tokens in 2 works to half of them) | | 6,494 tokens, 98,351 occurrences |

The input holds 3.9 times the tokens of the English abstracts.

**Files in the rerun.** The rerun of the notebook tried again the files that had failed: one more complete version came as a PDF, so 6 works (not 7) use a partial version. The sections of that work were extracted with the rules above; the counts of the revised table are those of the rerun.

## Environment

- Date: 2026-11-18 (download, conversion, first sections); 2026-11-20 (revised section extraction, then the whole notebook rerun)
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 11 GB RAM and 12 GB swap (memory raised by Luiz on this day)
- Python 3.12.16; pymupdf4llm 2.1; pymupdf 2.1; requests 2.34.2; spacy 3.8.18 with pt_core_news_sm; gensim 4.4.0
