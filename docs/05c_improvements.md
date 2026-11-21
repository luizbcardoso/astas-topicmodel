# 05c Improvements and independent checks

Notebook `05c_improvements.ipynb`, run after notebooks 05b and 06b. It writes no file of earlier stages: on the first run, `scores_runs.csv`, `scores_settings.csv`, `chosen_settings.csv`, `final_model.json`, `llm_ratings.jsonl`, `runs_en.jsonl` and `openalex_agreement.csv` had the same MD5 before and after. Inputs: `data/corpus_en.jsonl`, `data/corpus_fulltext.jsonl`, `data/embeddings_bge_m3_en.npy`, `data/embeddings_specter2_en.npy`, `data/reference_en.jsonl`, the runs of notebooks 03 and 04, `data/chosen_settings_v2.csv` (or `data/chosen_settings.csv`), `data/scores_runs.csv`, `data/final_model.json`, `data/llm_ratings.jsonl`, the OpenAlex tags of 06a, `data/fulltext_sections.jsonl`. Outputs:

| File | Content |
|---|---|
| `data/runs_en_improved.jsonl` | runs of BERTopic HDBSCAN+outliers with UMAP at 5 and 10 neighbours, format of notebook 03 |
| `data/scores_runs_improved.csv`, `data/scores_settings_improved.csv` | scores of the tuned variant (5, 10 and 15 neighbours), measures of 05b |
| `data/llm_ratings_improved.jsonl` | new ratings (the 05b cache is read, not written) |
| `data/ranks_en_improved.csv`, `data/ranks_en_improved_sensitivity.csv` | English ranking with the tuned variant and its sensitivity |
| `data/openalex_agreement_improved.csv` | AMI with OpenAlex and ARI with the frozen run, every chosen English setting |
| `data/embeddings_bge_m3_body.npy`, `data/embeddings_bge_m3_body_ids.json` | BGE-M3 vectors of the bodies and their work ids |
| `data/fulltext_check.csv`, `data/fulltext_check_by_k.csv` | check of the partitions against the bodies |
| `data/bootstrap_stability.csv` | bootstrap stability |
| `data/inputs_same_works.csv` | the three inputs on the works of the full-text input |

## Design of the notebook (revised 2026-11-20, for the rerun after the bug-fix round)

- **Rule version.** The chosen settings are read from `data/chosen_settings_v2.csv` when it exists (rule v2 of 05b), otherwise from `data/chosen_settings.csv` (rule v1), and every rule applied here follows the same version: setting choice (v2 adds at least 5 effective topics), ranking (v1: nine criteria, ties take the lowest rank; v2: the three coherence measures as one criterion, coverage, diversity, silhouette and supervisor AMI over all 244 works, stability, rating, ties take the average rank) and the input rule (v2: only models covering at least 90% of the works are input candidates).
- **Experiment 1 keeps only what the main grid lacks.** Notebook 03 now runs 'BERTopic HDBSCAN+outliers' (UMAP 15 neighbours) in its main grid, so 05c runs only UMAP at 5 and 10 neighbours (60 runs). With the 15-neighbour runs of 03 they form the model 'BERTopic HDBSCAN+outliers, tuned UMAP' (setting 'min size=X, nn=Y'), chosen by the rule of 05b and added to the English ranking; if the rule picks the 15-neighbour setting, the tuned model is the main-grid model and no row is added. If the main grid has no +outliers runs, 05c runs all three neighbour values, as on the first run.
- **Score check.** The seed-0 runs of the chosen NMF and BERTopic HDBSCAN settings are scored again with the copied functions of 05b (including the v2 measures over all works) and compared with `scores_runs.csv`.
- **Frozen run.** The ARI is taken against the run of `data/final_model.json`, whichever it is.
- **Body vectors** are computed again whenever the list of works with a body differs from the saved id list (219 on the first run, 239 after the fixes of 02b).
- **Bootstrap** covers every chosen English model except Top2Vec and TopicGPT, plus the tuned variant when it differs from the main grid.

## Results of the rerun (2026-11-20, rule v2, final data)

Run after the rerun of notebooks 02 to 05b, with the full-text input of 238 works and 239 bodies (work 1314, notebook 02b). Rule v2 throughout. The score check gave back `scores_runs.csv` exactly (largest difference 0 over 11 measures, NMF K=10 and BERTopic HDBSCAN min size 6, seed 0).

### Experiment 1: UMAP neighbours for BERTopic HDBSCAN+outliers

60 runs (5 and 10 neighbours) joined the 30 of the main grid (15 neighbours): 39.7 works reassigned per run on average (0 to 88). With the v2 setting rule, 8 of the 18 settings are eligible, and the rule chose **min size=8, nn=5**: 8.8 topics (6.98 effective), NPMI 0.055, diversity 0.798, stability 0.518; rater alpha 0.36 over 39 distinct lists. It differs from the main-grid setting (min size 6, 15 neighbours), so it was added to the English ranking as a ninth model.

| Model (English) | Mean rank (rule v2) |
|---|---|
| NMF K=10 | **2.83** |
| BERTopic HDBSCAN+outliers min size 6 | 3.81 |
| BERTopic HDBSCAN+outliers, tuned UMAP (min size 8, nn 5) | 4.02 |
| BERTopic k-means K=12 | 4.74 |
| Top2Vec min size 10 | 4.88 |
| BERTopic HDBSCAN min size 6 | 4.93 |
| FASTopic K=12 | 5.74 |
| LDA K=5 | 6.40 |
| TopicGPT | 7.64 |

Tuning UMAP did not help: the tuned variant ranks below the default one. NMF is first in all 15 sensitivity variants (ties by lowest rank; each criterion left out, with both tie methods). On the first data, under rule v1, the first three models were within 0.22 of each other; with the corrections and rule v2, NMF leads by about one rank.

**Agreement with OpenAlex and with the frozen run** (`data/openalex_agreement_improved.csv`, mean over seeds):

| Model | AMI subfield | AMI topic | ARI to NMF K=10 seed 0 |
|---|---|---|---|
| NMF K=10 | 0.298 | 0.318 | 0.998 |
| BERTopic k-means K=12 | 0.329 | 0.360 | 0.382 |
| BERTopic HDBSCAN min size 6 | 0.349 | 0.369 | 0.257 |
| BERTopic HDBSCAN+outliers min size 6 | 0.288 | 0.317 | 0.319 |
| BERTopic HDBSCAN+outliers, tuned UMAP | 0.291 | 0.303 | 0.290 |
| FASTopic K=12 | 0.285 | 0.295 | 0.340 |
| TopicGPT | 0.248 | 0.237 | 0.145 |
| Top2Vec min size 10 | 0.231 | 0.227 | 0.208 |
| LDA K=5 | 0.221 | 0.223 | 0.254 |

### Experiment 2: full texts as an independent check

239 works have a body (median 13,987 words, 4,413 to 51,241; 213 in Portuguese, 26 in English), 3,873 chunks of about 1,000 words (16.2 per work), embedded in 941.8 s. Measures as below (silhouette in the body space; share of the 10 nearest bodies with the same topic, against 100 label permutations).

| Model (setting) | Works | Topics | Silhouette body | Neighbours same topic | Chance | Lift | Kappa |
|---|---|---|---|---|---|---|---|
| LDA (K=5) | 239 | 5 | 0.044 | 0.616 | 0.228 | 0.388 | 0.502 |
| NMF (K=10) | 239 | 10 | 0.055 | 0.526 | 0.111 | 0.416 | 0.467 |
| BERTopic k-means (K=12) | 239 | 12 | 0.066 | 0.508 | 0.089 | 0.419 | 0.460 |
| FASTopic (K=12) | 239 | 12 | 0.038 | 0.451 | 0.084 | 0.367 | 0.400 |
| BERTopic HDBSCAN (min size 6) | 201 | 8.6 | 0.113 | 0.701 | 0.224 | 0.478 | 0.627 |
| BERTopic HDBSCAN+outliers (min size 6) | 239 | 8.6 | 0.086 | 0.668 | 0.221 | 0.447 | 0.584 |
| BERTopic HDBSCAN+outliers, tuned UMAP | 239 | 8.8 | 0.070 | 0.634 | 0.206 | 0.428 | 0.548 |
| Top2Vec (min size 10) | 239 | 4.2 | 0.114 | 0.815 | 0.380 | 0.435 | 0.703 |
| TopicGPT | 239 | 50.3 | −0.185 | 0.178 | 0.052 | 0.127 | 0.133 |

Every partition groups the bodies far above chance (z from 22.7 to 63.6). At equal K (`fulltext_check_by_k.csv`), BERTopic k-means has the highest lift at every K from 5 to 30 (0.464 at K=5, 0.483 at K=8, 0.451 at K=10, 0.324 at K=30) and NMF is second at every K (0.456, 0.439, 0.416, 0.308), ahead of FASTopic and LDA. The final NMF K=10 (lift 0.416) is close to BERTopic k-means K=12 (0.419). Removing the outliers lowers the body silhouette of BERTopic HDBSCAN from 0.113 to 0.086: the reassigned works fit their topic least. The caveat below (same encoder BGE-M3 for bodies and for the embedding models) still holds and favours the embedding models.

### Experiment 3: bootstrap stability

| Model | Bootstrap ARI mean | 2.5% | 97.5% | Seed stability (05b) |
|---|---|---|---|---|
| BERTopic k-means K=12 | **0.454** | 0.367 | 0.549 | 0.699 |
| BERTopic HDBSCAN+outliers min size 6 | 0.421 | 0.346 | 0.492 | 0.484 |
| NMF K=10 | 0.394 | 0.282 | 0.516 | 0.996 |
| LDA K=5 | 0.348 | 0.184 | 0.518 | 0.324 |
| BERTopic HDBSCAN+outliers, tuned UMAP | 0.334 | 0.193 | 0.441 | 0.518 |
| FASTopic K=12 | 0.295 | 0.252 | 0.360 | 0.330 |
| BERTopic HDBSCAN min size 6 | 0.270 | 0.151 | 0.334 | 0.402 |

NMF's seed stability (0.996) says almost nothing about its robustness to the sample (0.394): its start is close to deterministic. Under resampling every model keeps a third to a half of its partition, and the intervals of the first five models overlap. BERTopic HDBSCAN left 63.9 works out per resample on average.

### Experiment 4: the three inputs on the same 238 works

Runs of the chosen v2 settings restricted to the 238 works of the full-text input; coverage, silhouette, stability and supervisor AMI recomputed there (left-out works as one group, as in rule v2), coherence, diversity and ratings kept.

| Input | Winner | Coverage | Diversity | Silhouette (all) | Stability | Rating | Supervisor AMI (all) | Mean rank across inputs |
|---|---|---|---|---|---|---|---|---|
| English abstracts | NMF K=10 | 1.000 | 0.852 | 0.059 | 0.995 | 2.500 | 0.321 | 1.75 |
| Portuguese abstracts | NMF K=20 | 0.996 | 0.832 | 0.023 | 0.722 | 2.415 | 0.323 | 2.67 |
| Introduction and conclusion | NMF K=15 | 1.000 | 0.891 | 0.063 | 0.905 | 2.593 | 0.315 | **1.58** |

On the same works the introduction and conclusion win narrowly (1.58 against 1.75), on diversity, silhouette and rating; over the 244 works (05b) the English abstracts win (1.50 against 2.00), because 6 works have no usable full text. Model by model the full text is the best input for NMF, BERTopic k-means, BERTopic HDBSCAN and HDBSCAN+outliers, the English abstracts for LDA and FASTopic, and Top2Vec ties. So the full text gives slightly better topics when it exists, but not for every work, and its chosen settings change with one work more or less (05b). The frozen model stays on the English abstracts: it covers every work, is the input of the OpenAlex classifier, and the difference on equal ground is small.

## Results of the first run (2026-11-20, data before the bug-fix round, rule v1, superseded)

These numbers come from the corpus, runs and rule v1 in force on 2026-11-20 before the corrections; the rerun above replaces them. On that run the +outliers variant was not yet in notebook 03, so the model was called 'BERTopic HDBSCAN+outliers' and all 90 runs (5, 10 and 15 neighbours) were made here.

### Experiment 1: BERTopic HDBSCAN with outlier reduction

**Why.** On the English abstracts BERTopic HDBSCAN left 25 works out (coverage 0.898) and coverage counts them against it. A practitioner would use BERTopic's own remedy and would also try fewer UMAP neighbours on 244 works.

**What.** The model of notebook 03 (same BGE-M3 vectors, UMAP 5 dimensions, cosine, minimum distance 0, HDBSCAN by excess of mass, class-based TF-IDF over the fixed shared vocabulary of 2,448 tokens), then `reduce_outliers(strategy='embeddings')` with threshold 0 (each outlier goes to the topic whose embedding is nearest) and `update_topics` with the same fixed vocabulary and 25 top words. Grid: minimum group size 4, 6, 8, 10, 12, 15 × UMAP neighbours 5, 10, 15 × seeds 0 to 4 = 90 runs in 25 s. Every run reached coverage 1.0; 39.9 works were reassigned per run on average (0 to 88).

**Same measures.** The measure functions of 05b are copied unchanged. Two runs already scored by 05b (NMF K=15 seed 0, BERTopic HDBSCAN min size=8 seed 0) were scored again: the largest difference to `scores_runs.csv` over the nine measures is 1.1e-16. The AMI with OpenAlex of the seven models of 05b equals `openalex_agreement.csv`.

**Setting.** All 18 settings reach diversity 0.7; the rule (highest NPMI) chose **min size=10, nn=5**: 6.2 topics (4.29 effective), NPMI 0.074, C_V 0.653, external NPMI 0.041, diversity 0.828, silhouette 0.093, stability 0.698, supervisor AMI 0.249. Ratings: 22 new word lists rated by each model (17 s), rating 2.452 (Qwen 2.4, Gemma 2.5), alpha 0.654 over 23 distinct lists.

**English ranking, 8 models, rule of 05b (ties take the lowest rank).**

| Model | Mean rank |
|---|---|
| NMF K=15 | **2.78** |
| BERTopic HDBSCAN+outliers min size=10, nn=5 | 2.89 |
| BERTopic HDBSCAN min size=8 | 3.00 |
| BERTopic k-means K=12 | 4.11 |
| LDA K=5 | 4.67 |
| FASTopic K=8, Top2Vec min size=10 | 4.89 |
| TopicGPT | 7.11 |

NMF still wins, by 0.11. The margin is within what the method choices move:

- ties ranked by their average: BERTopic HDBSCAN 3.00, NMF 3.06, +outliers 3.17;
- leaving one criterion out (18 variants, both tie methods): NMF first in 9 (in the 2 without diversity tied with BERTopic HDBSCAN+outliers), BERTopic HDBSCAN+outliers in 5 (without NPMI with lowest-rank ties, without stability, without supervisor AMI), BERTopic HDBSCAN in 4 (without coverage, and without NPMI or rating with average ties).

The first three models are in practice tied; NMF is first under the rule fixed in advance and under most variants, and no other model wins more often.

**Agreement with OpenAlex (AMI, mean over seeds) and with the frozen NMF K=15 seed 0 (ARI).**

| Model | AMI subfield | AMI topic | ARI to NMF seed 0 |
|---|---|---|---|
| NMF K=15 | 0.310 | 0.343 | 0.882 |
| BERTopic k-means K=12 | 0.329 | 0.360 | 0.358 |
| BERTopic HDBSCAN min size=8 | 0.296 | 0.306 | 0.181 |
| **BERTopic HDBSCAN+outliers** | **0.252** | **0.267** | **0.169** |
| TopicGPT | 0.312 | 0.312 | 0.117 |
| LDA K=5 | 0.213 | 0.217 | 0.229 |
| FASTopic K=8 | 0.252 | 0.256 | 0.290 |
| Top2Vec | 0.118 | 0.097 | 0.048 |

Reassigning the outliers costs agreement with OpenAlex (0.306 to 0.267 on topics) and the variant shares little with the NMF map.

### Experiment 2: full texts as an independent check

**Bodies.** 219 works have a body (introduction to the end of the conclusion, notebook 02b): median 14,028 words (4,413 to 69,405), 192 in Portuguese and 27 in English. Each body is split into chunks of 1,000 words (a last piece under 500 words joins the previous chunk), 3,547 chunks (16.2 per work), embedded with BGE-M3 ('BAAI/bge-m3', max_seq_length 8192, normalized; 882.5 s on the A4000); a work gets the normalized mean of its chunks.

**Measures.** For every run of the chosen English settings, over the works with a body that the run assigns: silhouette in the body space (cosine), and the share of each work's 10 nearest neighbours in the body space that share its topic, against the mean of 100 label permutations (seed 0), which keep the topic sizes. Lift = share − chance; kappa = lift / (1 − chance). Few large topics have a high chance level; kappa favours them, the raw lift less so.

| Model (setting) | Works | Topics | Silhouette body | Neighbours same topic | Chance | Lift | Kappa |
|---|---|---|---|---|---|---|---|
| LDA (K=5) | 219 | 5 | 0.044 | 0.617 | 0.223 | 0.394 | 0.508 |
| NMF (K=15) | 219 | 15 | 0.040 | 0.425 | 0.073 | 0.352 | 0.380 |
| BERTopic k-means (K=12) | 219 | 12 | 0.063 | 0.494 | 0.090 | 0.404 | 0.444 |
| FASTopic (K=8) | 219 | 8 | 0.038 | 0.508 | 0.129 | 0.380 | 0.436 |
| BERTopic HDBSCAN (min size=8) | 197 | 6 | 0.106 | 0.797 | 0.348 | 0.448 | 0.692 |
| BERTopic HDBSCAN+outliers | 219 | 6.2 | 0.044 | 0.722 | 0.318 | 0.403 | 0.595 |
| Top2Vec (min size=10) | 219 | 2.4 | 0.136 | 0.913 | 0.752 | 0.161 | 0.684 |
| TopicGPT | 176 | 41.7 | −0.120 | 0.211 | 0.050 | 0.161 | 0.171 |

Every partition of the abstracts groups the bodies far above chance (z from 15.6 to 56.8), so the topics are not artefacts of the abstracts. Because chance and lift depend on the number of topics, the four models with fixed K were also compared at every K of the grid (`fulltext_check_by_k.csv`). Lift:

| K | BERTopic k-means | NMF | FASTopic | LDA |
|---|---|---|---|---|
| 5 | 0.455 | 0.434 | 0.400 | 0.395 |
| 8 | 0.473 | 0.413 | 0.380 | 0.276 |
| 10 | 0.440 | 0.389 | 0.362 | 0.249 |
| 12 | 0.404 | 0.366 | 0.348 | 0.246 |
| 15 | 0.394 | 0.352 | 0.324 | 0.196 |
| 20 | 0.354 | 0.324 | 0.291 | 0.173 |
| 25 | 0.316 | 0.307 | 0.268 | 0.123 |
| 30 | 0.294 | 0.279 | 0.260 | 0.101 |

At equal K, BERTopic k-means groups the bodies best and NMF second at every K, ahead of FASTopic and LDA. Removing the outliers lowers the body silhouette of BERTopic HDBSCAN from 0.106 to 0.044 and its kappa from 0.692 to 0.595: the reassigned works are the ones that fit their topic least. No figure was drawn: the chance level differs so much between models that a plot of raw shares misleads, and the tables carry the comparison.

**Caveat.** The bodies are embedded with BGE-M3, the encoder whose abstract vectors BERTopic, Top2Vec and FASTopic clustered. The check is independent of the texts the models read, but not of the encoder, which may favour the embedding models; NMF and LDA never saw BGE-M3.

### Experiment 3: bootstrap stability

**Why.** NMF's NNDSVDA start is almost deterministic, so its seed stability (0.842) says little about how much its topics depend on the works sampled.

**What.** For six models at their chosen English setting, 20 bootstrap resamples of the 244 works (with replacement, resample seed i), model seed fixed at 0 so only the data change. Each model is fitted on the resample and assigns all 244 works: NMF and LDA by 'transform' on the full-corpus TF-IDF and count matrices over the shared vocabulary; BERTopic by 'transform' with the BGE-M3 vectors (HDBSCAN may leave works out, counted as group −1; the +outliers variant then reduces them by embedding); FASTopic by 'transform' with the BGE-M3 vectors. The partition is compared with the full-data partition of seed 0 (ARI over 244 works). The full-data refit equals the saved seed 0 run for every model (ARI 1.000).

| Model | Bootstrap ARI mean | 2.5% | 97.5% | Seed stability (05b) |
|---|---|---|---|---|
| BERTopic k-means K=12 | **0.454** | 0.367 | 0.549 | 0.699 |
| NMF K=15 | 0.381 | 0.313 | 0.459 | 0.842 |
| LDA K=5 | 0.355 | 0.257 | 0.473 | 0.301 |
| FASTopic K=8 | 0.355 | 0.266 | 0.425 | 0.322 |
| BERTopic HDBSCAN min size=8 | 0.320 | 0.207 | 0.526 | 0.741 |
| BERTopic HDBSCAN+outliers | 0.244 | 0.111 | 0.498 | 0.698 |

Under resampling every model keeps about a third to a half of its partition. NMF's seed stability overstates its robustness (0.842 against 0.381), but NMF stays second; the HDBSCAN models, which looked stable across seeds, are the least stable across samples (52.8 works left out per resample by BERTopic HDBSCAN). A resample holds about 63% of the distinct works, so these values are a lower bound of the stability under a smaller change of corpus.

### Experiment 4: the three inputs on the same 196 works

**Why.** The rule of 05b counted coverage over 244 works, and the introduction and conclusion exist for 196, so that input lost coverage by construction.

**What.** Every run of the chosen settings of the three inputs was restricted to the 196 works of the full-text input; coverage (share of the 196 with a topic), silhouette (SPECTER2, same function), seed stability and supervisor AMI were recomputed there. Diversity, ratings and coherence depend only on the topic words and keep their 05b values. The best model per input and the best input were then chosen again by the rules of 05b.

| Input | Winner | Coverage | Diversity | Silhouette | Stability | Rating | Supervisor AMI | Mean rank across inputs |
|---|---|---|---|---|---|---|---|---|
| English abstracts | NMF K=15 (2.33) | 1.000 | 0.830 | 0.029 | 0.849 | 2.433 | 0.324 | 2.00 |
| Portuguese abstracts | NMF K=20 (2.33) | 1.000 | 0.832 | 0.032 | 0.743 | 2.410 | 0.314 | 2.17 |
| Introduction and conclusion | BERTopic HDBSCAN min size=12 (2.44) | 0.835 | 0.939 | 0.245 | 0.885 | 2.533 | 0.212 | **1.67** |

On equal ground the introduction and conclusion still win, now by a larger margin (1.67 against 2.00; in 05b 1.67 against 1.83): the winners within each input do not change, and the full-text winner still wins on diversity, silhouette, stability and rating while its coverage is the lowest (0.835). Model by model, over the same six criteria, no input dominates: the English abstracts are best for NMF (1.67) and Top2Vec (1.33), and tie with the Portuguese for FASTopic (1.50); the Portuguese abstracts for BERTopic k-means; LDA and BERTopic HDBSCAN tie between Portuguese and full text. The override of 05b (NMF on the English abstracts) therefore keeps its stated reason, the usefulness of 15 topics covering every work, and not a better score.

## Environment

- Date: 2026-11-20 (first run, then the rerun on the corrected data)
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 11 GB RAM and 12 GB swap
- Python 3.12.16; torch 2.15.0; sentence-transformers 5.7.0 (BAAI/bge-m3); bertopic 0.17.4; umap-learn 0.6.0; hdbscan 0.8.44; fastopic 1.0.1; topmost 1.0.2; scikit-learn 1.9.1; gensim 4.4.0; krippendorff 0.9.0; pandas 3.1.1; numpy 2.5.4; Ollama 0.33.3 with qwen3:14b and gemma4:e4b
- Run time of the first run: 341 s with the body vectors and ratings cached (grid 25 s, bootstrap 299 s, of which FASTopic 239 s); the body vectors took 882.5 s on the first run
