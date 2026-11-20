---
name: pipeline-coding
description: Luiz's coding standards for data pipelines and research code (notebook-per-stage ETL, logging, no imputation, figures for print, methodology docs, commits). Use whenever writing, changing or running code in this repo or a sibling research repo (e.g. the topic modeling pipeline), including notebooks, check scripts and figure code.
---

# Research pipeline coding

The code exists to produce defensible results for a paper. It must be clean, readable and traceable, not user friendly. No UX.

## 1. Shape of the pipeline

- **One notebook per stage**, numbered: `01_extract`, `02_transform`, `03_load`, `04_eda` (a new project adds its own, e.g. `05_topics`). Each stage reads the file the previous one wrote and writes one file for the next, so any stage can be repeated alone.
- **Each cell has one purpose**, like a data science pipeline. Markdown cells say what the next cell does and why, briefly.
- **Extract** only connects, gathers the relevant data in the richest format the source offers, and saves it raw. It checks completeness (e.g. harvested count equals the count the source declares).
- **Transform** cleans, structures and deduplicates. Find the cleanest solution, no overengineering.
- **Load** writes a structured database whose schema lives in one document that the notebook executes, so the doc and the database cannot differ. It stops if a row is lost.
- **EDA** reads the database, compares point by point with what the source shows, and produces the paper's figures.
- Extra checks that are not a stage go to `checks/` as plain scripts.

## 2. Data rules

- **Never impute.** A missing value stays missing unless it is written somewhere else (a duplicate twin, the full text). Mark recovered values and their source (`date_precision`, `date_source`).
- **Raw data is never edited.** Corrections happen in transform and every one is logged with counts and ids.
- **Validate rules with signals they do not use** (e.g. abstract and full-text similarity for a title-based duplicate rule) and measure sensitivity to thresholds.
- **Snapshots are sacred.** Results that read live sources (web counts, APIs) are a snapshot of a date. To add analysis without refetching, run only the new cells with `scripts/run_cells.py` (setup cells, target cells, and helper cells cut before network code).
- **Downloads are untrusted.** Each in its own new directory, scripts elsewhere, Python run with `-I` when it reads them.
- **An older version of the code** (e.g. `/home/lb/astas`) is only analysed and compared on metrics, never copied.

## 3. Code style

- Clean, readable, maintainable. Simple functions with descriptive names; plain loops over clever one-liners.
- **No lambdas or fancy inline tricks** to save lines. Fewer lines is not the goal.
- **Few comments.** None on functions or simple logic; a short one only where the logic is not obvious (an exception, a workaround).
- Standard library first; add a dependency only when it clearly earns its place, pin it in `requirements.txt`, and remove the ones no longer used.
- **Everything logs** through `get_logger(name)` from `utils.py` (action, metric, time). Every number that will appear in the paper must be traceable to a log line or an audit file (CSV in `data/`).
- Polite access to remote services: a pause between pages, retries with a growing pause, a timeout, a generic User-Agent (never the user's e-mail).

## 4. Figures

- Saved to `images/` as **svg and png, dpi 200**, with `bbox_inches='tight'`; `svg.fonttype = 'none'`.
- Drawn at print size: 16 cm (6.3 in) wide for a single column, 9 to 10 pt, so they are inserted at 100%. **The figure font is the body font of the journal template** (Times New Roman for Disciplinarum Scientia; Arial or Helvetica, 8 to 12 pt, for Springer journals such as Scientometrics); if the template changes, change the font in the figure code and regenerate. No title inside the picture.
- Rougier, Droettboom and Bourne (2014), *Ten Simple Rules for Better Figures*: no chart junk, top and right spines off, light grid behind the data, no in-figure titles (the caption carries the message), colorblind-safe palette, few legend entries, `layout='constrained'`.
- Follow the dataviz skill for color and marks. Open every PNG with vision before using it.
- UML and other diagrams are drawn in code (e.g. `paper/diagrams.py` with matplotlib), never hand-drawn or Mermaid.

## 5. Documentation

- **Each stage has its methodology doc** in `docs/NN_stage.md`, not in the code. It is written to become the paper's methodology: what was done, why, tables of issues with counts and ids, decisions and the alternatives rejected.
- When a better solution replaces an old one, keep the old one's logged results in the doc, to defend the change and compare.
- Each doc ends with an **environment block**: Python and main library versions, run date, machine (CPU, RAM, OS). Structured, not prose.
- A doc section added later says when and how it was run.

## 6. Running notebooks

- Execute with `jupyter nbconvert --execute --inplace NN_stage.ipynb` so outputs are saved, or with `scripts/run_cells.py` when only new cells should run (section 2).
- Edit notebook cells as JSON or with NotebookEdit; keep the existing formatting.

## 7. Git

- **Every meaningful step is a commit**, with Luiz as author (the repo's git config). Never push.
- Conventional subject in the imperative with a capital letter: `feat: Add …`, `fix: …`, `docs: …`, `chore: …`, then a short body that explains the why.
- Code and its methodology doc go in the same commit; paper text in its own.
- Stage only the files you changed; leave the user's untracked files and unrelated edits alone.
