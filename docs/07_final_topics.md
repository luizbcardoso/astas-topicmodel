# 07 Final topics

Notebook `07_final_topics.ipynb`. Inputs: `data/corpus_en.jsonl`, `data/embeddings_bge_m3_en.npy`, `data/final_model.json` and the runs of stage 03. Outputs: `data/topic_labels.json`, `images/fig03_topics_by_period`, `validation/topic_cards.md` and `validation/topic_cards.csv`. Run: 2026-11-19 (NMF K=15), again on 2026-11-20 (NMF K=10).

## What was done

1. **Frozen model:** NMF, K=10, English abstracts, seed 0, chosen by rule v2 of notebook 05b with no manual step (until 2026-11-19: NMF K=15, chosen by Luiz over rule v1); all 244 works have a topic.
2. **Representative works:** the three works whose BGE-M3 abstract vectors are closest to the normalized mean vector of the topic, a rule that works for any model.
3. **Labels:** Qwen3-14B (Ollama, temperature 0, seed 0, reasoning off) writes a label in English and in Portuguese. Version 1 (2026-11-19/20): at most six words, from the 10 top terms and the titles of the three representative works. Version 2 (2026-11-21): at most eight words, in sentence case, from the 10 top terms and up to 15 titles of the topic, nearest to its centre first, with the instruction to describe what most of the works share (answers cached in `data/llm_answers.jsonl` by `llm.py`). Version 1 is kept in `data/topic_labels_v1.json`. For the figures, the same model shortens the v2 labels to at most four words in one prompt that lists all ten, so each short form keeps what distinguishes it ('short_en'; figures 03 to 05). The long labels left a third of the figure width for the data; separate prompts per label gave two near-identical short forms ('Nanocarriers in drug delivery', 'Nanocapsule drug delivery'). Labels only name the topics; no measure uses them. They are saved in `data/topic_labels.json` (key `<input>|<model>|<setting>|<seed>`) and reused by notebooks 06b and 06c, which fall back to the top words when a label is missing.
4. **Topics over time:** share of each topic among the works of each period (2008-2014: 76, 2015-2020: 84, 2021-2026: 82; the 2 undated works do not count), so periods with more defenses do not look larger.
5. **Supervisors:** works of each supervisor with at least 5 works as main supervisor (19 of 34) over the topics; one supervisor dominating a topic means a research group, several mean a common subject.
6. **Validation material:** one card per topic (labels, terms, works per period, representative works with their TEDE links) for a later round with the program's members.

## Results (2026-11-20, NMF K=10)

| Topic | Works | Label v1 (3 titles) | Label v2 (15 titles) | Top words | Supervisors | Largest share of one supervisor |
|---|---|---|---|---|---|---|
| 2 | 43 | Nanocapsules and neuroprotection in animal models | Nanocarriers for drug delivery in animal models | group, mouse, day, animal, activity | 12 | 0.29 |
| 3 | 33 | Nanocapsule drug delivery for skin | Topical formulations with nanocapsules for drug delivery | formulation, nanocapsule, skin, adapalene | 10 | 0.28 |
| 6 | 31 | Carbon nanotube synthesis and applications | Studies on carbon nanotubes synthesis and properties | carbon_nanotube, cnt, synthesis, material | 7 | 0.35 |
| 8 | 25 | Nanomaterials for water treatment | Nanomaterials for pollutant removal in water treatment | adsorption, removal, dye, adsorbent | 8 | 0.32 |
| 1 | 24 | Graphene-molecule interactions | Interaction of graphene with molecules and functionalization studies | graphene, molecule, interaction, energy | 4 | 0.67 |
| 0 | 23 | Antimicrobial nanoemulsions with essential oils | Development and evaluation of nanostructured systems with essential oils | nanoemulsion, essential_oil, oil, biofilm | 7 | 0.32 |
| 9 | 22 | Nanocomposite materials for radiation protection | Nanocomposite materials for medical and radiation applications | film, attenuation, oxide, nanocomposite | 9 | 0.35 |
| 4 | 17 | Nanoemulsions for neuropsychiatric disease treatment | Nanostructured formulations for inflammation and disease treatment | nanoemulsion, açaí, açaí_extract, anti_inflammatory | 5 | 0.44 |
| 5 | 13 | Cancer genetic pathways and immune interaction | Analysis of gene expression and biological pathways in cancer | gene, pathway, cancer, database | 3 | 0.71 |
| 7 | 13 | Liposomal formulations with antimony and arsenic trioxide | Development and characterization of liposomal formulations | liposome, guarana, formulation, creatine | 5 | 0.38 |

Supervisors counted among those with at least 5 works as main supervisor (19 of 34).

**From 15 to 10 topics.** Most of the ten topics are unions of the fifteen of 2026-11-19 (cross table of the two seed-0 runs, ARI 0.56): topic 2 joins the animal studies ("nanomedicine for memory enhancement", 22 of 23 works) and nanoparticle drug delivery for tissue repair (12); topic 3 joins the topical formulations (18 of 18) and nanocapsule drug delivery (9); topic 6 joins carbon nanotube synthesis (21), most of "nanotechnology and societal impact" (6) and part of carbon nanotube toxicity (4); topic 8 joins adsorption (14 of 14) and photocatalysis for water treatment (9). Five topics stay almost unchanged (essential oils, graphene-molecule interactions, açaí, cancer genetic pathways, liposomes), and radiation-attenuating nanocomposites gains 3 works from photocatalysis. The rule chose K=10 by a small margin: the mean NPMI of K=10 (0.0883) is above that of K=15 (0.0879) by 0.0004, after the spelling guard of notebook 02 lowered K=15 from 0.0898. Both are good maps; K=10 is also the more stable (ARI between seeds 0.996 against 0.85).

**Labels need a human pass.** A reading of all titles (2026-11-21, `docs/08_llm_validation.md`) found that only 2 of the 10 version-1 labels named their topic's theme; 5 named only part of it and 3 named something else (e.g. topic 4, mostly Amazonian fruit extracts against inflammation, was labeled "neuropsychiatric disease treatment"; topic 7, liposomes in general, "antimony and arsenic trioxide"). Version 2 fixes topics 2, 4, 7 and 9 and is broader everywhere, at the cost of some specificity (topic 4 no longer names açaí). Notebook 08 measures both versions by asking two models to put each work back under one label.

The validation cards in `validation/` are those of the K=10 model.

## Environment

- Date: 2026-11-19; rerun on 2026-11-20; labels v2 on 2026-11-21
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; numpy 2.5.4; pandas 3.1.1; matplotlib 3.11.2; Ollama 0.33.3 with qwen3:14b
