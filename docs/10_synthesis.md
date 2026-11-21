# 10 Synthesis: every grouping of the works side by side

Notebook `10_synthesis.ipynb`. Inputs: the runs of notebooks 03 and 04, `data/final_model.json`, `data/openalex_api_tags.jsonl`, `data/label_reassignment.csv` (08), `data/facets.jsonl` (09), `data/astas.duckdb` (supervisors, co-supervisors, committee members, research line), the BGE-M3 vectors of the abstracts and of the bodies (03, 05c) and the SPECTER2 vectors (05b). Outputs: `data/synthesis_ami.csv`, `data/synthesis_fusion.csv`, `data/facet_trends.csv`, `images/fig06_groupings_ami`, `images/fig07_facets_by_period`. Run: 2026-11-21 (6 s).

## Why

Luiz asked how topic modeling, the OpenAlex classifier and the LLM labeling relate, and whether every piece of data (PDF text and metadata, together or apart, in one language or two) can be used at once. Each earlier stage gave one way of grouping the 244 works. This notebook puts all of them on one scale and tests the one combination not yet tried: abstract and full text together.

## The groupings (17)

| Source | Grouping | Groups |
|---|---|---|
| Topic models, English abstracts | NMF K=10 (final), NMF K=15, BERTopic k-means K=12, BERTopic HDBSCAN+outliers min size 6 (seed 0) | 10, 15, 12, 11 |
| Topic models, other text | NMF K=20 on the Portuguese abstracts; NMF K=15 on the introduction and conclusion | 20, 15 |
| Vectors, combined text | k-means K=10 on the abstract vectors; on abstract + full-text vectors (below) | 10, 10 |
| OpenAlex classifier (API tags) | primary topic, subfield, field | 92, 45, 17 |
| LLM | reassignment by labels v2 (Qwen3-14B, 08); facets nanosystem and application (Qwen3-14B, 09) | 10, 10, 12 |
| Metadata | main supervisor; repository 'research_line' field; people network communities | 34, 7, 7 |

**People network.** Two works are linked by every person they share as supervisor, co-supervisor or committee member (names compared without case, accents or punctuation; 158 works list co-supervisors, 201 list committee members). 6,643 links; Louvain modularity (networkx 3.7, seed 0) finds 7 communities (58, 53, 41, 39, 29, 22 and 2 works).

**Repository research line.** The field holds CAPES and CNPq area names, not the program's lines: Interdisciplinar 84, Biociências e Nanomateriais 73, 'CNPQ::ENGENHARIAS' 45, Nanociências 33, others 9. It is kept as a check of what the metadata offers.

## Combining abstract and full text

Bags of words cannot mix English abstracts with Portuguese bodies (one concept would become two words; the split seen in the qualification run), but BGE-M3 is multilingual. Each work gets the normalized sum of its abstract vector and its body vector (body: notebook 05c, 239 works; the abstract alone for the other 5), and k-means (K=10, 10 starts, seeds 0 to 4) groups them. The same k-means on the abstract vectors alone is the control. Judged on measures that use neither vector:

| Vectors | Silhouette (SPECTER2) | Stability (ARI between seeds) | AMI with supervisors | AMI with OpenAlex topics | ARI with NMF K=10 |
|---|---|---|---|---|---|
| Abstract only | 0.044 | 0.386 | 0.290 | 0.302 | 0.355 |
| Abstract + full text | **0.070** | **0.533** | **0.351** | **0.327** | **0.420** |

Adding the full text improves every measure: the groups are more separated in an independent space, more stable, closer to the supervisors and to OpenAlex. The two partitions agree only at ARI 0.43, so the body changes the grouping a good deal. The combined k-means is close to NMF on the abstracts (AMI 0.54) and to BERTopic HDBSCAN+outliers (0.71). So the answer to "can PDF and abstract be combined?" is yes, in a multilingual vector space, and it helps a vector-based model; it does not reach the coherence-based comparison of notebook 05b, where word lists are needed (the topic words of a vector clustering would still come from one language). Caveat: the body vectors come from the same encoder as the abstract vectors, and 5 works have no body.

## The matrix (figure 06)

AMI between every pair over the works both cover (at least 237). Main readings, AMI with the final NMF in brackets:

1. **Topic models agree with each other at 0.5 to 0.7** whatever the model, language or text: NMF K=15 (0.69), Portuguese NMF (0.57), full-text NMF (0.56), combined k-means (0.54), BERTopic (0.52, 0.53). The language and the part of the text change the grouping about as much as the model does. The program's structure is found by all of them, with different borders.
2. **The LLM reassignment by labels is as close to NMF (0.52) as another topic model is.** The labels carry most of the structure (docs/08).
3. **LLM facets: nanosystem 0.44, application 0.32.** The topics follow the nanosystem more than the application.
4. **OpenAlex: topic 0.32, subfield 0.29, field 0.27** for NMF, and 0.30 to 0.35 for every topic model. The global taxonomy cuts the program differently from any local grouping. The facets agree with OpenAlex even less (0.20 to 0.31): OpenAlex groups by discipline (pharmacology, materials, environmental science), not by nanosystem.
5. **Supervisors 0.33**, the same level as OpenAlex: who supervises explains the topics as much as the world's taxonomy does (and the trends, docs/06).
6. **People network 0.09 and repository research line 0.04**: committee membership crosses the subjects (members sit on committees of many groups), and the research line field carries almost no information about the subject.

## The facets over time (figure 07)

Share of the works of each period by main application (a) and main nanosystem (b), Qwen3-14B. Numbers in docs/09 and `data/facet_trends.csv`.

## Is "everything combined" viable?

| Data | Used where | Combined with |
|---|---|---|
| English abstract | topic models, facets, OpenAlex classifier, labels | metadata in the facet prompt; full text in the vector fusion |
| Portuguese abstract | topic models (second input) | compared, not combined (bag of words cannot mix languages) |
| PDF introduction and conclusion | topic models (third input) | compared; same-works test (05c) |
| PDF body | independent check (05c); vector fusion (here) | abstract vectors |
| Title (Portuguese), keywords (English) | labels, facets, reassignment, OpenAlex classifier (title) | abstract in one prompt |
| Supervisors, co-supervisors, committee | supervisor agreement, trends composition, people network | compared |
| Year | periods and trends | every grouping |

A single model fed with all of it at once is not the best design: the sources differ in language, length and kind, and a mixture would hide which source drives the result. What works is (1) one main grouping from the text every work has (English abstract), (2) other sources as checks or as separate axes (facets, OpenAlex, metadata), and (3) one common scale to compare them (this matrix). The one useful fusion is in vector space (abstract + full text), which a future vector-based map could adopt.

## Environment

- Date: 2026-11-21
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 11 GB RAM
- Python 3.12.16; scikit-learn 1.9.1; networkx 3.7; duckdb 2.0.0; numpy 2.5.4; pandas 3.1.1; matplotlib 3.11.2
