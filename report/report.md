# Topic models, OpenAlex and language models on the PPGNano theses: full report

*Status on 2026-11-21. Replaces the report of 2026-11-20. Every number comes from the notebooks; details and decisions per stage in `docs/` (00 to 10).*

## 1. The question and the answer in one paragraph

Can a computer describe what a small graduate program studies, place it in the world's research and follow it over time, using only free tools and the program's own records? Yes, with care. Topic models on the 244 English abstracts give a reproducible map of 10 research lines (NMF, chosen by a fixed rule). A free local copy of the OpenAlex classifier places every work in the world's taxonomy (same topic as the paid API for 96% of the works). Local language models label the lines, check them, and add a second view by nanosystem, application and method. All views agree only moderately with each other (adjusted mutual information 0.3 to 0.7), and that disagreement is itself the main finding: the program's own lines are research groups that combine a kind of nanostructure, a use and a method, while OpenAlex sorts by discipline. Over time, the program's subjects follow the arrival and departure of supervisors more than the world's trends.

![Pipeline](../images/diagram1_graphical_abstract.png)

## 2. Data used

| Data | Works | Used for |
|---|---|---|
| English abstract | 244 | main input of all models; OpenAlex classifier; labels; facets |
| Portuguese abstract | 243 | second input (language check) |
| PDF introduction + conclusion (pymupdf4llm, heading rules) | 238 | third input; same-works comparison |
| PDF body, introduction to end of conclusion | 239 | independent check; combined vectors |
| Portuguese title, English keywords | 244, 236 | labels, facets, OpenAlex classifier |
| Supervisors, co-supervisors, committees, year | 244 | trends, supervisor test, people network |

No retrieval-augmented generation (RAG) is used: each prompt holds the text it needs (one abstract, or the titles of one topic).

## 3. The topic models (docs 03 to 05c)

Seven models from five families (LDA, NMF, BERTopic with k-means, with HDBSCAN and with outlier reduction, Top2Vec, FASTopic) on a grid of settings with 5 seeds, plus TopicGPT with a local 14-billion-parameter model, on three inputs: 753 runs.

![Models](../images/fig01_measures_by_topics.png)

- **Rule v2** (fixed after a code review, no manual step): NMF wins on every input, and the English abstracts win across inputs (mean rank 1.50, full text 2.00, Portuguese 2.50). **Frozen model: NMF, 10 topics, English abstracts** (stability between seeds 0.996).
- NMF is first in all 15 variants of the ranking (each criterion left out, two tie rules).
- **BERTopic** is close (second with outlier reduction) and best on two independent checks: it groups the full-text bodies best at equal K, and it is the most robust to resampling the works (bootstrap ARI 0.45 against 0.39 for NMF).
- **TopicGPT** (local) ranks last: 73 to 133 broad, discipline-level labels that change with the reading order.
- **The choice of 10 topics is close to noise**: 10 and 15 differ by 0.0004 in coherence. K=15 gives a topic of its own to a small line (nanotechnology and society) that K=10 merges into carbon nanotubes.

## 4. Language and full text (docs 05, 05c, 10)

- Portuguese and English abstracts give similar maps (AMI 0.57 between their NMF models).
- On the 238 works with both, the introduction and conclusion give slightly better topics (mean rank 1.58 against 1.75), but 6 works lack them and the chosen settings move when one work is added.
- **Abstract and full text combined** in one multilingual vector space (BGE-M3): k-means on the combined vectors beats the same k-means on abstracts alone on every independent measure (separation 0.070 vs 0.044, stability 0.53 vs 0.39, closer to supervisors and to OpenAlex). Mixing works in vector space; mixing languages in a bag of words does not.

## 5. Validation of topics and labels (docs 07, 08)

A prototype of the human validation planned for the dissertation, done with language models:

- **Expert reading of all 244 titles** (Claude as nanoscience reviewer): 203 works (83%) fit the theme of their topic. Topic 6 (carbon nanotubes) is the most mixed: it hosts 6 works on nanotechnology and society.
- **Labels v1** (from 3 titles): 2 of 10 fit their topic, 3 miss it. **Labels v2** (from up to 15 titles): 6 fit, 4 partly, none miss.
- **Reassignment test**: given only the 10 labels, two local models put 68 to 70% of the works back in their NMF topic (kappa 0.65 to 0.66; v1 labels 64 to 68%). The topics the reader found mixed are the ones the models reassign worst (Spearman 0.60).

| Topic (label v2) | Works | Fit (reader) | Recall by label |
|---|---|---|---|
| Nanocarriers for drug delivery in animal models | 43 | 36 | 0.71 |
| Topical formulations with nanocapsules for drug delivery | 33 | 30 | 0.61 |
| Studies on carbon nanotubes synthesis and properties | 31 | 20 | 0.42 |
| Nanomaterials for pollutant removal in water treatment | 25 | 21 | 0.92 |
| Interaction of graphene with molecules and functionalization studies | 24 | 20 | 0.71 |
| Development and evaluation of nanostructured systems with essential oils | 23 | 20 | 0.76 |
| Nanocomposite materials for medical and radiation applications | 22 | 17 | 0.55 |
| Nanostructured formulations for inflammation and disease treatment | 17 | 16 | 0.76 |
| Analysis of gene expression and biological pathways in cancer | 13 | 11 | 0.85 |
| Development and characterization of liposomal formulations | 13 | 12 | 0.88 |

## 6. Facets: nanosystem, application, method (doc 09)

Each work's record (title, keywords, abstract) is read by a local model that picks its main nanosystem (10 classes), main application (12) and methods (8), quoting the text as evidence. A second model agrees on the nanosystem with kappa 0.85 and on the application with 0.73; a hand check of 30 works found the nanosystem plausible in 30 and the application right in 25 (1 wrong, 4 undecidable from the title). The first full run failed (the classes were only in the output schema, not in the prompt) and was redone.

![Facets over time](../images/fig07_facets_by_period.png)

The program moved from carbon nanotubes (19 works in 2008 to 2014, then 3 and 1) and polymeric nanocapsules toward lipid nanocarriers, nanoemulsions (0, 12, 13) and composite biomaterials (2, 9, 18), and from studying properties (18, 4, 0) toward uses such as water treatment (4, 6, 12).

## 7. OpenAlex and the world (doc 06)

- The local OpenAlex classifier (8-bit, 8.3 GB of graphics memory, 81 s) matches the paid API on 235 of 244 works. One API key, waiting for the daily reset when needed; about US$2.5.
- The 244 works spread over 92 OpenAlex topics in 17 fields; there is no nanoscience field.
- **Program vs world:** Spearman 0.49 (p = 0.15) between the change of each line and of its world footprint; Brazil vs world 0.83. No evidence that the program follows the world.
- **Supervisors:** the expected change from each supervisor's own topic mix reproduces the observed change (0.94). Only 7 supervisors were active in both the first and last period, so this says the change comes from supervisor turnover; it is a decomposition, not a prediction.

![Trends](../images/fig04_trends.png)

## 8. Everything on one scale (doc 10)

![All groupings](../images/fig06_groupings_ami.png)

- Topic models agree with each other at 0.5 to 0.7, whatever model, language or text.
- The LLM label reassignment agrees with NMF as much as another topic model does (0.52).
- OpenAlex agrees with every local grouping at only about 0.3, the same level as the supervisors.
- The LLM nanosystem facet follows the topics (0.44) more than the application facet (0.32).
- Committees cut across subjects (people network 0.09), and the repository's research-line field carries almost no subject information (0.04).

## 9. Is topic modeling the best approach?

For this purpose, **as the backbone yes, alone no.**

| Approach | Gives | Weakness | Role |
|---|---|---|---|
| Topic modeling (NMF) | the program's own lines, without a prior scheme; reproducible and measured | one partition mixes nanosystem, use and method; labels need people | backbone |
| OpenAlex classifier | the world's taxonomy; trends | no nanoscience field; 92 topics for 244 works | placement in the world |
| LLM labels | readable names | narrow or wrong without enough titles | naming, checked by reassignment |
| LLM facets | separate axes, with evidence | class lists are ours; not validated by people | second view, trends by material and use |
| Metadata | supervisors, people | committees cross subjects; research-line field empty of subject | explanation of change |

## 10. Path for the dissertation

1. **Artigo 2 (this paper, now):** topic models + OpenAlex + LLM validation prototype + facets, as in the paper draft.
2. **Human validation (dissertation chapter):** the program's members repeat the two steps of notebook 08 on the cards in `validation/` (fit of each work, fit of each label; reassignment of a sample by label), and check a sample of facets. The measures (fit share, recall, kappa) compare people with the models.
3. **Choose K with people:** show the K=10 and K=15 maps to the members; the nanotechnology-and-society line decides whether the finer map is worth it.
4. **Revise the facet lists with the members**, then rerun notebook 09 (80 minutes) and the synthesis (seconds).
5. **Apply to the other programs** in the ASTAS database (1,085 works in 5 collections): the pipeline runs unchanged per collection.
6. **Optional:** a vector map on abstract + full text, now that the fusion test shows it helps.

## 11. Honest limits

244 works and small counts per period; topic quality judged by measures, models and one model acting as reviewer, not by people; the choice of K inside the noise of coherence; facet classes defined by this project; the full-text check and the combined vectors use the same encoder as the vector models.

Numbers: `data/chosen_settings_v2.csv`, `data/final_model.json`, `data/expert_review_prototype.csv`, `data/label_reassignment_summary.csv`, `data/facets.jsonl`, `data/facets_agreement.csv`, `data/synthesis_ami.csv`, `data/synthesis_fusion.csv`, `data/facet_trends.csv`, `data/trends_by_topic.csv`, `data/trends_supervisors.csv`.
