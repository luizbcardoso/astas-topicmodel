# 05 Evaluation

Notebooks `05a_reference_corpora.ipynb` (external reference corpora) and `05b_evaluation.ipynb` (scores, choices, figures). Inputs: `data/corpus_<input>.jsonl`, `data/runs_<input>.jsonl`, `data/runs_topicgpt.jsonl`, `data/fulltext_sections.jsonl`, `data/openalex_local_tags.jsonl`. Outputs: `data/reference_<input>.jsonl`, `data/reference_openalex_en.jsonl`, `data/embeddings_specter2_en.npy`, `data/llm_ratings.jsonl`, `data/scores_runs.csv`, `data/scores_settings.csv`, `data/chosen_settings.csv`, `data/final_model.json`, `images/fig01_measures_by_topics` and `images/fig02_inputs` (not used in the paper).

## What the first runs taught

The research design fixed seven criteria before any run. The first grid on the English abstracts (2026-11-18 afternoon) showed four problems, and the measures were adjusted before the final runs, without looking at which model they would favor:

1. **Coherence on 244 abstracts is thin.** In 27 thousand tokens most word pairs are rare, so NPMI is noisy and rewards a model for describing its own input. A large external reference brings coherence closer to human judgments (Lau; Newman; Baldwin, 2014; Röder; Both; Hinneburg, 2015), so an external NPMI was added (notebook 05a):
   - English: 18,400 OpenAlex abstracts of articles and reviews, a random sample of up to 200 (seed 42) from each of the 92 OpenAlex topics of the program's works, published 2008 to 2025 (3.45 million words, 1.46 million tokens; 92 list calls, about US$0.01);
   - Portuguese abstracts: the bodies of the theses and dissertations in Portuguese with at least 500 words (192 works and 992 thousand tokens in the first runs; 213 works and 1.06 million tokens after the corrections of notebook 02b);
   - introduction and conclusion: the same bodies without those two sections (853 thousand tokens first, 926 thousand after).
   Only the English reference is external. The two Portuguese references are the bodies of the same works ('same-works body'): longer than the modeled texts, but written by the same authors about the same subjects, so their NPMI is not independent of the modeled texts. The column keeps the name 'npmi_external'; since 2026-11-20 the code, its logs and this document name the kind of each reference.
   Each reference is tokenized with the spelling map and pairs of the corpus it serves. 98% of the top words of the English topics occur in the English reference; missing words are dropped, and topics with fewer than 3 words found get no external score.
2. **Coverage must count all works.** BERTopic HDBSCAN left 25 to 59 works without a topic, and the full-text input holds 196 of the 244 works. Coverage is the share of the 244 works with a topic, so a model or input that leaves works out pays for it.
3. **A model can put most works in one topic.** Top2Vec fell to a single topic from minimum group size 15, and HDBSCAN often made one large group. The effective number of topics (exponential of the entropy of topic sizes) is reported next to the number of topics; it is descriptive, not ranked.
4. **Three inputs need a common judge.** The silhouette uses the SPECTER2 vectors of the English abstracts for every input, a space no model used.

Coherence is not comparable across inputs (different texts and references): it chooses settings and ranks models within an input. Inputs are compared only on measures that do not depend on the input's text.

## Choices, in order

1. **Setting per model and input**: among settings with mean diversity of at least 0.7, the highest mean NPMI on the input's own tokens; if none reaches 0.7, the most diverse.
2. **Ratings** of the chosen settings by Qwen3-14B and Gemma 4 (Ollama), prompt of Stammbach et al. (2023) with the corpus description of each input, temperature 0. Agreement by Krippendorff's ordinal alpha over distinct word lists.
3. **Best model per input**: lowest mean rank over coverage, NPMI, C_V, external NPMI, diversity, silhouette, stability, rating and supervisor agreement, equal weights.
4. **Best input**: lowest mean rank of the three winners over coverage, diversity, silhouette, stability, rating and supervisor agreement.
5. **Frozen run**: the seed of the chosen setting with the highest mean adjusted Rand index to the other seeds.

The agreement with OpenAlex is computed in notebook 06b, after the model is frozen, so the global taxonomy does not influence the choice.

**Does the language change the topics?** For each model at its chosen English setting, the same setting and seed on the Portuguese abstracts and on the introduction and conclusion is compared with the English partition over the shared works (adjusted Rand index); the model's stability on English is the ceiling.

## Rule v2 (2026-11-20)

A code review found weaknesses in the ranking rule above (rule v1): ranks on values rounded to 3 decimals with ties at the lowest rank, three coherence measures counted as three criteria, a silhouette and a supervisor agreement computed only over the works a model assigns (which rewards leaving works out), settings that put most works in one or two topics, and an input comparison open to a model covering 67% of the works. Rule v1 still runs unchanged and its outputs keep their files (`data/chosen_settings.csv`, the 'rule_v1' entry of `data/final_model.json`); rule v2 runs next to it and gives the frozen model, with no manual override.

| Step | Rule v1 | Rule v2 |
|---|---|---|
| Setting per model and input | diversity >= 0.7, highest NPMI | diversity >= 0.7 and effective number of topics >= 5, highest NPMI |
| Ranking values | rounded to 3 decimals, ties at the lowest rank ('min') | unrounded, ties share the mean rank ('average') |
| Coherence | NPMI, C_V and reference NPMI, three criteria | one criterion: the mean of their three ranks |
| Silhouette, supervisor agreement | over the works the model assigns | over the 244 works, those left out or absent from the input as one group |
| Input comparison | the best model of each input | the best model of each input that covers at least 90% of the 244 works |
| Frozen run | seed with the highest mean ARI to the other seeds (ties to the highest seed) | the same, ties to the lowest seed |

The criteria within an input are coherence, coverage, diversity, silhouette, stability, rating and supervisor agreement; across inputs, all but coherence. Outputs: `data/chosen_settings_v2.csv` (with 'silhouette_all' and 'supervisor_ami_all'), `data/final_model.json` (the v2 choice, 'rule': 'v2', and 'rule_v1'). Notebook 06b reads the v2 settings.

Check on the saved runs of 2026-11-18/19 (2026-11-20, before the rerun): rule v1 gave back the saved table and choice exactly (full text, BERTopic HDBSCAN min size 12, seed 2), and rule v2 chose NMF K=15 on the English abstracts, seed 0, the model frozen by the override of 2026-11-19.

## Results of the rerun (2026-11-20)

All notebooks from 02 to 07 ran again after the corrections; the full-text input once more after work 1314 (02b) gained its complete PDF. Numbers in `data/chosen_settings.csv` (v1), `data/chosen_settings_v2.csv` (v2) and the log of 05b.

**Settings chosen (rule v2).** English: LDA K=5 (no setting reaches 5 effective topics with diversity 0.7, so the most diverse), NMF K=10, BERTopic k-means K=12, FASTopic K=12, BERTopic HDBSCAN and HDBSCAN+outliers min size 6, Top2Vec min size 10 (most diverse, none eligible), TopicGPT. NMF on English moved from K=15 to K=10 because the spelling guard (notebook 02) lowered the NPMI of K=15 from 0.0898 to 0.0879, below K=10 (0.0883): a difference of 0.0004, inside the noise of the measure. The full-text settings move with small changes of the corpus: adding work 1314 changed the v2 choice of NMF from K=30 to K=15, of BERTopic k-means from K=25 to K=8 and of BERTopic HDBSCAN from min size 6 to 4.

**Best model per input (rule v2, mean rank):**

| Input | 1st | 2nd | 3rd | Last |
|---|---|---|---|---|
| English abstracts | NMF K=10, 2.57 | BERTopic HDBSCAN+outliers, 3.36 | BERTopic k-means, 4.10 | TopicGPT, 6.71 |
| Portuguese abstracts | NMF K=20, 2.21 | BERTopic k-means, 3.07 | BERTopic HDBSCAN, 3.76 | LDA, 5.83 |
| Introduction and conclusion | NMF K=15, 2.07 | BERTopic k-means, 3.12 | BERTopic HDBSCAN+outliers, 3.74 | LDA, 5.79 |

NMF wins on every input. Under rule v1 too it wins every input (English 2.22, Portuguese 2.56, full text 1.78), now that the corrected Top2Vec and the +outliers variant are in the grid.

**Best input.** Rule v2: the English abstracts (NMF K=10), mean rank 1.50, then the introduction and conclusion (NMF K=15) 2.00 and the Portuguese abstracts (NMF K=20) 2.50. All three cover at least 90% of the works (full text 97.5%). Rule v1 still chooses the full text, now NMF K=5 (1.67 against 1.83 for English): a 5-topic map, which shows again how rule v1 rewards few broad groups. The two rules agree on the model (NMF) and differ on the input and the number of topics.

**Frozen model (rule v2, no manual step):** NMF K=10 on the English abstracts, seed 0 (mean ARI to the other seeds 0.997). It replaces the override of 2026-11-19 (NMF K=15, same input), which is no longer needed.

**Rater agreement** (Qwen3-14B and Gemma 4, ordinal alpha over distinct word lists of the chosen settings): rule v1 0.43 (English), 0.17 (Portuguese), 0.33 (full text), 0.32 overall; rule v2 0.42, 0.15, 0.13, 0.24. The ratings remain weak evidence. The highest mean rating still goes to Top2Vec (2.74 on English), whose word lists have the lowest coherence.

**Language.** At its chosen English setting and seed, NMF K=10 agrees with itself on the Portuguese abstracts at ARI 0.52 and on the introduction and conclusion at 0.47 (stability on English 0.996); BERTopic k-means 0.47 and 0.48 (stability 0.70). The language and the part of the text change the partition much more than the seed does.

The independent checks of notebook 05c (outlier variant with tuned UMAP, full-text bodies, bootstrap, inputs on the same works) are in `docs/05c_improvements.md`.

## Results of the first runs (2026-11-18/19, rule v1, superseded)

Numbers in `data/archive_2026-11-19/chosen_settings.csv`.

- **Best model per input:** NMF on the English abstracts (K=15, mean rank 2.33) and on the Portuguese abstracts (K=20, 2.33); BERTopic HDBSCAN on the introduction and conclusion (min size 12, 2.44; NMF K=30 next at 2.78).
- **Rater agreement:** alpha 0.36 (EN), 0.16 (PT), 0.39 (full text), 0.32 overall; the highest rating went to Top2Vec, then collapsed to about 2 topics by a bug (docs/03).
- **Best input by the rule:** the introduction and conclusion (BERTopic HDBSCAN, 3 topics, 2.35 effective, 67% of the 244 works), mean rank 1.67 against 1.83 for the English abstracts.
- **Override (Luiz, 2026-11-19):** the frozen model was NMF K=15 on the English abstracts, seed 0, because three groups covering two thirds of the program did not serve the comparison with OpenAlex or the trends. Rule v2 (above) reaches the same model family and input without the override.

## Environment

- Date: 2026-11-18 (references, ratings), 2026-11-19 (scores and final model), 2026-11-20 (rule v2, rerun of 05a and 05b after the corrections)
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; gensim 4.4.0; scikit-learn 1.9.1; sentence-transformers 5.7.0 (allenai/specter2_base); krippendorff 0.9.0; spacy 3.8.18; Ollama 0.33.3 with qwen3:14b and gemma4:e4b
