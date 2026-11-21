# 08 Validation of the topics and labels by language models (prototype)

Notebook `08_llm_validation.ipynb`. Inputs: `data/corpus_en.jsonl`, the frozen run (NMF K=10, English abstracts, seed 0), `data/topic_labels_v1.json` (labels from 3 titles) and `data/topic_labels.json` (labels v2, from up to 15 titles, notebook 07). Outputs: `data/expert_review_prototype.csv`, `data/label_reassignment.csv`, `data/label_reassignment_summary.csv`. Model answers are cached in `data/llm_answers.jsonl` (`llm.py`). Run: 2026-11-21.

## Why

The topics and their labels have been judged only by measures (coherence, diversity, stability) and by two models rating word lists, which agreed poorly (alpha 0.24 to 0.32, docs/05). The dissertation plans a validation by people of the program. This notebook is a prototype of that step: it defines the procedure and its measures, run here with language models in place of people, so the human round can follow the same steps and be compared.

## 1. Expert reading of all titles

**What.** Claude (Anthropic), asked to act as a nanoscience reviewer, read the Portuguese titles of all 244 works under their NMF topic on 2026-11-21 and recorded, per topic, the common theme, how many works fit it, which works fall outside, and whether each label names the theme ('fits', 'partial', 'misses'). The judgments are typed in the notebook as data (`data/expert_review_prototype.csv`).

| Topic | Works | Fit the theme | Theme found by reading | Label v1 | Label v2 |
|---|---|---|---|---|---|
| 0 | 23 | 20 | essential-oil and natural-oil nanoformulations against microbes, fungi and pests | fits | fits |
| 1 | 24 | 20 | first-principles simulation of graphene and other 2D nanomaterials with molecules | partial | partial |
| 2 | 43 | 36 | pharmacology and toxicology of nanocarriers in animal and cell models | misses | fits |
| 3 | 33 | 30 | formulation and characterization of nanocapsules and lipid carriers (skin, cosmetics, food) | partial | partial |
| 4 | 17 | 16 | Amazonian and other plant extracts (açaí, tucumã, olive) in nanoformulations | misses | fits |
| 5 | 13 | 11 | bioinformatics and health informatics | partial | partial |
| 6 | 31 | 20 | carbon nanotubes; also hosts 6 works on nanotechnology and society, 2 on information systems, 2 on organic synthesis | partial | partial |
| 7 | 13 | 12 | liposomes | partial | fits |
| 8 | 25 | 21 | adsorption and photocatalysis for pollutant removal | fits | fits |
| 9 | 22 | 17 | inorganic and polymer nanocomposites and biomaterials (radiation shielding, bone, wound dressings) | misses | fits |

**Results.** 203 of 244 works (83.2%) fit the theme of their topic. Labels v1: 2 fit, 5 partial, 3 miss. Labels v2: 6 fit, 4 partial, none miss. The topics mix three kinds of grouping: a nanosystem (topics 6, 7), an application (8, 9), a method or study design (1, 2, 5). This is the reason for the facets of notebook 09. Two small lines of the program have no topic of their own at K=10: nanotechnology and society (regulation, media, innovation; a topic at K=15) and bioinformatics, which shares topic 5 with cancer studies.

**Limits.** One reader, titles only, and the reader is a language model. The same reader wrote the prompt for labels v2 after this reading, so its judgment of v2 is not blind. The reassignment below does not depend on this reader.

## 2. Reassignment of the works by label

**What.** Each work (Portuguese title and English abstract) is shown with the 10 labels, numbered in topic order; the model answers with one number. Two models: Qwen3-14B, which wrote the labels, and Gemma 4 (e4b), which did not. Temperature 0, reasoning off. If the labels describe their topics, the models put the works back where NMF put them. Measures against the NMF topic: accuracy, Cohen's kappa, AMI; per topic, recall (share of its works put back, mean of the two models).

| Labels | Model | Unparsed | Accuracy | Kappa | AMI |
|---|---|---|---|---|---|
| v1 (3 titles) | Qwen3-14B | 0 | 0.676 | 0.635 | 0.513 |
| v1 (3 titles) | Gemma 4 | 11 | 0.639 | 0.596 | 0.479 |
| v2 (15 titles) | Qwen3-14B | 0 | 0.684 | 0.647 | 0.524 |
| v2 (15 titles) | Gemma 4 | 7 | **0.697** | **0.661** | **0.536** |

The two models agree with each other more than with NMF (kappa 0.76 with labels v1, 0.75 with v2; same answer for 78 to 79% of the works).

| Topic | Recall v1 | Recall v2 | Expert: fit share | Expert: v1 / v2 |
|---|---|---|---|---|
| 0 essential oils | 0.61 | 0.76 | 0.87 | fits / fits |
| 1 graphene simulation | 0.81 | 0.71 | 0.83 | partial / partial |
| 2 nanocarriers in animal models | 0.58 | 0.71 | 0.84 | misses / fits |
| 3 nanocapsule formulations | 0.85 | 0.61 | 0.91 | partial / partial |
| 4 plant extracts | 0.35 | 0.76 | 0.94 | misses / fits |
| 5 gene expression, informatics | 0.73 | 0.85 | 0.85 | partial / partial |
| 6 carbon nanotubes | 0.58 | 0.42 | 0.65 | partial / partial |
| 7 liposomes | 0.88 | 0.88 | 0.92 | partial / fits |
| 8 water treatment | 0.88 | 0.92 | 0.84 | fits / fits |
| 9 nanocomposites | 0.32 | 0.55 | 0.77 | misses / fits |

**Reading.**
- About two thirds of the works go back to their topic from the label alone (kappa 0.60 to 0.66, "substantial" on the usual scale). The labels carry most of what separates the topics, not all.
- Labels v2 raise the recall of the four topics whose v1 label missed or was too narrow (2, 4, 9, and 0), as the expert reading predicted, but lower it for topics 3 and 6: the broader label of topic 2 ('nanocarriers for drug delivery in animal models') now attracts works of topic 3 (nanocapsule formulations), and the broad label of 6 cannot hold a mixed topic. Overall accuracy rises only by 1 to 6 points.
- The expert fit share and the v2 recall go together across topics (Spearman 0.60, p = 0.07, 10 topics): the topic the reader found most mixed (6) is the one the models put back least.
- The independent model (Gemma) does as well as the model that wrote the labels, so the result is not only a model recognizing its own words.

**Limits.** Labels are shown in a fixed order (position effects were not tested); a model choosing among 10 labels is easier than a person judging a label alone; the agreement is with NMF, which is itself not ground truth.

## What a human round should do (dissertation)

The same two steps with people of the program: (1) each member reads the cards of `validation/` (labels, terms, all titles) and marks, per work, whether it belongs to the theme and, per topic, whether the label fits; (2) members put a sample of abstracts under the labels without seeing the topics. The measures of this notebook (fit share, recall, kappa) then compare people with the models.

## Environment

- Date: 2026-11-21
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 11 GB RAM
- Python 3.12.16; scikit-learn 1.9.1; scipy 1.18.1; pandas 3.1.1; requests 2.34.2; Ollama 0.33.3 with qwen3:14b and gemma4:e4b
- 976 model calls (244 works × 2 label versions × 2 models)
