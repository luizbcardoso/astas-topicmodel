# Research design: topic models for the PPGNano corpus

Written 2026-11-18, before any modeling code. It records what the literature says, what was decided and why, so the paper's background and methodology can be written from it. Decisions taken with Luiz on the same day: the paper targets a scientometrics journal (English, author-year references), and topic quality is judged by automatic metrics plus language-model raters, with the human questionnaire left as future work (its material is still exported to `validation/` by notebook 07).

Target format, Scientometrics (Springer), as far as checked on 2026-11-18: abstract of 150 to 250 words without undefined abbreviations or references; references cited by name and year, listed alphabetically following APA 7, with DOIs as full links. Keywords and the declarations block still to be checked on the submission page before writing.

## 1. Starting point

- Artigo 1 delivered 244 distinct works of PPGNano (collection 280), 180 dissertations and 64 theses from 2008 to 2026. About 80% of the keywords are used by a single work, so keywords cannot describe the subjects. The abstracts hold about 90 thousand words per language.
- All 244 works have an English abstract (median 342 words, from 113 to 821); 243 have a Portuguese one; titles exist only in Portuguese; 236 have English keywords.
- Qualification run (April 2026, 234 works, BERTopic with BGE-M3, minimum topic size 5): keywords alone gave 3 weak topics; title, abstract and keywords gave 12 topics. Two problems were seen: academic words ("study", "results") dominated topics, and Portuguese and English forms of the same concept split topics.
- Only 20 UFN dissertations are indexed in OpenAlex (checked 2026-11-18), so the PPGNano works must be classified by us, not looked up.

**Decision 1, input.** The English abstract of each of the 244 works is the modeling text. It is the only field complete in one language, it removes the language split of the qualification run, and it is the language the OpenAlex classifier and most embedding models were trained on. Keywords enter only in a sensitivity run of the chosen model. The 2 undated works are modeled but left out of the time plots.

## 2. Families of topic models

Surveys group the methods in families (Churchill; Singh, 2022; Abdelrazek et al., 2023; Wu; Nguyen; Luu, 2024). One representative of each family is compared, so the paper answers which kind of model suits a small corpus of theses, not only which library.

| Family | Model | Why it is in | Reference |
|---|---|---|---|
| Probabilistic, bag of words | LDA | The baseline every comparison uses | Blei; Ng; Jordan (2003); Blei (2012) |
| Matrix factorization | NMF | Often matches BERTopic on coherence; best for fewer than about 20 topics in a ground-truth test | Lee; Seung (1999); Rüdiger et al. (2022) |
| Embeddings and clustering | BERTopic | Most used modern model; ASTAS qualification run | Grootendorst (2022) |
| Embeddings and clustering | Top2Vec | Same family, different way of naming topics | Angelov (2020) |
| Neural topic model | FASTopic | Recent, reported as fast and stable | Wu et al. (2024) |
| Large language model | TopicGPT | Topics written by a language model, with descriptions | Pham et al. (2024) |
| Supervised classifier (reference) | OpenAlex topics v2 | The global taxonomy, used for the local versus global comparison | OpenAlex (2026) |

LDA's original paper (JMLR) has no DOI, so it is cited together with Blei (2012), which has one.

Left out: CTM and ETM (neural models that need far more than 244 documents to train; mentioned in related work, Bianchi; Terragni; Hovy, 2021; Dieng; Ruiz; Blei, 2020).

## 3. What comparative studies found

- **Egger and Yu (2022)**, LDA, NMF, Top2Vec and BERTopic on tweets: BERTopic and NMF were the most useful; LDA the weakest.
- **Rüdiger et al. (2022)**, LDA variants, NMF, LSA, PLSA and k-means against a known Wikipedia clustering: NMF best below about 20 topics, sampling LDA above; no internal metric, coherence included, tracked accuracy reliably; they recommend repeated runs, reporting accuracy next to coherence, and testing on one's own data.
- **Lamirel et al. (2026)**, Scientometrics, eight methods on 16,917 philosophy of science articles: Top2Vec has high coherence and diversity but low recall and interpretability; BERTopic slightly beats LDA on coherence but not on recall. The bag-of-words models remain competitive.
- **Prouteau et al. (2026)**, about 4,000 human annotations on six models: word intrusion and coherence do not always agree in specialized domains; human-perceived distinctness follows diversity.
- **Leydesdorff and Nerghes (2017)**, corpora under 1,000 documents: topic models organized words very differently from co-word maps, sometimes by linguistic rather than semantic similarity. Our corpus (244) is in this small range, so stability and preprocessing need care.
- **Suominen and Toivanen (2016)**: a topic model of Finnish science against a human-assigned classification. Neither is superior; automated topics reveal new bodies of knowledge that fixed taxonomies miss. This is the frame of our local versus global comparison.

**Decision 2.** No single metric chooses the model. Every model is reduced to the same output (a partition of the 244 works and a top-word list per topic) and scored on several independent criteria; the choice is a documented trade-off, then frozen.

## 4. Evaluation

| # | Criterion | Measure | Reference |
|---|---|---|---|
| i | Word coherence | C_V and NPMI of the top 10 words, on the lemmatized corpus | Röder; Both; Hinneburg (2015); Lau; Newman; Baldwin (2014) |
| ii | Distinct topics | Topic diversity, share of unique words in the top 25 | Dieng; Ruiz; Blei (2020) |
| iii | Coverage | Share of works assigned to a topic (outliers excluded) | |
| iv | Document grouping | Silhouette in an embedding space the models did not use (SPECTER2) | Rousseeuw (1987); Singh et al. (2023) |
| v | Stability | Mean adjusted Rand index between runs with 5 seeds | Hosseiny Marani; Baumer (2023); Hubert; Arabie (1985) |
| vi | Interpretability | Two local language models from different families (Qwen3-14B, Gemma 4) rate each topic's 10 words on the 3-point scale of Stammbach et al. (2023), with their prompt; their agreement by Krippendorff's ordinal alpha | Stammbach et al. (2023); Hoyle et al. (2021); Hayes; Krippendorff (2007) |
| vii | External agreement | Adjusted mutual information with OpenAlex subfields and with the main supervisor | Vinh; Epps; Bailey (2009) |

Notes:
- Coherence is kept because reviewers expect it, but Hoyle et al. (2021) and Rüdiger et al. (2022) show it can disagree with humans and with accuracy, which is why criteria vi and vii exist.
- The silhouette uses SPECTER2, not BGE-M3, because BERTopic and Top2Vec cluster BGE-M3 vectors and would be favored. This follows the pipeline rule of validating with signals the method did not use.
- For TopicGPT and OpenAlex, which give labels rather than word lists, the top words of each group come from class-based TF-IDF over its works, the same procedure BERTopic uses.
- Number of topics: LDA, NMF and FASTopic are run for K from 5 to 30; BERTopic and Top2Vec over minimum cluster sizes; TopicGPT finds its own. Each model is reported at its best setting by a rule fixed in advance (highest NPMI among settings with diversity at least 0.7), and all models are also compared at one common K so the conclusion does not depend on K.
- Tuning uses only automatic metrics and a fixed grid; the chosen model is frozen before the OpenAlex comparison.
- Final model (added 2026-11-18, before any result): every model at its chosen setting is ranked on each criterion where higher is better (coverage, NPMI, C_V, diversity, silhouette, stability, rating, supervisor agreement), with equal weights; the lowest mean rank wins. The frozen run is the seed of that setting with the highest mean adjusted Rand index to the other seeds, the most typical run.
- Word intrusion with language models (Stammbach et al., 2023, second task) was left out: it needs sampled intruder words and more runs, and the rating task alone was the one they found closest to human ratings.
- TopicGPT is run with the authors' prompts and a local model instead of the official package, whose dependencies (vLLM, cloud SDKs) would replace the torch version used by the rest of the project (details in `docs/04_topicgpt.md`).

## 5. OpenAlex: classifier and local versus global

**The classifier.** OpenAlex assigns each work up to three of 4,516 topics, each inside a subfield, field and domain built with CWTS from citation clusters. Version 2 (October 2026) is a Qwen3-8B with a classification head trained on two million choices made by a large language model; it reads "Title, Abstract (first 4000 characters), Venue", cut at 384 tokens. Its own benchmark gives 81.7% primary-topic accuracy on random works, against 24.8% for version 1, but the answer key was written by language models, not people. An independent check of the earlier version found precision from 54.2% to 82.7% depending on the field (Zenodo, 2026), and a study that applied the model to texts outside OpenAlex (synchrotron proposals) found partial agreement with experts. OpenAlex topics are therefore a reference, not ground truth.

**Two routes, compared on the same works.**
1. Hosted: `POST https://api.openalex.org/text/topics` with title and abstract, version 2. Limit of 2000 characters of title plus abstract, so the abstract is cut; the classifier itself cuts at 384 tokens, about the same length.
2. Local: weights from `tools/download.py` (about 15 GB). bf16 needs about 25 GB, so on the RTX A4000 the encoder is loaded in 8 bits with bitsandbytes and the official head is applied unchanged. Agreement with the hosted route on the 244 works says whether the local run can replace the paid one.

**Local versus global, three views.**
1. Crosswalk on the same works: local topic against OpenAlex topic and subfield; for each local topic the dominant OpenAlex topic and its share; adjusted mutual information; a Sankey or heat map.
2. Meaning: the label and words of each local topic and the name, description and keywords of each OpenAlex topic are embedded with the same model; nearest OpenAlex topics by cosine. Where views 1 and 2 agree, the match is solid; where they differ, it is discussed.
3. Trends: for each matched OpenAlex topic, the yearly share of works in the world and in Brazil from 2008 to 2025 (API group_by), against the share of the local topic in each period (2008 to 2014, 2015 to 2020, 2021 to 2026). Topics are read as growing with the world, ahead of it, behind it, or local niches.

## 6. Cost estimate for OpenAlex (prices of 2026-11-18)

1 credit = US$0.0001. Each key has US$1 free per day.

| Task | Calls | Cost |
|---|---|---|
| Tag 244 PPGNano works, version 2 | 244 text calls at US$0.01 | US$2.44 |
| Optional: same works with version 1, to compare | 244 | US$2.44 |
| Topic list with descriptions | GitHub file or about 23 list calls | free to US$0.01 |
| Trends, about 60 topics, world and Brazil, plus totals | about 200 group_by calls | US$0.02 |
| Optional: all 1085 works of the five programs | 841 more | US$8.41 |

The core plan costs under US$3 and fits the free tier in three days (100 tagged works per day, one key). Buying US$5 lets it run in one go with room for a re-run; US$15 covers every optional line. Prepaid credit expires three months after purchase. Only key A is used; key B stays as backup.

## 7. Schedule to 2026-11-30

| Day | Work |
|---|---|
| Nov 18 | Literature, design, environment (this document) |
| Nov 19 | 02_corpus and 03_topic_models |
| Nov 20 | 04_topicgpt and the metrics of 05_evaluation |
| Nov 21 | Language-model raters, choice of model; OpenAlex tagging starts (needs the key in `.env`) |
| Nov 22 | Local classifier, 06_openalex crosswalk, alignment and trends |
| Nov 23 | 07_final_topics: topics over time, supervisors, topic cards |
| Nov 24 to 27 | Paper draft and review loop |
| Nov 28 to 30 | Buffer and dissertation chapter |

## 8. References (DOIs checked on Crossref or arXiv, 2026-11-18)

- Abdelrazek, A. et al. Topic modeling algorithms and applications: a survey. Information Systems, 112, 102131, 2023. DOI 10.1016/j.is.2022.102131.
- Angelov, D. Top2Vec: distributed representations of topics. arXiv, 2020. DOI 10.48550/arXiv.2008.09470.
- Bianchi, F.; Terragni, S.; Hovy, D. Pre-training is a hot topic: contextualized document embeddings improve topic coherence. ACL-IJCNLP 2021 (short), p. 759-766. DOI 10.18653/v1/2021.acl-short.96.
- Blei, D. M. Probabilistic topic models. Communications of the ACM, 55(4), p. 77-84, 2012. DOI 10.1145/2133806.2133826.
- Blei, D. M.; Ng, A. Y.; Jordan, M. I. Latent Dirichlet allocation. Journal of Machine Learning Research, 3, p. 993-1022, 2003 (no DOI).
- Churchill, R.; Singh, L. The evolution of topic modeling. ACM Computing Surveys, 54(10s), p. 1-35, 2022. DOI 10.1145/3507900.
- Dieng, A. B.; Ruiz, F. J. R.; Blei, D. M. Topic modeling in embedding spaces. TACL, 8, p. 439-453, 2020. DOI 10.1162/tacl_a_00325.
- Egger, R.; Yu, J. A topic modeling comparison between LDA, NMF, Top2Vec, and BERTopic to demystify Twitter posts. Frontiers in Sociology, 7, 886498, 2022. DOI 10.3389/fsoc.2022.886498.
- Grootendorst, M. BERTopic: neural topic modeling with a class-based TF-IDF procedure. arXiv, 2022. DOI 10.48550/arXiv.2203.05794.
- Hosseiny Marani, A.; Baumer, E. P. S. A review of stability in topic modeling. ACM Computing Surveys, 56(5), p. 1-32, 2023. DOI 10.1145/3623269.
- Hoyle, A. et al. Is automated topic model evaluation broken? The incoherence of coherence. NeurIPS 2021. arXiv DOI 10.48550/arXiv.2107.02173.
- Hubert, L.; Arabie, P. Comparing partitions. Journal of Classification, 2(1), p. 193-218, 1985. DOI 10.1007/BF01908075.
- Lamirel, J.-C.; Lareau, F.; Prouteau, T.; Malaterre, C. Bag-of-words or embedding-based topic models? Comparing LDA, BERTopic, and six other methods. Scientometrics, 131(9), p. 6213-6237, 2026. DOI 10.1007/s11192-026-05745-4.
- Lau, J. H.; Newman, D.; Baldwin, T. Machine reading tea leaves. EACL 2014, p. 530-539. DOI 10.3115/v1/E14-1056.
- Lee, D. D.; Seung, H. S. Learning the parts of objects by non-negative matrix factorization. Nature, 401, p. 788-791, 1999. DOI 10.1038/44565.
- Leydesdorff, L.; Nerghes, A. Co-word maps and topic modeling: a comparison using small and medium-sized corpora (N < 1,000). JASIST, 68(4), p. 1024-1035, 2017. DOI 10.1002/asi.23740.
- Pham, C. M. et al. TopicGPT: a prompt-based topic modeling framework. NAACL 2024, p. 2956-2984. DOI 10.18653/v1/2024.naacl-long.164.
- Prouteau, T. et al. When numbers tell half the story: human-metric alignment in topic model evaluation. arXiv, 2026. arXiv 2603.01945.
- Röder, M.; Both, A.; Hinneburg, A. Exploring the space of topic coherence measures. WSDM 2015, p. 399-408. DOI 10.1145/2684822.2685324.
- Rousseeuw, P. J. Silhouettes. Journal of Computational and Applied Mathematics, 20, p. 53-65, 1987. DOI 10.1016/0377-0427(87)90125-7.
- Rüdiger, M. et al. Topic modeling revisited: new evidence on algorithm performance and quality metrics. PLOS ONE, 17(4), e0266325, 2022. DOI 10.1371/journal.pone.0266325.
- Singh, A. et al. SciRepEval: a multi-format benchmark for scientific document representations. EMNLP 2023, p. 5548-5566. DOI 10.18653/v1/2023.emnlp-main.338.
- Stammbach, D. et al. Revisiting automated topic model evaluation with large language models. EMNLP 2023, p. 9348-9357. DOI 10.18653/v1/2023.emnlp-main.581.
- Suominen, A.; Toivanen, H. Map of science with topic modeling: comparison of unsupervised learning and human-assigned subject classification. JASIST, 67(10), p. 2464-2476, 2016. DOI 10.1002/asi.23596.
- Terragni, S. et al. OCTIS: comparing and optimizing topic models is simple! EACL 2021 demos, p. 263-270. DOI 10.18653/v1/2021.eacl-demos.31.
- Vinh, N. X.; Epps, J.; Bailey, J. Information theoretic measures for clusterings comparison. ICML 2009, p. 1073-1080. DOI 10.1145/1553374.1553511.
- Wu, X.; Nguyen, T.; Luu, A. T. A survey on neural topic models: methods, applications, and challenges. Artificial Intelligence Review, 57(2), 18, 2024. DOI 10.1007/s10462-023-10661-7.
- Wu, X. et al. FASTopic: pretrained transformer is a fast, adaptive, stable, and transferable topic model. NeurIPS 2024. arXiv DOI 10.48550/arXiv.2405.17978.
- Yang, X. et al. LLM reading tea leaves: automatically evaluating topic models with large language models. arXiv, 2024. DOI 10.48550/arXiv.2406.09008.
- OpenAlex. Topic classification v2, text tagging endpoint and pricing. 2026. github.com/ourresearch/openalex-topic-classification; help.openalex.org/api/tag-aboutness; help.openalex.org/access/pricing.
- To verify before citing: the Zenodo evaluation of OpenAlex Topics (record 22656226) and the synchrotron proposals study (Journal of Synchrotron Radiation, 2026).

## Environment

- Date: 2026-11-18
- Machine: Intel i7-13700, NVIDIA RTX A4000 16 GB (driver 597.16), WSL2 Linux 6.6, 7.8 GB RAM
- Python 3.12.16; torch 2.15.0+cu132; transformers 4.57.6; sentence-transformers 5.7.0; bertopic 0.17.4; top2vec 1.0.36; fastopic 1.0.1; gensim 4.4.0; scikit-learn 1.9.1; umap-learn 0.6.0; hdbscan 0.8.44; spacy 3.8.18 (en_core_web_sm 3.8.0); bitsandbytes 0.50.2; duckdb 2.0.0; pandas 3.1.1
