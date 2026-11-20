# 07 Final topics

Notebook `07_final_topics.ipynb`. Inputs: `data/corpus_en.jsonl`, `data/embeddings_bge_m3_en.npy`, `data/final_model.json` and the runs of stage 03. Outputs: `data/topic_labels.json`, `images/fig03_topics_by_period`, `validation/topic_cards.md` and `validation/topic_cards.csv`. Run: 2026-11-19.

## What was done

1. **Frozen model:** NMF, K=15, English abstracts, seed 0 (notebook 05b); all 244 works have a topic.
2. **Representative works:** the three works whose BGE-M3 abstract vectors are closest to the normalized mean vector of the topic, a rule that works for any model.
3. **Labels:** Qwen3-14B (Ollama, temperature 0, seed 0, reasoning off) writes a label of at most six words in English and in Portuguese from the 10 top terms and the titles of the three representative works. Labels only name the topics; no measure uses them. They are saved in `data/topic_labels.json` (key `<input>|<model>|<setting>|<seed>`) and reused by notebooks 06b and 06c, which fall back to the top words when a label is missing.
4. **Topics over time:** share of each topic among the works of each period (2008-2014: 76, 2015-2020: 84, 2021-2026: 82; the 2 undated works do not count), so periods with more defenses do not look larger.
5. **Supervisors:** works of each supervisor with at least 5 works as main supervisor (19 of 34) over the topics; one supervisor dominating a topic means a research group, several mean a common subject.
6. **Validation material:** one card per topic (labels, terms, works per period, representative works with their TEDE links) for a later round with the program's members.

## Results

Topics by size: nanoemulsions and essential oils 32 works, carbon nanotube synthesis 23, the topic labeled "nanomedicine for memory enhancement" 23, graphene-molecule interactions 20, nanocapsule topical formulations 18, radiation-attenuating nanocomposites 17, then nine topics of 10 to 15 works. The largest share of one supervisor in a topic goes from 0.22 (adsorption) to 0.83 (cancer genetic pathways).

The labels need a human pass before publication: "Nanomedicine for memory enhancement" groups animal behavior and memory studies (terms animal, group, mouse, brain, creatine, rat, memory), and the capitalization is uneven ("Radiation Attenuating Nanocomposites").

## Environment

- Date: 2026-11-19
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; numpy 2.5.4; pandas 3.1.1; matplotlib 3.11.2; Ollama 0.33.3 with qwen3:14b
