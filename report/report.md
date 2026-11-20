# Topic models for the PPGNano theses: what we did and what we found

*Status on 2026-11-19. All runs done: 3 inputs × 6 models × 5 seeds, TopicGPT, OpenAlex for all 244 works, trends.*

## 1. The idea in one paragraph

Artigo 1 left us with 244 clean works but showed that keywords cannot say what the program studies. So we let the computer group the works by the words of their texts (topic modeling). We tried one model of each family, measured all of them the same way, kept the best, and then asked: where do these local topics sit in the world's research (OpenAlex), and do they move with the world over time?

![Pipeline](../images/diagram1_graphical_abstract.png)

## 2. The general approach

1. **Same input for all.** Main input: the English abstract (all 244 have one). Two checks: the Portuguese abstract, and the introduction + conclusion of the PDF.
2. **Same output for all.** Every model gives the topic of each work and the top words of each topic.
3. **Same metrics for all.** Are the words of a topic used together (coherence, also on 18,400 global abstracts)? Are topics different from each other? How many works get a topic? Same topics if run again (stability)?
4. **Pick one model, freeze it, compare it with OpenAlex and over time.**

## 3. Which model?

![Models](../images/fig01_measures_by_topics.png)

| Model | Verdict | Why |
|---|---|---|
| **NMF** | **Chosen** (15 topics) | Wins on English and on Portuguese; all works covered; same result every run (0.84) |
| BERTopic (HDBSCAN) | Close second | Most coherent, but leaves 10% of works out and makes few, broad groups |
| BERTopic (k-means) | Good | Stable, all works covered, a bit less coherent |
| LDA | Baseline, weak | Unstable: another run gives other topics (0.30) |
| FASTopic | Weak | Unstable and incoherent on 244 texts |
| Top2Vec | Fails | Collapses to about 2 topics |
| TopicGPT (Qwen3-14B) | Fails here | 18 to 62 broad labels, unstable, 1 h per run; one run left 140 works unassigned |

**A lesson about the metrics.** The ranking rule we fixed in advance picked a full-text BERTopic with **3 topics that leaves a third of the works out**. It won because three measures (silhouette, diversity, LLM rating) reward a few broad groups. Proof: Top2Vec, with 2 topics, got the *best* LLM rating, and the two LLM raters barely agree with each other (alpha 0.32). We overrode the rule and froze the English NMF. The paper must say this openly. It is a finding in itself: composite metrics can prefer useless maps.

## 4. Does the input matter? (language and PDFs)

![Inputs](../images/fig02_inputs.png)

- **English vs Portuguese: little difference.** Same winner (NMF), similar scores. BERTopic groups the works almost the same way in both languages (agreement 0.68, against 0.74 between its own reruns).
- **Introduction + conclusion: different, not better.** It covers only 196 works. The groups differ from the abstract groups (0.29 to 0.51), and no measure improves enough to pay for the 48 works it loses.
- **PDF route** (in `docs/02b_fulltext.md`): pymupdf4llm → Markdown → sections found by heading rules (it found the introduction in 230 works and the conclusion in 231). The premise was that the introduction and conclusion carry the subject without the methods detail. The data did not support using them.

## 5. The program's research lines and OpenAlex

![Topics over time](../images/fig03_topics_by_period.png)

- **15 readable lines** (labels by an LLM, checked against the top words), e.g. nanoemulsions and essential oils (32 works), carbon nanotubes (23), graphene–molecule interactions (20), topical nanocapsules (18), radiation-shielding nanocomposites (17).
- **The free local OpenAlex classifier matches the paid API in 235 of 244 works (96%).** The API part (244 tagging calls + trend counts) cost about US$2.5, all inside the free daily allowance of one key, waiting for the daily reset when it ran out.
- **The 244 works spread over 92 OpenAlex topics in 17 fields.** OpenAlex has no "nanoscience" field, so the program appears as materials + pharmacology + medicine + engineering.
- **Local vs OpenAlex agreement is moderate** (AMI 0.34 for NMF). Some lines map cleanly (topical formulations → "Transdermal Drug Delivery", 94% of works; adsorption → "Pollutant removal", 79%). Others spread over 10 or more OpenAlex topics (essential oils: 19). In 9 of 15 lines, the main OpenAlex topic is also among the 10 closest by meaning.

## 6. Over time: does the program follow the world?

![Trends](../images/fig04_trends.png)

*Change of each line's share from 2008–2014 to 2021–2026. Black = program, blue = world, green = Brazil (OpenAlex, same topics).*

- **No.** The program's changes do not track the world's (Spearman 0.19, not significant). Brazil, on the other hand, tracks the world closely (0.91).
- **The program made its own moves.** Nanoemulsions, açaí, tissue repair and photocatalysis grew much faster than in the world. Carbon nanotubes and the animal-memory studies almost disappeared locally (18 → 1 and 11 → 0 works) while staying flat or growing in the world.
- **Caution:** few works per line and period (often under 10). This shows direction, not exact rates. The shifts likely follow supervisors who arrived or left; the supervisor table in 07 can check that.

## 7. Did we achieve something?

**Yes:**
1. A reproducible map of the program: 15 stable research lines from abstracts alone.
2. Classic NMF beats the newer models on a small corpus. This agrees with Egger and Yu (2022), Rüdiger et al. (2022) and Lamirel et al. (2026).
3. Language does not matter much, and full text does not help. Abstracts are enough, and this is useful for other small programs.
4. The OpenAlex classifier runs free and locally (96% agreement), so any program not indexed by OpenAlex can be placed on the world map.
5. The program's thematic shifts are its own, not the world's.

**Honest limits:**
- 244 works is small. Trends rest on small counts.
- Topic quality is judged by metrics and LLM raters that agree poorly, not by people (the questionnaire material is exported to `validation/` for future work).
- The final model was chosen after seeing the results (override of the rule, disclosed).
- The Portuguese lemmatizer is weak on technical words. One LLM label is off: "Nanomedicine for memory enhancement" is really animal behavior studies, so the labels need a human pass.

## 8. Keep / drop for the final paper

| Keep | Drop or one sentence |
|---|---|
| LDA (baseline), NMF, BERTopic | Top2Vec ("collapsed"), FASTopic ("unstable") |
| External coherence, stability, coverage | TopicGPT: one paragraph as a negative result |
| The rule-vs-override finding (metrics favor coarse maps) | LLM ratings as a criterion: report the low agreement only |
| PT and full text: one short paragraph, "no gain" | PDF extraction details (stay in docs) |
| Local classifier = API (96%) | Long settings lists |
| Figures: models, topics by period, trends vs world | Per-topic OpenAlex nearest-neighbour tables |

**Story for the paper:** a small program, a careful comparison, a simple winner (NMF), its 15 lines placed on the OpenAlex map, and a program that moves on its own rather than with the world.

Full details: `docs/` (one file per stage). Numbers: `data/chosen_settings.csv`, `data/trends_by_topic.csv`, `data/openalex_agreement.csv`.
