# ASTAS - Topic modeling of the Nanosciences theses and dissertations

Second stage of ASTAS (AI-Driven Scientometrics Trend Analysis System). The first stage (repo `astas-minimal`, paper "An automated pipeline from a digital library to a structured database") harvested and cleaned the TEDE digital library of Universidade Franciscana (UFN). It ended with a finding: author keywords are too sparse to describe what the program studies.

This repo finds the research topics of the Nanosciences graduate program (PPGNano) in the abstracts, compares topic models with quantitative metrics, picks one, and places its topics in the global landscape with the OpenAlex topic classifier and API. The plan and the literature behind every choice are in `docs/00_research_design.md`.

## Data

- `data/astas.duckdb`: copy of the pipeline output (snapshot of 13 and 14 November 2026), table `paper`, one row per work. Schema in `astas-minimal/schema.md`.
- The TEDE OAI-PMH endpoint declared 1116 records; after cleaning and deduplication they became 1085 works of five programs.
- Case study: collection 280 (Nanociências). The 267 entries shown by TEDE are 244 works (180 dissertations, 64 theses, defended from 2008 to 2026, 2 without a date).
- All 244 have an English abstract (median 342 words) and 243 a Portuguese one. Titles exist only in Portuguese.
- `data/raw_records.jsonl`: the raw harvest, same as in the pipeline.

A running notebook kernel keeps a lock on the DuckDB file, so open it with `duckdb.connect(path, read_only=True)`.

## Stages

One notebook per stage; each reads what the previous one wrote. Methodology of each stage in `docs/`, shared helpers in `preprocess.py`, `topic_words.py`, `model_runs.py`, `figure_style.py`, `llm.py` (cached calls to the local models) and `utils.py`.

| Notebook | What it does |
|---|---|
| 01_explore_database | First look at the database (exploration, not a stage) |
| 02_corpus | English and Portuguese abstracts of the 244 works, tokenized |
| 02b_fulltext | Introduction and conclusion from the PDFs, a third input |
| 03_topic_models | LDA, NMF, BERTopic (k-means, HDBSCAN, HDBSCAN with outlier reduction), Top2Vec and FASTopic over a grid of settings and 5 seeds, on the three inputs |
| 04_topicgpt | TopicGPT with a local language model served by Ollama |
| 05a_reference_corpora | External reference corpora for coherence |
| 05b_evaluation | Same measures for every model, choice of settings, frozen model (rules v1 and v2) |
| 05c_improvements | Independent checks: tuned BERTopic variant, full-text bodies, bootstrap, inputs on the same works |
| 06a_openalex_tags | OpenAlex topic of each work (API and local classifier) |
| 06b_local_global | Local topics against OpenAlex: crosswalk, meaning, agreement |
| 06c_trends | Local topics against the world and Brazil over time |
| 07_final_topics | Labels, topics over time, supervisors, topic cards |
| 08_llm_validation | Prototype validation: expert reading of all titles and reassignment of the works by label with two local models |
| 09_facets | Nanosystem, application and methods of each work, extracted by a local model with a quote as evidence |
| 10_synthesis | Every grouping (topic models, OpenAlex, LLM labels and facets, metadata) on one agreement scale; abstract and full text combined |

## Requirements

Tested on an i7-13700 with an RTX A4000 (16 GB), WSL2 with 7.8 GB of RAM, Python 3.12.16.

```bash
pip install -r requirements.txt
```

Torch with CUDA runs the embeddings and the OpenAlex topic classifier, a fine-tuned Qwen3-8B (github.com/ourresearch/openalex-topic-classification). It needs about 25 GB in bf16, so on 16 GB it is loaded in 8 bits. `transformers` stays below version 5 because the classifier code requires it.

The OpenAlex API key goes in `.env` as `OPENALEX_API_KEY`; it is needed only when an answer is not already saved in `data/`. Ollama serves the local language model at `localhost:11434`.
