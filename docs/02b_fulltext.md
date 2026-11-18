# 02b Full texts

Notebook: `02b_fulltext.ipynb`. Inputs: `data/astas.duckdb` (file list of each work), `data/corpus_en.jsonl`. Outputs: `data/pdf/` (one PDF per file), `data/pdf_downloads.csv`, `data/markdown/` (one Markdown file per work), `data/fulltext_sections.jsonl`, `data/corpus_fulltext.jsonl`, `data/preprocess_fulltext.pkl`. Run: 2026-11-18.

## Why

The abstracts are short (median 342 words in English) and follow a formula: context, objective, methods, results. Luiz asked whether the full texts would give better topics. Whole theses (median of about 14 thousand words from the introduction to the end of the conclusion) are dominated by methods, results and reviews of literature, full of technical detail and citations. The introduction and the conclusion state the problem and what was found in the authors' words, so they were taken as a third input, longer than the abstract but still about the subject.

## Steps and counts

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
- **Who enters the input.** A work enters when both sections were found and both are in Portuguese: 196 of 244. The bag-of-words models cannot mix languages, and the works written in English are mostly collections of articles. The 48 works left out are the main limit of this input: they are not a random sample (theses in article format and restricted works are over-represented).
- **Embedding long texts.** Introduction and conclusion together can pass the 8,192 tokens BGE-M3 reads, so each is embedded separately and the work gets the mean of the two vectors.

## The full-text corpus

Text: the introduction followed by the conclusion. Tokens: `preprocess.py` with spaCy 'pt_core_news_sm', as the Portuguese abstracts: 117,511 lemmas, 312 spellings unified (857 occurrences), 105,193 tokens after two-word terms, 3.5 times the tokens of the English abstracts. The spelling map and the pairs are saved for the reference corpus (notebook 05a).

## Environment

- Date: 2026-11-18
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 11 GB RAM and 12 GB swap (memory raised by Luiz on this day)
- Python 3.12.16; pymupdf4llm 2.1; pymupdf 2.1; requests 2.34.2; spacy 3.8.18 with pt_core_news_sm; gensim 4.4.0
