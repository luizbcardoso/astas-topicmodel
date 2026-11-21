# 03 Topic models

Notebook `03_topic_models.ipynb`. Inputs: `data/corpus_<input>.jsonl` for the three inputs (`en`, `pt`, `fulltext`). Outputs: `data/embeddings_bge_m3_<input>.npy` (one vector per work) and `data/runs_<input>.jsonl` (one line per run). Run: 2026-11-18 (English), the Portuguese and full-text inputs the same evening.

## One output for every model

Every run is reduced to the same output: the topic of each work (-1 when left out) and the 25 top words of each topic, from one shared vocabulary per input, so notebook 05b scores every model with the same code. A run line holds the input, model, setting, seed, number of topics, works left out, work ids, assignments, word lists and time.

## Shared inputs

- **Vocabulary.** The tokens of notebook 02, kept when they appear in at least 2 works and in at most half of them: 2,452 tokens and 27,762 occurrences for the English abstracts (2,448 and 27,758 before the spelling guard of 2026-11-20); 2,496 and 26,310 for the Portuguese abstracts.
- **Embeddings.** BGE-M3 ('BAAI/bge-m3', Chen et al., 2024) turns each text into a normalized vector of 1,024 numbers (14.8 s for the English abstracts on the GPU). It is the model of the qualification run, multilingual, and reads up to 8,192 tokens, so no abstract is cut; the introduction and the conclusion are embedded separately and averaged. The same vectors feed BERTopic, Top2Vec and FASTopic, so their differences come from the models, not the representation.

## The models

| Model | Library | Number of topics | Assignment | Settings |
|---|---|---|---|---|
| LDA | scikit-learn, batch variational inference, 100 iterations, priors 1/K | fixed K | most probable topic | K = 5, 8, 10, 12, 15, 20, 25, 30 |
| NMF | scikit-learn, TF-IDF, NNDSVDA start, 1000 iterations | fixed K | largest weight | same K |
| BERTopic k-means | BERTopic 0.17.4, UMAP (15 neighbors, 5 dimensions, cosine), k-means (10 starts), class-based TF-IDF | fixed K | its cluster | same K |
| FASTopic | FASTopic 1.0.1, 200 epochs, given the BGE-M3 vectors and the shared vocabulary | fixed K | largest weight | same K |
| BERTopic HDBSCAN | as above with HDBSCAN (excess of mass) | found by the model | its cluster, or -1 | minimum group size 4, 6, 8, 10, 12, 15 |
| BERTopic HDBSCAN+outliers | as BERTopic HDBSCAN, then each left-out work goes to the nearest topic centre ('reduce_outliers', strategy 'embeddings') and the topic words are recounted with the same fixed vocabulary ('update_topics') | found by HDBSCAN | its cluster or the nearest one | same sizes |
| Top2Vec | Top2Vec 1.0.36, same UMAP and HDBSCAN, topic words nearest to the topic vector, topics merged below a cosine distance of 0.01 | found by the model | nearest topic vector | same sizes |

Every setting ran with seeds 0 to 4. The seed changes the starting point of LDA, the randomized SVD of NMF's NNDSVDA start, the UMAP layout of BERTopic and Top2Vec, the k-means starts and FASTopic's initialization. NMF is therefore not identical across seeds: on the English abstracts its runs are the same for K = 5 and 8 (stability 1.0), almost the same at K = 10 (0.996), but at K = 15 they reach an ARI of 0.82 to 0.88 to seed 0 (stability 0.85).

## Adjustments needed to give every model the same input

- **BERTopic, characters.** In its English mode, BERTopic deletes every character that is not a letter, digit or space before counting words, which turned 'essential_oil' into 'essentialoil'. The language was set to 'multilingual', which only skips that deletion because the embeddings are given.
- **BERTopic, vocabulary.** BERTopic counts words in one joined document per topic. The first full run gave it the document-frequency limits of the other models, which there meant "in at least 2 topics and at most half of them": a different vocabulary for every number of topics, and an error when HDBSCAN found only 2 topics (minimum group size 10 and 15). The counter now receives the shared vocabulary as a fixed list and the whole grid was run again; the 40 BERTopic k-means runs of the first run were discarded.
- **Top2Vec.** A small class returns the saved vector of each text and encodes each vocabulary word once with BGE-M3 (two-word terms with a space). Its tokenizer returns the corpus tokens restricted to the shared vocabulary. Top2Vec keeps a word that occurs more than 'min_count' times; with 'min_count=1' every word of the shared vocabulary stays (each is in at least 2 works), so Top2Vec uses that vocabulary unchanged. The default of 50 would leave almost no vocabulary in 244 abstracts.
- **FASTopic.** Its preprocessing only splits the tokens of notebook 02, with the same document-frequency limits, and the BGE-M3 vectors are passed as preset embeddings.

## Corrections of 2026-11-20

A code review found two problems in the Top2Vec runs of 2026-11-18 and asked for an HDBSCAN variant that covers every work.

- **Top2Vec did not use the saved vectors.** With 'use_embedding_model_tokenizer=False', Top2Vec 1.0.36 embeds the tokens joined by spaces, not the raw text, so the cache keyed by the raw texts never matched and BGE-M3 encoded bags of lemmas. The option is now True: Top2Vec embeds the raw texts, which hit the saved vectors, and the tokenizer is used only for the vocabulary. The encoder counts the strings that came from the saved vectors. Test on the English abstracts: with the old option, 2,692 strings were encoded (2,448 vocabulary words and the 244 documents) and none came from the saved vectors; with the new one, the 244 document vectors equal the saved ones and nothing but the vocabulary is encoded.
- **Topic merging.** Top2Vec merges topics whose centres are closer than 'topic_merge_delta' (default 0.1). It is set to 0.01. With the saved vectors the change did not alter any topic count in the test (seed 0, every minimum size, English and Portuguese abstracts: 10, 8, 7, 5, 4, 3 topics on English with 0.1, 0.01 or no merging). The old runs, on lemma bags, fell to 1 or 2 topics at minimum sizes 10 to 15 (English, seed 0: 13, 9, 4, 1, 2, 1).
- **BERTopic HDBSCAN+outliers.** A new model in the grid: BERTopic HDBSCAN followed by BERTopic's outlier reduction by embeddings and a recount of the topic words with the same fixed vocabulary. The original variant is kept. Test (English, seed 0): minimum size 6, 11 topics, 57 works left out before and none after; minimum size 10, 3 topics, 49 left out before and none after; works already in a topic keep it, and each topic still has 25 words.
- **Rerunning one model or input.** 'MODELS_TO_RUN' lists the models to run and 'INPUTS_TO_RUN' the inputs; their old lines in `data/runs_<input>.jsonl` are removed and the others kept (tested on a copy: removing Top2Vec kept the 190 other runs of the English file).
- **Shared code.** The document-frequency limits and the counter come from `topic_words.py` (one definition for notebooks 03 and 04), and TF-IDF is computed from the same counts ('TfidfTransformer'; the largest difference from the former 'TfidfVectorizer' matrix was 3e-16).

## Rerun of 2026-11-20

After the corrections of notebooks 02 and 02b, the whole grid ran again on the three inputs (750 runs, 32.6 min). Later the same day the complete PDF of one work (1314) was converted, and only the full-text input was run again ('INPUTS_TO_RUN'); its numbers below are those of that last run.

**What changed for the English and Portuguese abstracts.** The vocabulary gained 4 English and 2 Portuguese tokens (the names freed by the spelling guard), so the word lists, coherence and the LDA, NMF and FASTopic runs changed slightly. BERTopic's partitions come from the vectors, which did not change: BERTopic HDBSCAN gives the same topic counts and the same left-out works as before.

**Top2Vec no longer collapses.** With the saved BGE-M3 vectors it finds a number of topics close to BERTopic HDBSCAN on the same vectors (mean over 5 seeds):

| Minimum group size | 4 | 6 | 8 | 10 | 12 | 15 |
|---|---|---|---|---|---|---|
| Top2Vec, English, before | 15.0 | 6.8 | 3.4 | 2.4 | 1.8 | 1.0 |
| Top2Vec, English, now | 15.6 | 11.2 | 5.8 | 4.2 | 3.2 | 2.8 |
| Top2Vec, Portuguese, before / now | 13.2 / 12.6 | 7.0 / 7.2 | 4.4 / 5.8 | 2.4 / 3.6 | 1.2 / 3.2 | 1.0 / 2.8 |
| BERTopic HDBSCAN, English | 15.8 | 8.6 | 6.0 | 4.2 | 2.4 | 2.8 |

Its word lists are still the weakest (NPMI around -0.45 on the English abstracts, against 0.07 to 0.09 for NMF): the topic words of Top2Vec are the vocabulary words whose vectors lie nearest to the topic vector, and in BGE-M3 these are often rare or generic words that do not occur together in the abstracts.

**BERTopic HDBSCAN+outliers** gives every work of the input a topic at every setting (coverage 1.0 on English, 0.996 on Portuguese, where one work has no abstract) and keeps the topic counts of BERTopic HDBSCAN.

The scores and the choice among these runs are in notebook 05b.

## Environment

- Date: 2026-11-18; corrections tested and the whole grid rerun on 2026-11-20 (the full-text input once more after work 1314)
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; torch 2.15.0+cu132; sentence-transformers 5.7.0; bertopic 0.17.4; umap-learn 0.6.0; hdbscan 0.8.44; top2vec 1.0.36; fastopic 1.0.1; scikit-learn 1.9.1
