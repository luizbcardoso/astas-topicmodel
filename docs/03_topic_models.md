# 03 Topic models

Notebook `03_topic_models.ipynb`. Inputs: `data/corpus_<input>.jsonl` for the three inputs (`en`, `pt`, `fulltext`). Outputs: `data/embeddings_bge_m3_<input>.npy` (one vector per work) and `data/runs_<input>.jsonl` (one line per run). Run: 2026-11-18 (English), the Portuguese and full-text inputs the same evening.

## One output for every model

Every run is reduced to the same output: the topic of each work (-1 when left out) and the 25 top words of each topic, from one shared vocabulary per input, so notebook 05b scores every model with the same code. A run line holds the input, model, setting, seed, number of topics, works left out, work ids, assignments, word lists and time.

## Shared inputs

- **Vocabulary.** The tokens of notebook 02, kept when they appear in at least 2 works and in at most half of them: 2,448 tokens and 27,758 occurrences for the English abstracts.
- **Embeddings.** BGE-M3 ('BAAI/bge-m3', Chen et al., 2024) turns each text into a normalized vector of 1,024 numbers (14.8 s for the English abstracts on the GPU). It is the model of the qualification run, multilingual, and reads up to 8,192 tokens, so no abstract is cut; the introduction and the conclusion are embedded separately and averaged. The same vectors feed BERTopic, Top2Vec and FASTopic, so their differences come from the models, not the representation.

## The models

| Model | Library | Number of topics | Assignment | Settings |
|---|---|---|---|---|
| LDA | scikit-learn, batch variational inference, 100 iterations, priors 1/K | fixed K | most probable topic | K = 5, 8, 10, 12, 15, 20, 25, 30 |
| NMF | scikit-learn, TF-IDF, NNDSVDA start, 1000 iterations | fixed K | largest weight | same K |
| BERTopic k-means | BERTopic 0.17.4, UMAP (15 neighbors, 5 dimensions, cosine), k-means (10 starts), class-based TF-IDF | fixed K | its cluster | same K |
| FASTopic | FASTopic 1.0.1, 200 epochs, given the BGE-M3 vectors and the shared vocabulary | fixed K | largest weight | same K |
| BERTopic HDBSCAN | as above with HDBSCAN (excess of mass) | found by the model | its cluster, or -1 | minimum group size 4, 6, 8, 10, 12, 15 |
| Top2Vec | Top2Vec 1.0.36, same UMAP and HDBSCAN, topic words nearest to the topic vector | found by the model | nearest topic vector | same sizes |

Every setting ran with seeds 0 to 4. The seed changes the starting point of LDA, the randomized SVD of NMF's NNDSVDA start, the UMAP layout of BERTopic and Top2Vec, the k-means starts and FASTopic's initialization. NMF is therefore not identical across seeds: on the English abstracts its runs are the same for K = 5 and 8 (stability 1.0), but at K = 15 they reach an ARI of 0.82 to 0.88 to seed 0 (stability 0.84).

## Adjustments needed to give every model the same input

- **BERTopic, characters.** In its English mode, BERTopic deletes every character that is not a letter, digit or space before counting words, which turned 'essential_oil' into 'essentialoil'. The language was set to 'multilingual', which only skips that deletion because the embeddings are given.
- **BERTopic, vocabulary.** BERTopic counts words in one joined document per topic. The first full run gave it the document-frequency limits of the other models, which there meant "in at least 2 topics and at most half of them": a different vocabulary for every number of topics, and an error when HDBSCAN found only 2 topics (minimum group size 10 and 15). The counter now receives the shared vocabulary as a fixed list and the whole grid was run again; the 40 BERTopic k-means runs of the first run were discarded.
- **Top2Vec.** A small class returns the saved vector of each text and encodes each vocabulary word once with BGE-M3 (two-word terms with a space). Its tokenizer returns the corpus tokens restricted to the shared vocabulary, and 'min_count=1' keeps words that occur more than once; the default of 50 would leave almost no vocabulary in 244 abstracts.
- **FASTopic.** Its preprocessing only splits the tokens of notebook 02, with the same document-frequency limits, and the BGE-M3 vectors are passed as preset embeddings.

## Environment

- Date: 2026-11-18
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; torch 2.15.0+cu132; sentence-transformers 5.7.0; bertopic 0.17.4; umap-learn 0.6.0; hdbscan 0.8.44; top2vec 1.0.36; fastopic 1.0.1; scikit-learn 1.9.1
