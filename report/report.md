# Topic models for the PPGNano theses: what we did and what we found

*Status on 2026-11-18, 21h. Results below are from the English abstracts (220 runs + TopicGPT). The Portuguese and full-text runs and the comparison over time are still running.*

## 1. The idea in one paragraph

Artigo 1 left us with 244 clean works but showed that keywords cannot say what the program studies. So we let the computer group the works by the words of their abstracts (topic modeling). There are many ways to do it, so we tried one model of each family, measured all of them the same way, kept the best, and then asked: where do these local topics sit in the world's research, as classified by OpenAlex?

![Pipeline](r1_pipeline.png)

## 2. The general approach

1. **Same input for all.** The English abstract of each work (all 244 have one), cleaned the same way.
2. **Same output for all.** Every model gives the topic of each work and the top words of each topic.
3. **Same metrics for all.**
   - Are the words of a topic used together? This is coherence, measured on 18,400 global abstracts, not only on our own 244.
   - Are the topics different from each other?
   - How many works get a topic?
   - Do we get the same topics if we run it again?
4. **Pick one model and freeze it, then compare it with OpenAlex.**

## 3. What we found

![Models](r2_models.png)

*Each dot is a model at its best setting (number of topics in parentheses). Right is better in every panel.*

| Model | Verdict | Why |
|---|---|---|
| **BERTopic** (HDBSCAN, 6 topics) | Best balance | Highest coherence and stable, but leaves 10% of works without a topic |
| **NMF** (15 topics) | Best readable detail | Most stable (same result every run), clear topics, all works covered |
| **BERTopic** (k-means, 12 topics) | Good | Stable, all works covered, coherence slightly lower |
| LDA (5 topics) | Baseline, weak | Unstable: another run gives different topics (ARI 0.30) |
| FASTopic (8 topics) | Weak | Unstable and incoherent on 244 texts |
| Top2Vec | Fails | Collapses to 1 or 2 topics; needs far more documents |
| TopicGPT (Qwen3-14B) | Fails here | 50 to 60 broad labels ("Immunology", "Materials Science") for 244 works, 1 hour per run |

Example: these are NMF's topics, as their top words. They are recognizable research lines of the program:

| Works | Top words |
|---|---|
| 32 | nanoemulsion, essential oil, biofilm, cinnamon |
| 23 | carbon nanotube, synthesis, catalyst |
| 20 | graphene, molecule, interaction, electronic, nanoribbon |
| 18 | formulation, skin, topical, adapalene |
| 14 | adsorption, graphene oxide, removal, magnetic, water |
| 17 | film, attenuation, nanocomposite, radiation |
| 13 | nanocatalyst, dye, photocatalytic, degradation |
| 13 | knowledge, scientific, patent (studies about nanotechnology itself) |

**OpenAlex.** The program is not indexed there, so we ran OpenAlex's own classifier (Qwen3-8B) on our machine.
- It gave the same topic as the paid API in 92 of 94 works (98%), so **the free local run replaces the API**: total spent about US$1.
- The 244 works spread over **92 OpenAlex topics in 17 fields**. OpenAlex has no "nanoscience" field, so the program shows up as a mix of materials, pharmacology, medicine and engineering.

![OpenAlex fields](r3_openalex_fields.png)

## 4. Did we achieve something?

**Yes, three things:**
1. The program has about 6 to 15 clear research lines, and the simple models find them reliably.
2. The new models do not win by default. On a small corpus, classic NMF matches or beats them. This agrees with recent comparisons (Lamirel et al., 2026; Rüdiger et al., 2022; Egger and Yu, 2022).
3. The global classifier can be run locally for free and agrees with OpenAlex, so the local and global views can be compared.

**Not yet:**
- whether Portuguese or full texts give better topics (running now);
- the trends over time against the world and Brazil (tomorrow, after the API budget resets).

**Honest limits:**
- 244 texts is small for most modern models.
- Topic quality is judged by metrics and two language-model raters, not by people. The program members are future work.
- The Portuguese lemmatizer is weak on technical words ('zeta' becomes 'zeto').

## 5. What to keep in the final paper, what to drop

| Keep | Drop or reduce to one sentence |
|---|---|
| LDA (required baseline), NMF, BERTopic | Top2Vec: "collapsed on 244 texts" |
| Coherence on global abstracts, stability, coverage | FASTopic: "unstable" |
| OpenAlex local classifier and its 98% agreement with the API | TopicGPT: one paragraph as a negative result (or drop) |
| One figure of models, one of topics over time, one local vs OpenAlex | Internal-only coherence, the long list of settings |
| Portuguese and full text **only if** they change the result | Details of PDF extraction (go to the methods doc) |

**Suggested story for the paper:** a small program, a careful comparison, a simple winner (NMF or BERTopic), and its research lines placed on the world map of OpenAlex.

Full details: `docs/` (one file per stage). Numbers: `report/chosen_en_preliminary.csv`.
