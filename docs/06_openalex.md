# 06 OpenAlex: topics of each work, local and global

Notebooks `06a_openalex_tags.ipynb` (OpenAlex topic of each work), `06b_local_global.ipynb` (crosswalk, alignment by meaning, agreement of every model, field heat map) and `06c_trends.ipynb` (world and Brazil). Inputs: `data/corpus_en.jsonl`, `data/final_model.json`, the runs of stage 03 and 04, and the classifier release in `external/openalex-topic-classification/v2` (cloned 2026-11-18, commit 98df3b9, weights v2.0.0 checked by sha256). Outputs: `data/openalex_api_tags.jsonl`, `data/openalex_local_tags.jsonl`, `data/crosswalk.csv`, `data/alignment.csv`, `data/footprints.json`, `data/openalex_agreement.csv`, `data/openalex_trends.json`, `data/trends_by_topic.csv`, `images/fig05_openalex_fields`, `images/fig04_trends`.

## Why the works must be classified

On 2026-11-18 OpenAlex listed 6,884 works of Universidade Franciscana (institution I226123470) but only 20 dissertations, most from 2023; a recent PPGNano dissertation was not found by its title. The program's works carry no OpenAlex topic, so the classifier OpenAlex uses for every new work was applied to them.

## The classifier

Version 2 (October 2026): Qwen3-8B with a linear head over 4,516 topics plus "not classifiable", trained on about two million choices of a large language model. Input, built by the release code: "Title: …", "Abstract: …" (first 4,000 characters), "Venue: …", cut at 384 tokens; the last token's hidden state goes through the head and a softmax. Its benchmark: 81.7% primary-topic accuracy on random works (24.8% for version 1), with a model-written answer key; an independent check of version 1 found precision from 54.2% to 82.7% across fields. OpenAlex topics are a reference, not ground truth.

Input for the PPGNano works: the Portuguese title (no English title exists), the English abstract, and no venue ("(unknown)").

## Two routes

1. **Hosted API**, 'POST https://api.openalex.org/text/topics' with title and abstract (version 2), US$0.01 per call, 1 call per second, at most 2000 characters of title plus abstract; abstracts were cut at the last whole word that fits. One API key was used: each run checked the day's remaining budget, kept US$0.05 for the trend queries, and stopped when the budget ran out; the next run, after the daily reset, continued from the saved answers.
2. **Local**, the released weights on the RTX A4000. In 16 bits the model needs about 25 GB, so the encoder was loaded in 8 bits with bitsandbytes (LLM.int8) and the released head applied unchanged: 8.3 GB of GPU memory, 488 classifications (244 works, two inputs) in 81 s.

The local model read exactly the text sent to the API ('api_text') and the whole abstract ('full_text'), cut only at its 384 tokens.

## Results of the local route (2026-11-18)

- The cut to 2000 characters does not matter: the primary topic was the same for all 244 works with both inputs, because the shortened abstracts already reach the 384 tokens.
- No work was "not classifiable". Median probability of the primary topic 0.91; 51% of the works had at least 0.9 (OpenAlex reports 94% accuracy for that band on its benchmark).
- 92 distinct OpenAlex topics and 17 of the 26 fields: Materials Science 52, Pharmacology, Toxicology and Pharmaceutics 44, Medicine 33, Engineering 31, Agricultural and Biological Sciences 21, Biochemistry, Genetics and Molecular Biology 18, Environmental Science 14, Energy 10, Chemistry 7, others 14.
- Most frequent subfields: Pharmaceutical Science 38, Materials Chemistry 30, Biomedical Engineering 24, Biomaterials 22, Water Science and Technology 14. Most frequent topics: Advancements in Transdermal Drug Delivery 30, Nanoparticle-Based Drug Delivery 18, Graphene and Nanomaterials Applications 15, Adsorption and biosorption for pollutant removal 13, Carbon Nanotubes in Composites 11.

OpenAlex has no nanoscience field: the program spreads over materials, pharmaceutical, medical, engineering and biological fields, the known difficulty of delineating nanoscience in subject classifications.

## Results of the API route and the comparisons (2026-11-19)

- **API:** all 244 works tagged with one key in three runs on 2026-11-18 (94, 95 and 55 works, dates in the file), waiting for the daily reset when the budget ran out, inside the free daily allowance. The local run agrees with the API on the primary topic of 235 of 244 works (96.3%); notebook 06b uses the API tags.
- **Spread:** 92 OpenAlex topics, 45 subfields, 17 fields; Materials Science 52 works, Pharmacology 45, Medicine 33, Engineering 31.
- **Crosswalk (06b):** each NMF topic against the OpenAlex topics of its works. Some map cleanly (topical formulations: 94% in "Advancements in Transdermal Drug Delivery"; adsorption: 79% in "Adsorption and biosorption for pollutant removal"), others spread (essential oils: 19 OpenAlex topics). In 9 of 15 topics the dominant OpenAlex topic is among the 10 nearest by meaning (BGE-M3). Agreement with OpenAlex topics (AMI, English abstracts, `data/openalex_agreement.csv`): NMF 0.34, BERTopic k-means 0.36, TopicGPT 0.31, BERTopic HDBSCAN 0.31, LDA 0.22, Top2Vec 0.10.
- **Fields (06b, `images/fig05_openalex_fields`):** works of each NMF topic by OpenAlex field of their primary topic, the 11 fields with at least 3 works as columns and the other 6 fields (8 works) as 'Other'. Some topics sit in one field (topical formulations: 17 of 18 in Pharmacology, Toxicology and Pharmaceutics; adsorption: 11 of 14 in Environmental Science), others spread over many (nanoemulsions and essential oils: 10 fields, 12 of 32 works in Agricultural and Biological Sciences).
- **Trends (06c):** 56 group-by calls over 27 footprint topics. The change of a local topic's share from 2008-2014 to 2021-2026 does not follow the change of its world footprint (Spearman 0.19, p = 0.49; same direction in 9 of 15), while Brazil follows the world (0.91). Largest local moves: nanoemulsions and essential oils 1 to 10 works, carbon nanotube synthesis 18 to 1, animal behavior and memory 11 to 0, with their world footprints growing or flat. Local counts are small (often under 10 per period), so only directions are read. Figure `images/fig04_trends`.

## Environment

- Date: 2026-11-18 (classifier), 2026-11-19 (API, comparisons, trends)
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; torch 2.15.0+cu132; transformers 4.57.6; bitsandbytes 0.50.2; accelerate 1.16.0; safetensors 0.8.0; sentence-transformers 5.7.0; scipy 1.18.1; requests 2.34.2
