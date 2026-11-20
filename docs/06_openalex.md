# 06 OpenAlex: topics of each work, local and global

Notebooks: `06a_openalex_tags.ipynb` (OpenAlex topics of each work), `06b_local_global.ipynb` (crosswalk, alignment by meaning, agreement of every model), `06c_trends.ipynb` (world and Brazil). Inputs: `data/corpus.jsonl`, the classifier release in `external/openalex-topic-classification/v2` (cloned 2026-11-18, commit 98df3b9, weights v2.0.0 checked by sha256). Outputs: `data/openalex_api_tags.jsonl`, `data/openalex_local_tags.jsonl`, `data/crosswalk.csv`, `data/alignment.csv`, `data/footprints.json`, `data/openalex_trends.json`, `data/trends_by_topic.csv`.

## Why the works must be classified

On 2026-11-18 OpenAlex listed 6,884 works of Universidade Franciscana (institution I226123470) but only 20 dissertations, most from 2023; a search for a recent PPGNano dissertation by its title found nothing. The program's works therefore carry no OpenAlex topic, and the classifier that OpenAlex uses for every new work was applied to them.

## The classifier

Version 2 of the OpenAlex topic classifier (October 2026): Qwen3-8B with a linear head over 4,516 topics plus "not classifiable", trained on about two million choices of a large language model. Input, built by the release code: "Title: …", "Abstract: …" (first 4,000 characters), "Venue: …", cut at 384 tokens; the last token's hidden state goes through the head and a softmax. Its own benchmark: 81.7% primary-topic accuracy on random works (24.8% for version 1), with a model-written answer key. An independent check of the earlier version found precision from 54.2% to 82.7% across fields, so OpenAlex topics are a reference, not ground truth.

Input for the PPGNano works: the Portuguese title (no English title exists), the English abstract, and no venue ("(unknown)"), since theses have no journal.

## Two routes

1. **Hosted API**, 'POST https://api.openalex.org/text/topics' with title and abstract (version 2 by default), US$0.01 per call, 1 call per second, at most 2000 characters of title plus abstract. Abstracts were cut at the last whole word that fits; 2026-11-18: waiting for the API key in '.env'.
2. **Local**, the released weights on the RTX A4000. In 16 bits the model needs about 25 GB, so the encoder was loaded in 8 bits with bitsandbytes (LLM.int8) and the released head applied unchanged. 8.3 GB of GPU memory; 488 classifications (244 works, two inputs) in 81 s.

The local model was run on two inputs: exactly the text sent to the API ('api_text') and the whole abstract ('full_text'), cut only by the classifier's own limit of 384 tokens.

## Results of the local route (2026-11-18)

- The cut to 2000 characters does not matter: the primary topic was the same for all 244 works with both inputs, because the classifier reads only 384 tokens and the shortened abstracts already reach that.
- No work was "not classifiable". The median probability of the primary topic was 0.91, and 51% of the works had at least 0.9 (OpenAlex reports 94% accuracy for that confidence band on its benchmark).
- The 244 works fall in 92 distinct OpenAlex topics and 17 of the 26 fields: Materials Science 52, Pharmacology, Toxicology and Pharmaceutics 44, Medicine 33, Engineering 31, Agricultural and Biological Sciences 21, Biochemistry, Genetics and Molecular Biology 18, Environmental Science 14, Energy 10, Chemistry 7, others 14.
- Most frequent subfields: Pharmaceutical Science 38, Materials Chemistry 30, Biomedical Engineering 24, Biomaterials 22, Water Science and Technology 14.
- Most frequent topics: Advancements in Transdermal Drug Delivery 30, Nanoparticle-Based Drug Delivery 18, Graphene and Nanomaterials Applications 15, Adsorption and biosorption for pollutant removal 13, Carbon Nanotubes in Composites 11.

OpenAlex has no nanoscience field: the program appears spread over materials, pharmaceutical, medical, engineering and biological fields, which is the known difficulty of delineating nanoscience in subject classifications.

## Results of the API route and the comparisons (2026-11-19)

- **API:** all 244 works tagged (189 with key A over two daily budgets, 55 with key B, set in `API_KEY_NAME`), inside the free daily allowance. The local run agrees with the API on the primary topic of 235 of 244 works (96.3%); notebook 06b uses the API tags.
- **Spread:** 92 OpenAlex topics, 45 subfields, 17 fields; Materials Science 52 works, Pharmacology 45, Medicine 33, Engineering 31.
- **Crosswalk (06b):** each NMF topic against the OpenAlex topics of its works. Some map cleanly (topical formulations: 94% in "Advancements in Transdermal Drug Delivery"; adsorption: 79% in "Adsorption and biosorption for pollutant removal"), others spread (essential oils: 19 OpenAlex topics). In 9 of 15 topics the dominant OpenAlex topic is among the 10 nearest by meaning (BGE-M3). Agreement of the partitions with OpenAlex topics (AMI): NMF 0.34, BERTopic k-means 0.36, TopicGPT 0.31, BERTopic HDBSCAN 0.31, LDA 0.22, Top2Vec 0.10 (English abstracts; `data/openalex_agreement.csv`).
- **Trends (06c):** 56 group-by calls over 27 footprint topics. The change of a local topic's share from 2008-2014 to 2021-2026 does not follow the change of its footprint in the world (Spearman 0.19, p = 0.49; same direction in 9 of 15), while Brazil follows the world (0.91). Largest local moves: nanoemulsions and essential oils 1 to 10 works, carbon nanotube synthesis 18 to 1, animal behavior and memory 11 to 0, with their world footprints growing or flat. Figure `images/fig04_trends`. Local counts are small (often under 10 per period), so only directions are read.

## Environment

- Date: 2026-11-18
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; torch 2.15.0+cu132; transformers 4.57.6; bitsandbytes 0.50.2; accelerate 1.16.0; safetensors 0.8.0
