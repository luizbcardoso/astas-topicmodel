# 05 Evaluation

Notebooks `05a_reference_corpora.ipynb` (external reference corpora) and `05b_evaluation.ipynb` (scores, choices, figures). Inputs: `data/corpus_<input>.jsonl`, `data/runs_<input>.jsonl`, `data/runs_topicgpt.jsonl`, `data/fulltext_sections.jsonl`, `data/openalex_local_tags.jsonl`. Outputs: `data/reference_<input>.jsonl`, `data/reference_openalex_en.jsonl`, `data/embeddings_specter2_en.npy`, `data/llm_ratings.jsonl`, `data/scores_runs.csv`, `data/scores_settings.csv`, `data/chosen_settings.csv`, `data/final_model.json`, `images/fig01_measures_by_topics` and `images/fig02_inputs` (not used in the paper).

## What the first runs taught

The research design fixed seven criteria before any run. The first grid on the English abstracts (2026-11-18 afternoon) showed four problems, and the measures were adjusted before the final runs, without looking at which model they would favor:

1. **Coherence on 244 abstracts is thin.** In 27 thousand tokens most word pairs are rare, so NPMI is noisy and rewards a model for describing its own input. A large external reference brings coherence closer to human judgments (Lau; Newman; Baldwin, 2014; Röder; Both; Hinneburg, 2015), so an external NPMI was added (notebook 05a):
   - English: 18,400 OpenAlex abstracts of articles and reviews, a random sample of up to 200 (seed 42) from each of the 92 OpenAlex topics of the program's works, published 2008 to 2025 (3.45 million words, 1.46 million tokens; 92 list calls, about US$0.01);
   - Portuguese abstracts: the bodies of 192 theses and dissertations in Portuguese with at least 500 words (992 thousand tokens);
   - introduction and conclusion: the same bodies without those two sections (853 thousand tokens).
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

## Results

Runs of 2026-11-18/19; numbers in `data/chosen_settings.csv`.

- **Best model per input:** NMF on the English abstracts (K=15, mean rank 2.33) and on the Portuguese abstracts (K=20, 2.33); BERTopic HDBSCAN on the introduction and conclusion (min size 12, 2.44; NMF K=30 next at 2.78).
- **Rater agreement** (Qwen3-14B vs Gemma 4): alpha 0.36 (EN), 0.16 (PT), 0.39 (full text), 0.32 overall. The highest rating went to Top2Vec, which collapses to about 2 topics, so the ratings reward broad groups and are weak evidence.
- **Language:** at the English setting and seed, BERTopic HDBSCAN agrees with itself across languages (ARI 0.68) almost as much as across seeds (0.74); NMF less (0.54 against 0.84). The introduction and conclusion give other partitions (0.26 to 0.51).
- **Best input by the rule:** the introduction and conclusion (BERTopic HDBSCAN, 3 topics, 2.35 effective, 67% of the 244 works), mean rank 1.67 against 1.83 for the English abstracts. It wins on silhouette, diversity and rating, the three measures that favor few broad groups.
- **Override (Luiz, 2026-11-19):** the frozen model is NMF K=15 on the English abstracts, seed 0 (mean ARI to the other seeds 0.852). Three groups covering two thirds of the program do not serve the comparison with OpenAlex or the trends, and the margin was small. The decision was taken after seeing the results; the rule's choice (full text, BERTopic HDBSCAN min size 12, seed 2) is kept in `final_model.json` and both are reported.

## Environment

- Date: 2026-11-18 (references, ratings), 2026-11-19 (scores and final model)
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; gensim 4.4.0; scikit-learn 1.9.1; sentence-transformers 5.7.0 (allenai/specter2_base); krippendorff 0.9.0; spacy 3.8.18; Ollama 0.33.3 with qwen3:14b and gemma4:e4b
