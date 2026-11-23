# References checked for the Scientometrics paper

Checked 2026-11-19 against Crossref, arXiv, OpenAlex, JMLR, ACL Anthology, Zenodo, PLOS ONE and Frontiers. Claim notes come from the abstract or the full text, as stated.

## 1. Journal rules (Scientometrics, Springer)

Source: https://link.springer.com/journal/11192/submission-guidelines (read 2026-11-19).

- **Abstract**: 150 to 250 words, with no undefined abbreviations and no unspecified references.
- **Keywords**: 4 to 6, for indexing.
- **Title page**: a concise, informative title; author names; affiliations (institution, department, city, state, country); a corresponding author with an active e-mail; 16-digit ORCID if available. Acknowledgments go in a separate section on the title page.
- **Review**: single-blind ("This journal follows a single-blind reviewing procedure"), so no anonymisation is needed.
- **Statements and Declarations** (the heading to use), placed before the reference list:
  - Funding: required, for funded and unfunded work alike.
  - Competing interests: required, financial and non-financial, covering the last 3 years. Also entered in the submission system. Submissions without them "will be returned as incomplete".
  - Data availability: "All original research must include a data availability statement." It says how to reach the data, or the conditions if the data cannot be shared.
  - Ethics approval and consent: only for research with humans or animals.
  - Author contributions: recommended, not mandatory (free text or CRediT).
  - Generative AI: language models cannot be authors. Their use must be documented in Methods. AI-assisted copy editing need not be declared.
- **References**: cited in the text "by name and year in parentheses". The list holds only works cited and published or accepted, sorted alphabetically by first author, with journal and book titles in italics. APA 7 is encouraged for author lists: all authors up to 20; for more, the first 19, an ellipsis, then the last author. Include DOIs as full links ("https://doi.org/..."). Personal communications and unpublished works go in the text only.
- **Structure**: no section order is prescribed (no mandatory IMRaD). At most three levels of headings. Define abbreviations at first use. Use footnotes, not endnotes, and no footnote that is only a citation.
- **Figures**: supplied electronically. Vector art as EPS with fonts embedded; halftones as TIFF; MS Office files accepted. Name files Fig1, Fig2, and so on. Line art at 1200 dpi or more with lines of at least 0.1 mm (0.3 pt); halftones at 300 dpi or more; combination art at 600 dpi or more. Lettering in Helvetica or Arial, 8 to 12 pt at final size. Captions go in the manuscript, starting with bold "Fig." and the number, without a final full stop. Widths are 84 mm or 174 mm for large-format journals and 119 mm for small-format ones; the page does not say which applies to Scientometrics. Colour online is free.
- **Length**: no word or page limit is stated.
- **Files**: Word is the default (plain 10-pt Times Roman suggested; tables made with the table function). LaTeX is accepted, using the Springer Nature LaTeX template. Editable source files are required.

## 2. Verified references (APA 7)

Status: **OK** means it exists and matches the description in the task or in docs/00_research_design.md. **CHANGED** means a detail differs from what we had. **NOT FOUND** means the work could not be found.

1. Abdelrazek, A., Eid, Y., Gawish, E., Medhat, W., & Hassan, A. (2023). Topic modeling algorithms and applications: A survey. *Information Systems, 112*, Article 102131. https://doi.org/10.1016/j.is.2022.102131 **OK**

2. Angelov, D. (2020). *Top2Vec: Distributed representations of topics* (arXiv:2008.09470). arXiv. https://doi.org/10.48550/arXiv.2008.09470 **OK**

3. Artifex Software. (2026). *pymupdf4llm* (Version 2.1) [Computer software]. https://github.com/pymupdf/pymupdf4llm **OK**. Software form: the repository belongs to the PyMuPDF/Artifex organisation and the licence is AGPL-3.0. PyPI lists no author. Version 2.1 was uploaded on 2026-11-02, the version in docs/02b.

4. Barrett, J. (2024). *OpenAlex topic classification v1: Model artifacts and training data* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.10568402 **OK**. This is the v1 model and its test split; the v2 README uses it.

5. Bianchi, F., Terragni, S., & Hovy, D. (2021). Pre-training is a hot topic: Contextualized document embeddings improve topic coherence. In *Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 2: Short Papers)* (pp. 759–766). Association for Computational Linguistics. https://doi.org/10.18653/v1/2021.acl-short.96 **OK** (this one is from docs/00).

6. Blei, D. M. (2012). Probabilistic topic models. *Communications of the ACM, 55*(4), 77–84. https://doi.org/10.1145/2133806.2133826 **OK**

7. Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet allocation. *Journal of Machine Learning Research, 3*, 993–1022. https://www.jmlr.org/papers/v3/blei03a.html **OK**. It has no DOI. Do not confuse it with the NIPS 14 short version (2002, https://doi.org/10.7551/mitpress/1120.003.0082).

8. Campello / McInnes HDBSCAN. The software paper is: McInnes, L., Healy, J., & Astels, S. (2017). hdbscan: Hierarchical density based clustering. *Journal of Open Source Software, 2*(11), Article 205. https://doi.org/10.21105/joss.00205 **CHANGED**: Campello is not an author of the JOSS paper. If the algorithm itself is cited, use Campello, Moulavi and Sander (2013, PAKDD, LNCS 7819), which was not checked here.

9. Chen, J., Xiao, S., Zhang, P., Luo, K., Lian, D., & Liu, Z. (2024). M3-Embedding: Multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation. In *Findings of the Association for Computational Linguistics: ACL 2024* (pp. 2318–2335). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.findings-acl.137 **OK** (BGE-M3). The published title is "M3-Embedding", not "BGE M3".

10. Churchill, R., & Singh, L. (2022). The evolution of topic modeling. *ACM Computing Surveys, 54*(10s), 1–35. https://doi.org/10.1145/3507900 **OK**

11. Dieng, A. B., Ruiz, F. J. R., & Blei, D. M. (2020). Topic modeling in embedding spaces. *Transactions of the Association for Computational Linguistics, 8*, 439–453. https://doi.org/10.1162/tacl_a_00325 **OK**. This paper defines topic diversity as the share of unique words among the top 25 words of all topics.

12. Egger, R., & Yu, J. (2022). A topic modeling comparison between LDA, NMF, Top2Vec, and BERTopic to demystify Twitter posts. *Frontiers in Sociology, 7*, Article 886498. https://doi.org/10.3389/fsoc.2022.886498 **OK**. The claim is supported by the full text: it ranks "BERTopic and NMF, followed by Top2Vec and LDA", and LDA gave "more universal and irrelevant topics". Caveat: the judgment is mostly qualitative ("based on human interpretation") and the data are 31,800 tweets, so say so when citing.

13. Gemma Team. (2026). *Gemma 4 technical report* (arXiv:2607.02770). arXiv. https://doi.org/10.48550/arXiv.2607.02770 **OK**. We use Gemma 4, so cite this report and not the Gemma 3 report (arXiv:2503.19786, 2025). arXiv lists 322 authors under "Gemma Team"; v1 is dated 2026-07-02 and v2 2026-07-24.

14. Grootendorst, M. (2022). *BERTopic: Neural topic modeling with a class-based TF-IDF procedure* (arXiv:2203.05794). arXiv. https://doi.org/10.48550/arXiv.2203.05794 **OK**

15. Hayes, A. F., & Krippendorff, K. (2007). Answering the call for a standard reliability measure for coding data. *Communication Methods and Measures, 1*(1), 77–89. https://doi.org/10.1080/19312450709336664 **OK**

16. Honnibal, M., Montani, I., Van Landeghem, S., & Boyd, A. (2020). *spaCy: Industrial-strength natural language processing in Python* [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.1212303 **CHANGED**: no spaCy reference by "Bouma et al." exists. This is the citation that spaCy recommends; the DOI resolves to the Zenodo concept record. Our version is 3.8.18.

17. Hosseiny Marani, A., & Baumer, E. P. S. (2023). A review of stability in topic modeling: Metrics for assessing and techniques for improving stability. *ACM Computing Surveys, 56*(5), 1–32. https://doi.org/10.1145/3623269 **OK**. It is a review, so do not cite it as an empirical stability test.

18. Hoyle, A., Goel, P., Peskov, D., Hian-Cheong, A., Boyd-Graber, J., & Resnik, P. (2021). Is automated topic model evaluation broken? The incoherence of coherence. In *Advances in Neural Information Processing Systems 34* (pp. 2018–2033). Curran Associates. https://doi.org/10.48550/arXiv.2107.02173 **OK**. The NeurIPS 2021 proceedings have no DOI, so the link is to arXiv. Author order is from arXiv: Peskov comes before Hian-Cheong.

19. Hubert, L., & Arabie, P. (1985). Comparing partitions. *Journal of Classification, 2*(1), 193–218. https://doi.org/10.1007/BF01908075 **OK**

20. Lamirel, J.-C., Lareau, F., Prouteau, T., & Malaterre, C. (2026). Bag-of-words or embedding-based topic models? Comparing LDA, BERTopic, and six other methods. *Scientometrics, 131*(9), 6213–6237. https://doi.org/10.1007/s11192-026-05745-4 **OK**. It is 2026 (online 2026-08-03), and Prouteau is the third author. The corpus is 16,917 philosophy of science articles. The eight methods are LDA, NMF, CFMf-R, CFMf-e-R, CFMf-e-U-R, Top2Vec, BERTopic and HD-BERTopic. The claim is supported by the abstract: Top2Vec has "high coherence and diversity but low recall and interpretability", BERTopic "marginally outperforms LDA in coherence but not recall", and the conclusion stresses "the enduring relevance" of bag-of-words models. Do not confuse it with the earlier conference version: Lamirel, Lareau & Malaterre (2025), "Old but not obsolete: Bag-of-words vs. embeddings in topic modeling", ISSI 2025, https://doi.org/10.51408/issi2025_127, which compares 4 models.

21. Lau, J. H., Newman, D., & Baldwin, T. (2014). Machine reading tea leaves: Automatically evaluating topic coherence and topic model quality. In *Proceedings of the 14th Conference of the European Chapter of the Association for Computational Linguistics* (pp. 530–539). Association for Computational Linguistics. https://doi.org/10.3115/v1/E14-1056 **OK**

22. Lee, D. D., & Seung, H. S. (1999). Learning the parts of objects by non-negative matrix factorization. *Nature, 401*(6755), 788–791. https://doi.org/10.1038/44565 **OK**

23. Leydesdorff, L., & Nerghes, A. (2017). Co-word maps and topic modeling: A comparison using small and medium-sized corpora (*N* < 1,000). *Journal of the Association for Information Science and Technology, 68*(4), 1024–1035. https://doi.org/10.1002/asi.23740 **OK**. Online since 2016-12-21. The abstract finds co-word and topic-model results "significantly uncorrelated" on n = 687, and says topic modeling "does not replace co-word mapping in small and medium-sized sets". It is a direct support for the small-corpus caveat.

24. McInnes, L., Healy, J., & Melville, J. (2018). *UMAP: Uniform manifold approximation and projection for dimension reduction* (arXiv:1802.03426). arXiv. https://doi.org/10.48550/arXiv.1802.03426 **OK**. The software paper is a separate work: McInnes, L., Healy, J., Saul, N., & Großberger, L. (2018). UMAP: Uniform manifold approximation and projection. *Journal of Open Source Software, 3*(29), Article 861. https://doi.org/10.21105/joss.00861

25. OurResearch. (2026). *OpenAlex topic classification* (Version 2.0.0) [Computer software and model]. GitHub. https://github.com/ourresearch/openalex-topic-classification **OK**, but it is documentation only. No paper or technical report on v2 was found. The README (local clone, commit 98df3b9) is the only source for these facts: a Qwen3-8B classifier, 4,516 topics, 81.7% versus 24.8% primary-topic accuracy against an answer key from two LLM judges, 83% versus 75% agreement with arXiv categories, and a tie on the v1 CWTS test split. Cite them as self-reported.

26. Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://www.jmlr.org/papers/v12/pedregosa11a.html **OK** (no DOI).

27. Pham, C. M., Hoyle, A., Sun, S., Resnik, P., & Iyyer, M. (2024). TopicGPT: A prompt-based topic modeling framework. In *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)* (pp. 2956–2984). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.naacl-long.164 **OK**

28. Priem, J., Piwowar, H., & Orr, R. (2022). *OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts* (arXiv:2205.01833). arXiv. https://doi.org/10.48550/arXiv.2205.01833 **OK**

29. Prouteau, T., Lareau, F., Dugué, N., Lamirel, J.-C., & Malaterre, C. (2026). When numbers tell half the story: Human-metric alignment in topic model evaluation. In *Proceedings of the Fifteenth Language Resources and Evaluation Conference (LREC 2026)* (pp. 5970–5980). European Language Resources Association. https://doi.org/10.63317/387fiwstpipw **CHANGED**: docs/00 cites the arXiv preprint (2603.01945), but the paper was published at LREC 2026 (Palma, 11–16 May 2026), so cite that version. The DOI resolves to lrec.elra.info/lrec2026-main-474. Content from the abstract: six models (LDA, NMF, Top2Vec, BERTopic, CFMF, CFMF-emb), about 4,000 human annotations, a philosophy of science corpus. Word intrusion and coherence metrics "do not always align, particularly in specialized domains", and the paper proposes a new task, Topic Word Mixing, which aligns with diversity metrics. Supported claim: automatic metrics and human judgments diverge in specialized domains. It does not rank the models overall.

30. Řehůřek, R., & Sojka, P. (2010). Software framework for topic modelling with large corpora. In *Proceedings of the LREC 2010 Workshop on New Challenges for NLP Frameworks* (pp. 45–50). ELRA. https://is.muni.cz/publication/884893/en **OK** (from known bibliographic data; Crossref has no DOI for it). gensim 4.4.0.

31. Röder, M., Both, A., & Hinneburg, A. (2015). Exploring the space of topic coherence measures. In *Proceedings of the Eighth ACM International Conference on Web Search and Data Mining* (pp. 399–408). ACM. https://doi.org/10.1145/2684822.2685324 **OK**

32. Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics, 20*, 53–65. https://doi.org/10.1016/0377-0427(87)90125-7 **OK**

33. Rüdiger, M., Antons, D., Joshi, A. M., & Salge, T.-O. (2022). Topic modeling revisited: New evidence on algorithm performance and quality metrics. *PLOS ONE, 17*(4), Article e0266325. https://doi.org/10.1371/journal.pone.0266325 **OK**. All three claims are supported by the full text:
    - "For a small number of clusters k with k<20, non-negative matrix factorization (NMF) outperforms all other algorithms."
    - Coherence "does not correlate with accuracy".
    - "Sampling-based LDA has considerable result dispersion, and hence its application requires repeated runs".

    Caveats: the repeated-runs advice is for LDA, and NMF shows almost no dispersion. Only LSA, NMF, PLSA, LDA variants and k-means were compared, with no BERTopic or other embedding models. The ground truth is English Wikipedia categories.

34. Singh, A., D'Arcy, M., Cohan, A., Downey, D., & Feldman, S. (2023). SciRepEval: A multi-format benchmark for scientific document representations. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 5548–5566). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.emnlp-main.338 **OK** (the SPECTER2 paper).

35. Stammbach, D., Zouhar, V., Hoyle, A., Sachan, M., & Ash, E. (2023). Revisiting automated topic model evaluation with large language models. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 9348–9357). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.emnlp-main.581 **OK**. Checked in the PDF: the rating prompt asks to "rate how related the following words are to each other on a scale from 1 to 3", which matches the 3-point scale we use.

36. Suominen, A., & Toivanen, H. (2016). Map of science with topic modeling: Comparison of unsupervised learning and human-assigned subject classification. *Journal of the Association for Information Science and Technology, 67*(10), 2464–2476. https://doi.org/10.1002/asi.23596 **OK**. Online since 2015. The abstract concludes that neither approach is superior and that the choice depends on the aim of the analysis.

37. Terragni, S., Fersini, E., Galuzzi, B. G., Tropeano, P., & Candelieri, A. (2021). OCTIS: Comparing and optimizing topic models is simple! In *Proceedings of the 16th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations* (pp. 263–270). Association for Computational Linguistics. https://doi.org/10.18653/v1/2021.eacl-demos.31 **OK** (this one is from docs/00).

38. van Eck, N. J., & Waltman, L. (2024, January 24). *An open approach for classifying research publications*. Leiden Madtrics, CWTS. https://www.leidenmadtrics.nl/articles/an-open-approach-for-classifying-research-publications **OK**. This is the v1 topic source with CWTS: 71 million publications in OpenAlex (2000–2023), extended direct citation with Leiden clustering, 4,521 / 917 / 20 areas, and labels by GPT-3.5 Turbo. OpenAlex kept 4,516 of these as its topics.

39. Vasilas, K., Frost, M., Spalevic, M., Haustein, S., Wang, L., & Kozlowski, D. (2026). *Assessing the quality of OpenAlex Topics as a classification system* [Conference paper]. 30th International Conference on Science and Technology Indicators (STI-ENID 2026), Antwerp. Zenodo. https://doi.org/10.5281/zenodo.22656226 **OK**. This is the independent evaluation. It is research in progress: 837 works hand-coded across 8 fields, label precision from 54.2% to 82.7%, with label-scope and assignment errors. It evaluates v1 (citation clusters), not v2.

40. Vinh, N. X., Epps, J., & Bailey, J. (2010). Information theoretic measures for clusterings comparison: Variants, properties, normalization and correction for chance. *Journal of Machine Learning Research, 11*, 2837–2854. https://www.jmlr.org/papers/v11/vinh10a.html **CHANGED**: docs/00 cites the ICML 2009 paper (https://doi.org/10.1145/1553374.1553511). The JMLR 2010 paper, with this longer title, is the standard reference for AMI as used in scikit-learn. It has no DOI.

41. Wu, X., Nguyen, T., & Luu, A. T. (2024). A survey on neural topic models: Methods, applications, and challenges. *Artificial Intelligence Review, 57*(2), Article 18. https://doi.org/10.1007/s10462-023-10661-7 **OK**

42. Wu, X., Nguyen, T., Zhang, D. C., Wang, W. Y., & Luu, A. T. (2024). FASTopic: Pretrained Transformer is a fast, adaptive, stable, and transferable topic model. In *Advances in Neural Information Processing Systems 37* (pp. 84447–84481). Curran Associates. https://doi.org/10.52202/079017-2683 **CHANGED**: docs/00 has an arXiv DOI, but the NeurIPS proceedings now carry a Curran DOI (Crossref), so use that one.

43. Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng, B., Yu, B., Gao, C., Huang, C., Lv, C., Zheng, C., Liu, D., Zhou, F., Huang, F., Hu, F., Ge, H., Wei, H., Lin, H., Tang, J., . . . Qiu, Z. (2025). *Qwen3 technical report* (arXiv:2505.09388). arXiv. https://doi.org/10.48550/arXiv.2505.09388 **OK**. It has 60 authors, so the list follows the APA rule of 19 names, an ellipsis, then the last author.

44. Yang, X., Zhao, H., Phung, D., Buntine, W., & Du, L. (2025). LLM reading tea leaves: Automatically evaluating topic models with large language models. *Transactions of the Association for Computational Linguistics, 13*, 357–375. https://doi.org/10.1162/tacl_a_00744 **CHANGED**: docs/00 cites the 2024 arXiv preprint, but it is now published in TACL 2025.

## 3. Related works (theses, single programmes, local versus global classification)

- de Souza, M., & Souza, R. R. (2021). Mapeamento de conhecimento científico: Modelagem de tópicos das teses e dissertações do Programa de Pós-Graduação em Ciência da Informação da UFMG. *Em Questão, 27*(3), 228–250. https://doi.org/10.19132/1808-5245273.228-250. The paper applies LDA with 6 to 20 topics to the theses and dissertations of one Brazilian graduate programme; 14 topics were the most cohesive and were related to the programme's research lines. It is the closest precedent: same unit of analysis, one model, no comparison.
- Sugimoto, C. R., Li, D., Russell, T. G., Finlay, S. C., & Ding, Y. (2011). The shifting sands of disciplinary development: Analyzing North American library and information science dissertations using latent Dirichlet allocation. *Journal of the American Society for Information Science and Technology, 62*(1), 185–204. https://doi.org/10.1002/asi.21435. LDA on 3,121 LIS dissertations (1930–2009) traced how the field's topics changed over time. It is the classic topic-model-on-dissertations study in a scientometrics journal and a precedent for our time analysis.
- Xie, Q., & Waltman, L. (2025). A comparison of citation-based clustering and topic modeling for science mapping. *Scientometrics, 130*(5), 2497–2522. https://doi.org/10.1007/s11192-025-05324-z. In cardiovascular research, topics and citation clusters overlapped weakly (rarely more than a third of the documents shared). OpenAlex v1 topics are citation clusters, so this predicts only partial agreement between our text topics and OpenAlex.
- Suominen and Toivanen (2016), item 36 above. A topic model of Finnish science is compared with human-assigned subject classification, and neither is judged superior. It is the earlier local-versus-classification comparison.
- Tan, T., Clark, O. J., Derry, M. J., Millar, P., Nentwich, M., Pickston, J., Terrill, N., Wagner, A., Walters, A. C., Watson, M., Rocca-Serra, P., Sansone, S.-A., & Collins, S. P. (2026). Topic classification of synchrotron experiment proposals using the OpenAlex model: Enhancing metadata granularity and assessing live service feasibility. *Journal of Synchrotron Radiation, 33*(5), 1589–1604. https://doi.org/10.1107/S1600577526006685. The OpenAlex classifier was applied to 5,384 texts outside OpenAlex; for 74.2% of the 209 expert-rated proposals, at least one topic was unanimously judged relevant. It is the only other use of the classifier on non-indexed documents, as we do. The author order is from the search result and should be checked on the IUCr page before submission.
- Thelwall, M., & Pinfield, S. (2024). The accuracy of field classifications for journals in Scopus. *Scientometrics, 129*(2), 1097–1117. https://doi.org/10.1007/s11192-023-04901-4. Scopus journal fields often do not match the articles' titles and abstracts, and how often varies sharply by field. It supports treating any global classification (ASJC, OpenAlex) as a reference, not ground truth.

No topic-modeling study of nanoscience theses, and none comparing a graduate programme's topics with OpenAlex topics, was found in Scientometrics, JASIST, QSS or the Journal of Informetrics. This is a gap the paper can claim, with the caveat that the search was not exhaustive.

- Cardoso et al. (2026), preprint of the pipeline paper (submitted to Disciplinarum Scientia, not published). DOI 10.13140/RG.2.2.15334.59204 resolves (HTTP 302 on 2026-11-23); DataCite metadata not yet available, title taken from /home/lb/astas-minimal/paper/paper.md.
