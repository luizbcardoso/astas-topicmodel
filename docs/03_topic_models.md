# 03 Topic models

Notebook: `03_topic_models.ipynb`. Input: `data/corpus.jsonl`. Outputs: `data/embeddings_bge_m3.npy` (one vector per work) and `data/runs.jsonl` (one line per run). Run: 2026-11-18.

## One output for every model

Each family names and assigns topics in its own way, so every run is reduced to the same two things: the topic of each of the 244 works (-1 when the model leaves a work out) and the 25 top words of each topic, all taken from one shared vocabulary. Notebook 05 then scores every model with the same code. A run line holds the model, the setting, the seed, the number of topics, the number of works left out, the assignments, the word lists and the time.

## Shared inputs

- **Vocabulary.** The tokens of notebook 02, kept when they appear in at least 2 works and in at most half of them: 2,448 tokens and 27,758 occurrences.
- **Embeddings.** BGE-M3 ('BAAI/bge-m3', Chen et al., 2024) turns each English abstract into a normalized vector of 1,024 numbers, in 14.8 s on the GPU. It is the model of the qualification run, it is multilingual, and it reads up to 8,192 tokens, so no abstract is cut. The same vectors feed BERTopic, Top2Vec and FASTopic, so their differences come from the models and not from the representation.

## The models

| Model | Library | Number of topics | Assignment | Settings |
|---|---|---|---|---|
| LDA | scikit-learn, batch variational inference, 100 iterations, priors 1/K | fixed K | most probable topic | K = 5, 8, 10, 12, 15, 20, 25, 30 |
| NMF | scikit-learn, TF-IDF, NNDSVDA start, 1000 iterations | fixed K | largest weight | same K |
| BERTopic k-means | BERTopic 0.17.4, UMAP (15 neighbors, 5 dimensions, cosine), k-means (10 starts), class-based TF-IDF | fixed K | its cluster | same K |
| FASTopic | FASTopic 1.0.1, 200 epochs, given the BGE-M3 vectors and the shared vocabulary | fixed K | largest weight | same K |
| BERTopic HDBSCAN | as above with HDBSCAN (excess of mass) | found by the model | its cluster, or -1 | minimum group size 4, 6, 8, 10, 12, 15 |
| Top2Vec | Top2Vec 1.0.36, same UMAP and HDBSCAN, topic words nearest to the topic vector | found by the model | nearest topic vector | same sizes |

Every setting ran with seeds 0 to 4. The seed changes the starting point of LDA, the UMAP layout of BERTopic and Top2Vec, the k-means starts and FASTopic's initialization. NMF's start is computed from the data, so its five runs are identical, which is itself a result about stability.

## Adjustments needed to give every model the same input

- **BERTopic, characters.** In its English mode, BERTopic deletes every character that is not a letter, digit or space before counting words, which turned 'essential_oil' into 'essentialoil'. The language was set to 'multilingual', which only skips that deletion because the embeddings are given.
- **BERTopic, vocabulary.** BERTopic fits its word counter on one joined document per topic, not per work. The first full run passed it the same document-frequency limits as the other models (in at least 2 documents, in at most half), which there meant "in at least 2 topics and at most half of the topics": a different vocabulary for every number of topics, and an error when HDBSCAN found only 2 topics (minimum group size 10 and 15). The counter now receives the shared vocabulary as a fixed list, and the whole grid was run again; the 40 BERTopic k-means runs of the first run were discarded.
- **Top2Vec.** It embeds documents and vocabulary words through the function it receives. A small class returns the saved vector of each abstract and encodes each vocabulary word once with BGE-M3 (two-word terms with a space). Its tokenizer returns the corpus tokens restricted to the shared vocabulary, and 'min_count=1' keeps words that occur more than once. Its default 'min_count=50' would have left almost no vocabulary in 244 abstracts.
- **FASTopic.** Its preprocessing was replaced by one that only splits the tokens of notebook 02 with the same document-frequency limits, and the BGE-M3 vectors were passed as preset embeddings. Its 'fit_transform' returns the top words and the document-topic weights together.

## Environment

- Date: 2026-11-18
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; torch 2.15.0+cu132; sentence-transformers 5.7.0; bertopic 0.17.4; umap-learn 0.6.0; hdbscan 0.8.44; top2vec 1.0.36; fastopic 1.0.1; scikit-learn 1.9.1
