# Topic models for the PPGNano theses: what we did and what we found

*Status on 2026-11-20, after the code review and the full rerun. Replaces the report of 2026-11-19 (NMF K=15 by override). Details per stage in `docs/`.*

## 1. The idea in one paragraph

Artigo 1 left us with 244 clean works but showed that keywords cannot say what the program studies. So we let the computer group the works by the words of their texts (topic modeling). We tried one model of each family, measured all of them the same way, kept the best by a fixed rule, and then asked: where do these local topics sit in the world's research (OpenAlex), and do they move with the world over time?

![Pipeline](../images/diagram1_graphical_abstract.png)

## 2. What changed on 2026-11-20 and why

A critical review of the code found five bugs and one weak rule. All were fixed and every notebook was run again.

| Problem | Effect before | Fix |
|---|---|---|
| Top2Vec never used the saved BGE-M3 vectors (it embedded bags of lemmas) | Top2Vec "collapsed" to 1 or 2 topics | read the saved vectors; it now finds about as many topics as BERTopic |
| TopicGPT refinement parser corrupted labels | seed 2 left 140 works without a topic | parser reads both answer forms; every work now has a topic |
| PDF sections: chapter numbers like '1 - ', LaTeX accents, attached articles | full-text input had 196 works | 238 works (and one complete PDF that was skipped by the Markdown cache) |
| Spelling rule cut Latin names ('species' to 'specie', 'albicans' to 'albican') | 7 English and 1 Portuguese wrong unifications | rule skips endings that are rarely plurals |
| BERTopic HDBSCAN leaves works out | coverage 0.84 to 0.90 | BERTopic's own outlier reduction added as a separate model |
| Ranking rule v1: rounded ties, three coherence measures counted as three votes, measures over assigned works only, no coverage floor | the rule chose 3 broad full-text topics; we overrode it | rule v2 (docs/05) chooses without any manual step |

## 3. Which model?

![Models](../images/fig01_measures_by_topics.png)

| Model | Verdict (rule v2, English abstracts) | Why |
|---|---|---|
| **NMF** | **Chosen, 10 topics** (mean rank 2.57) | best coherence, all works covered, same result every run (0.996); first in all 15 sensitivity variants |
| BERTopic HDBSCAN+outliers | Second (3.36) | covers all works, good separation; tuning UMAP did not help |
| BERTopic k-means | Third (4.10) | groups the full texts best at equal K and is the most robust to resampling, but less coherent words |
| BERTopic HDBSCAN | Fourth | coherent, but leaves 16% of the works out |
| Top2Vec | Middle | now works; its word lists are the least coherent |
| FASTopic, LDA | Weak | unstable and less coherent on 244 texts |
| TopicGPT (Qwen3-14B, local) | Last | 73 to 133 discipline-level labels ("Medicine", "Materials Science"), changes with the reading order |

**Did BERTopic perform as hoped?** Partly. It is the strongest family on two independent checks (full-text bodies and bootstrap resampling), but it never beat NMF on the agreed measures, and its best variant needed the outlier fix. On 244 short abstracts a classic model is as good or better.

**A lesson about the measures.** Rule v1 still picks a 5-topic full-text map. Silhouette, diversity and the LLM rating reward few broad groups, and the two LLM raters agree poorly (alpha 0.24 to 0.32). Rule v2 needs at least 5 effective topics and 90% coverage and counts coherence once.

**How fragile is the choice of K?** NMF K=10 beats K=15 by 0.0004 in coherence, inside the noise. Both are good maps; K=10 is the more stable one. The 10 topics are mostly unions of the old 15.

## 4. Does the input matter? (language and PDFs)

![Inputs](../images/fig02_inputs.png)

- **PDF route** (docs/02b): pymupdf4llm turns each PDF into Markdown; heading rules find the introduction (244 works) and the conclusion (239). No retrieval (RAG) is used: the models read the texts directly, and the LLMs (TopicGPT, labels, raters) get the text in their prompt.
- **English vs Portuguese:** NMF wins in both; the Portuguese map agrees with the English one at ARI 0.52.
- **Introduction + conclusion:** on the 238 works that have them, they give slightly better topics (mean rank 1.58 against 1.75), but 6 works have none and the chosen settings move when one work is added (NMF K=30 became K=15). Over all 244 works the English abstracts win (1.50 against 2.00).
- **Full text as an independent judge** (docs/05c): every abstract-based map groups the full bodies far above chance; at equal K, BERTopic k-means is best and NMF second.

## 5. The program's research lines and OpenAlex

![Topics over time](../images/fig03_topics_by_period.png)

- **10 lines**, largest: nanocapsules and neuroprotection in animal models (43 works), nanocapsule drug delivery for skin (33), carbon nanotubes (31), nanomaterials for water treatment (25), graphene-molecule interactions (24).
- **Two LLM labels are too narrow** (açaí and other Amazonian extracts labeled "neuropsychiatric disease treatment"; liposomes in general labeled "antimony and arsenic trioxide"). Human validation is the future work of the dissertation.
- **The free local OpenAlex classifier matches the paid API in 235 of 244 works (96%).** One API key, waiting for the daily reset when needed.
- **92 OpenAlex topics in 17 fields** hold the program; there is no nanoscience field.
- **Local vs OpenAlex agreement is low** (AMI 0.32 for NMF; best model 0.37). Only skin formulations (58%) and adsorption (48%) map mostly to one OpenAlex topic.

![Fields](../images/fig05_openalex_fields.png)

## 6. Over time: does the program follow the world?

![Trends](../images/fig04_trends.png)

- **Not clearly.** Program vs world: Spearman 0.49 (p = 0.15, 10 topics). Brazil vs world: 0.83 (p = 0.003).
- **Big local moves:** açaí and Amazonian extracts 0 to 14 works; carbon nanotubes 20 to 5; skin formulations 16 to 6 while the world grows.
- **Supervisors explain most of it.** If each supervisor kept their own topic mix, the expected changes match the observed ones (Spearman 0.94). Only 7 of the supervisors were active in both the first and the last period, so this says the change comes from the turnover of supervisors, not from supervisors changing subject; it is a decomposition, not a prediction.

## 7. Did we achieve something?

1. A reproducible map of the program: 10 stable research lines from abstracts alone, chosen by a fixed rule with no manual override.
2. Classic NMF is the best choice on a small corpus under the agreed measures; BERTopic is close and strongest on the independent checks.
3. Language matters little; full text helps slightly where it exists but cannot cover every work.
4. A free local OpenAlex classifier places any program not indexed by OpenAlex on the world map.
5. The program's thematic shifts follow its supervisors more than the world.

**Honest limits:** 244 works and small counts per period; topic quality judged by measures and LLM raters, not people; two labels off; the choice of K inside the noise of coherence; the full-text check uses the same encoder as the embedding models.

## 8. Next

1. Commit code, docs and figures (done after this report).
2. Rewrite the paper on these results: the SOTA section (paper/sota_notes.md), rule v2 without override, the full-text and bootstrap checks, BERTopic's place, the supervisor finding, then an examiner round.

Numbers: `data/chosen_settings_v2.csv`, `data/final_model.json`, `data/fulltext_check.csv`, `data/bootstrap_stability.csv`, `data/inputs_same_works.csv`, `data/openalex_agreement.csv`, `data/trends_by_topic.csv`, `data/trends_supervisors.csv`.
