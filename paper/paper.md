# Automatic Mapping of Research Lines on Nanosciences Literature with Topic Modeling, LLMs and the OpenAlex classifier¹

Luiz Batista Cardoso², Mauricio Pereira Braga³, Gabriel Azenha Fachim⁴, William Leonardo da Silva⁵ and Mirkos Ortiz Martins⁶

¹ Research work developed in the Graduate Program in Nanosciences of Universidade Franciscana, part of the first author's dissertation, built on the records gathered by Cardoso et al. (2026, preprint submitted for publication).

² Graduate student, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. Corresponding author. E-mail: luiz.bcardoso@ufn.edu.br. ORCID: https://orcid.org/0009-0003-7344-4008

³ Graduate student, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. E-mail: mauricio.pereira@ufn.edu.br. ORCID: https://orcid.org/0009-0003-4346-5836

⁴ Graduate student, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. E-mail: gabriel.afachim@ufn.edu.br. ORCID: https://orcid.org/0009-0002-8511-4025

⁵ Professor, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. E-mail: w.silva@ufn.edu.br. ORCID: https://orcid.org/0000-0002-7804-9678

⁶ Professor, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. E-mail: mirkos@ufn.edu.br. ORCID: https://orcid.org/0000-0002-3983-1624

## Abstract

Brazilian graduate programs keep their theses in digital libraries, but what each program studies is seldom summarized, and these works rarely reach the databases that classify world research. Following the extraction of the records of the Graduate Program in Nanosciences of Universidade Franciscana, 244 works defended from 2008 to 2026, this study investigated how to map its research lines with topic models guided and checked by local language models, and compared them with the classification of the open database OpenAlex. Eight methods were run 753 times on abstracts in two languages and on full-text sections, scored with the same measures. A fixed ranking rule chose non-negative matrix factorization with ten topics on the English abstracts, identical on every run. The ten lines form three areas, formulations for health, nanomaterials and their uses, and cancer bioinformatics. Labels written by language models put 68 to 70% of the theses back in their line, and sorting each work by nanosystem and application revealed a shift from carbon nanotubes toward lipid carriers, nanoemulsions and water treatment. The OpenAlex classifier, run on a desktop computer, matched its online service for 235 of the 244 works but spread them over 92 topics in 17 fields, across the local grouping, and its subjects changed with the turnover of supervisors more than with world trends. Topic modeling gives the program's own map, and OpenAlex places it in world research. Future work will validate the map with the program's members and apply the pipeline to other programs.

**Keywords:** Brazil, Graduate programs, Non-negative matrix factorization, Text mining, Theses and dissertations

## 1 Introduction

In the context of academic research, graduate programs record their dissertations and theses in digital libraries. In Brazil, these libraries feed a national catalog, and each record carries the title, the abstracts, the supervisors and the full text of the work. Read one at a time, the records serve whoever looks for a specific study. Taken together, they could also show what a program studies, how its subjects change and where they stand in world research, questions that matter to the program, to its evaluators and to students choosing where to apply.

The case of this study is the graduate program in Nanosciences of Universidade Franciscana, in southern Brazil, whose first master's dissertation was defended in 2008 and first doctoral thesis in 2015. A companion study by the same authors, submitted for publication and available as a preprint (Cardoso et al., 2026), gathered and cleaned its records into 244 distinct works. Their keywords cannot describe its subjects, since 81% of the 655 distinct English keywords appear in a single work. The records also carry a research line, but that field holds a few broad areas of the national funding agencies, such as 'Interdisciplinar' or an engineering code. A summary must therefore come from the texts themselves.

Topic modeling is the usual way to find subjects in a collection of texts without reading every one. A model groups documents that use similar words and describes each group by its most typical words (Blei, 2012). Some models count words, some group texts by their meaning, and the newest ask a large language model, the kind of system behind conversational assistants, to write the topics. Comparisons disagree on which works best, and most use thousands of documents (Egger & Yu, 2022; Rüdiger et al., 2022; Lamirel et al., 2026), while a single program has a few hundred.

A local map also raises the question of how the program relates to world research. The open database OpenAlex (Priem et al., 2022) classifies every indexed work into one of about 4,500 topics, grouped in subfields, fields and domains (van Eck & Waltman, 2024). Theses are seldom among them. In November 2026, OpenAlex listed 6,884 works of the university but only 20 dissertations. OpenAlex released the model it uses to classify new works (OurResearch, 2026), so the program's works can be classified the same way, compared with the local subjects and followed over time against the world and Brazil.

This study was guided by four research questions (RQ). RQ1 asks which topic model gives a useful and stable map of the 244 works. RQ2 tests if the text used changes that map, comparing the English abstract, the Portuguese abstract, the introduction and conclusion of the full text, and abstract and full text combined. RQ3 asks whether language models can name and check the topics and add a second view of the works, by nanosystem, application and method. RQ4 looks at where the program sits in world research, if a free local copy of the OpenAlex classifier can replace its online service, and whether the program follows the world over time or rather its own supervisors.

The general objective of this work was to find the research lines of a graduate program from the texts of its works, check them, and place them in the global landscape of OpenAlex. The specific objectives were i) to review the families of topic modeling methods, how they are evaluated and how language models now take part in both, ii) to prepare three inputs from the same works, including sections taken from the full texts, iii) to run every method over a grid of settings, score all runs with the same measures and choose one by a ranking rule, iv) to test whether the text changes the map, v) to label and check the topics with these assistants and describe each work by facets, vi) to classify the works with the OpenAlex classifier, locally and through its service, and compare both classifications, and vii) to compare the change of each research line over time with the world, Brazil and the supervisors. Fig. 1 summarizes the process and the main results. The next section presents the models, their evaluation, the state of the art with language models and the related work, the third the data and methods, the fourth the results and their discussion, and the last the conclusions.

**Fig. 1** The process and the main results of the study

![Graphical abstract](../images/diagram1_graphical_abstract.png)

## 2 Background and related work

This section presents the models compared, how their quality is measured, how language models changed both tasks, and the studies closest to this one.

### 2.1 Families of topic models

Surveys group topic models into families by the way they represent a text (Churchill & Singh, 2022; Abdelrazek et al., 2023). The oldest family counts words. Latent Dirichlet Allocation (LDA) assumes that each document mixes a few topics and each topic is a distribution over words, and it estimates both from the counts (Blei et al., 2003). Non-negative matrix factorization (NMF) reaches a similar result by algebra, splitting the table of word weights per document into two smaller tables with no negative entries, one of documents by topics and one of topics by words (Lee & Seung, 1999).

A second family starts from embeddings, lists of numbers produced by a language model so that texts with similar meaning lie close to each other. BERTopic compresses these vectors with Uniform Manifold Approximation and Projection (UMAP) (McInnes et al., 2018), groups them either with k-means, which needs the number of groups, or with HDBSCAN, which finds it from the density of the points and may leave some documents out (McInnes et al., 2017), and describes each group by the words that set it apart (Grootendorst, 2022). Top2Vec names each group by the words nearest to its center (Angelov, 2020). FASTopic, a recent neural model, learns topics from given embeddings and is reported to be fast and stable (Wu et al., 2024). Finally, TopicGPT asks a large language model to propose labels while reading the documents, merges them and assigns each document to one label (Pham et al., 2024). Such different models call for measures that judge all of them on equal terms.

### 2.2 Evaluating topic models

No single measure decides which model is better. Coherence asks whether the top words of a topic tend to occur together, usually through the normalized pointwise mutual information (NPMI) of word pairs or the related C_V measure (Röder et al., 2015), and higher is better. NPMI goes from -1, for terms that never meet, through 0, for pairs that meet by chance, to 1, for pairs that always appear together. Counted on a large reference corpus such as Wikipedia, it tracks human judgments closely (Lau et al., 2014). Diversity is the share of distinct words among the top words of all topics, from 0 to 1, where higher means less repetition between topics (Dieng et al., 2020). Stability asks whether repeated runs give the same grouping (Hosseiny Marani & Baumer, 2023), commonly measured by the adjusted Rand index (ARI), which is 1 for identical partitions and close to 0 for random ones, so higher is better (Hubert & Arabie, 1985).

These measures have known limits. Hoyle et al. (2021) showed that automatic coherence can disagree with human judgment, and Rüdiger et al. (2022) found that coherence did not track accuracy against a known classification. Prouteau et al. (2026) found that automatic measures and human judgments do not always align, particularly in specialized domains (their corpus was philosophy of science). Coherence is therefore best combined with measures of grouping, coverage and stability, and with some reading of the topics, which language models now offer at scale.

### 2.3 Language models in topic modeling

Large language models have entered topic modeling in two ways. In the first, they write the topics themselves, as in TopicGPT (Pham et al., 2024), PromptTopic (Wang et al., 2023) and the concept induction of LLooM, which asks for named concepts with explicit inclusion criteria (Lam et al., 2024). Early studies found readable topic titles (Mu, Dong, et al., 2024), but later work found topics of uneven breadth, some unsupported by the texts (Mu, Bai, et al., 2024), documents left without a topic and many calls (Yang et al., 2024), and trouble with domain-specific collections unless people guide the process (Li et al., 2025). In the second way, a language model only names groups found by another method, and studies in scientometrics report that such labels can match those written by people (Kozlowski et al., 2026; Murray et al., 2026). Smetana and Khazanovich (2026) also assigned categories to engineering articles from abstracts and full texts, with a modest accuracy on a manual check.

Retrieval-augmented generation, which retrieves passages for a model to read, is used mostly to answer questions or summarize collections (Edge et al., 2024; Murugaraj et al., 2025), and only one preprint found used it to discover topics (Spielberger et al., 2025). The same models now also judge topics. Their ratings agree with people on word lists (Stammbach et al., 2023; Yang, X., et al., 2025) and on document groups (Hoyle et al., 2025), but their reliability varies with the task (Bavaresco et al., 2025), and small changes in the prompt can change the conclusions of a study (Baumann et al., 2025). Scientometrics has been urged to match each use of these tools to its task and goal (Lepori et al., 2026).

Two further questions shape the design of this study. The first is the text. Studies with LDA found that full texts give more coherent topics than abstracts, most of all in small collections (Syed & Spruit, 2017; Cao et al., 2023), yet embedding models read a limited span, so long documents must be cut into parts or reduced to selected sections. The second is the global reference. Language model classifiers now place papers in fixed schemes of fields with good accuracy (Shahi & Hummel, 2025), and OpenAlex adopted one, but the independent checks of its topics assessed the earlier version (Vasilas et al., 2026) or documents of another kind (Tan et al., 2026), and maps built from text and from citations capture different subjects (Bascur et al., 2025; Constantino et al., 2025). This evidence comes mostly from thousands of documents, which leads to the studies closest to a single program.

### 2.4 Related work

Comparisons on tweets and scientific articles show that the classic models remain competitive. Egger and Yu (2022), reading the topics of 31,800 tweets, found BERTopic and NMF the most useful and LDA the weakest. Among the classic methods it compared against known categories, Rüdiger et al. (2022) reported NMF the best below 20 topics, and Lamirel et al. (2026), on 16,917 philosophy of science articles, saw Top2Vec low in recall and the word-count models close to the newer ones. Leydesdorff and Nerghes (2017) found that, in sets of fewer than a thousand documents, topic models and co-word maps gave significantly different results, a warning for small collections.

Topic models have also been applied to dissertations and theses. Sugimoto et al. (2011) used LDA on 3,121 dissertations in library and information science to trace how the field changed over eight decades, and de Souza and Souza (2021) fitted LDA to the works of a single Brazilian graduate program, finding 14 topics related to its research lines. Both used a single model, so they could not say whether another would describe the program differently.

Relating such topics to an established classification has been treated as a dialogue rather than a test. Suominen and Toivanen (2016) compared a topic model of Finnish science with a classification assigned by people and found neither superior. Xie and Waltman (2025) found that text-based groups and citation clusters overlap only partly, and Thelwall and Pinfield (2024) showed that the field labels of a major database often disagree with the articles' titles and abstracts. OpenAlex topics come from citation clusters (van Eck & Waltman, 2024) and are assigned to new works by a classifier whose earlier version reached a precision from 54% to 83% by field (Vasilas et al., 2026). Tan et al. (2026) applied it to synchrotron proposals outside OpenAlex, and experts judged at least one of its answers relevant for most of them. No study was found, in a search that was not exhaustive, that classified the works of a graduate program with it, a case where every work counts, no citations link the documents and the results must be repeatable on one desktop computer.

## 3 Data and methods

The study was organized as a pipeline of Jupyter notebooks, one per stage, each reading the files written by the previous one, so that any stage can be repeated alone. Fig. 2 shows the stages that lead to the final topics as a diagram of the Unified Modeling Language (UML), where the black dot is the start, rounded boxes are actions, arrows give their order and the circled dot is the end. Three later notebooks read the final topics to validate them, extract facets and compare every grouping. Every number in this text can be traced to a log line or a file of results in the repository given in the Statements and Declarations.

**Fig. 2** Activity diagram of the pipeline up to the final topics, with the notebook that runs each step

![Activity diagram](../images/diagram2_activity.png)

### 3.1 Corpus and inputs

The corpus is the 244 dissertations and theses of the Nanosciences program, 180 master's dissertations and 64 doctoral theses, defended from 2008 to 2026. For the time analysis they were split into three periods, from 2008 to 2014 (76 works, master's only), from 2015 to 2020 (84) and from 2021 to 2026 (82), and the two works without a defense date were left out of this analysis only.

The main input is the English abstract, the only text available for all 244 works in one language and the language in which the OpenAlex classifier and the embedding models were mostly trained. The Portuguese abstract, present for 243 works, formed a second input. The third came from the full texts, on the premise that the introduction and the conclusion state the problem and the findings in the authors' words, while the chapters of methods and results are dominated by technical detail.

The repository lists 291 files in Portable Document Format (PDF) for the 244 works, often a complete and a partial version. One file per work was kept, the complete text when it could be downloaded and the partial version for 6 works, and each was converted in 79 minutes to Markdown, a plain text format that marks headings, with pymupdf4llm 2.1 (Artifex Software, 2026), which recognizes headings by their font. The introduction was taken from the first heading 'INTRODUÇÃO' followed by at least 100 words, which skips the table of contents, and the conclusion from the last heading such as 'CONCLUSÃO' or 'CONSIDERAÇÕES FINAIS' before the appendices and the last reference list, which skips the conclusions of articles attached to some theses, each ending at the next main chapter. Both sections were found, in Portuguese, in 238 works, which formed the third input, and the body, from the introduction to the end of the conclusion, in 239, used later as an independent check.

The texts were reduced to lists of words with spaCy (Honnibal et al., 2020), keeping the base form of nouns, proper nouns and adjectives. Words about writing a thesis rather than its subject ('study', 'result', 'objective') and generic adjectives ('high', 'new') were removed, singular and plural forms were unified unless the ending was typical of a Latin name, and frequent pairs such as 'zeta_potential' were joined with gensim (Řehůřek & Sojka, 2010). Words found in fewer than two works or in more than half of them were dropped, which gave each input one vocabulary shared by every model. Table 1 describes the three inputs.

**Table 1** The three inputs prepared from the same works

| Measure | English abstracts | Portuguese abstracts | Introduction and conclusion |
|---|---|---|---|
| Works | 244 | 243 | 238 |
| Median words per work | 342 | 366 | 1,482 |
| Words kept after cleaning | 31,388 | 29,997 | 121,962 |
| Distinct words shared by the models | 2,452 | 2,496 | 6,514 |

### 3.2 Models and settings

Six models were compared, with BERTopic in three variants, so that the answer to RQ1 speaks of kinds of model and not only of libraries. LDA and NMF ran in scikit-learn (Pedregosa et al., 2011), the others in their own libraries. LDA, NMF, FASTopic and the k-means variant need the number of topics K, which took eight values from 5 to 30. The HDBSCAN variant and Top2Vec find the number themselves from a minimum group size, which took six values from 4 to 15 works. A third variant moved each work left out by HDBSCAN to the nearest topic, the remedy its documentation offers. Each setting was run with five seeds, which change the random starting point, giving 250 runs per input and 750 in all.

Every run was reduced to the same output, the topic of each work and the 25 top words of each topic from the shared vocabulary. The embedding models all received the same vectors, computed by the multilingual model BGE-M3 (Chen et al., 2024), so that their differences come from the models and not from the representation, and the libraries were adjusted to use the shared vocabulary.

TopicGPT was rewritten with the prompts published by its authors, because the official package would replace libraries used by the rest of the pipeline and relies on cloud services. It ran with Qwen3-14B (Yang, A., et al., 2025), an openly released language model, served locally with its reasoning mode turned off and temperature zero. Its topics are labels, so their top words were taken with the same class-based weighting that BERTopic uses, over the works assigned to each label. A full run needed about 500 calls to the model and about an hour, so it was run three times with different reading orders and on the English abstracts only, bringing the total to 753 runs.

### 3.3 Measures and the choice of a model

Table 2 lists the criteria. Coherence was computed as NPMI and C_V on the modeled texts and as NPMI on a larger reference. For the English abstracts, the reference was built from 18,400 abstracts of articles and reviews indexed by OpenAlex from 2008 to 2025, up to 200 from each of the 92 OpenAlex topics where the program's works fall, with 1.46 million words after cleaning. For the Portuguese inputs it was the body of the same works, without the introduction and conclusion when these were the modeled text, so that reference is longer but not independent. The silhouette was measured in SPECTER2, an embedding model trained on scientific papers (Singh et al., 2023) that no topic model used. The rating was given by Qwen3-14B and by Gemma 4 (Gemma Team, 2026), a smaller model from another developer, with the published prompt of Stammbach et al. (2023), and their agreement was measured by Krippendorff's ordinal alpha, 1 for full agreement and 0 for agreement by chance (Hayes & Krippendorff, 2007).

**Table 2** Criteria applied to every run

| Criterion | Measure | Better |
|---|---|---|
| Coherence | NPMI of the top 10 words on the modeled texts and on the reference, and C_V, counted as one criterion | Higher |
| Diversity | Share of distinct words among the top 25 words of all topics | Higher |
| Coverage | Share of the 244 works that receive a topic | Higher |
| Grouping | Silhouette (Rousseeuw, 1987) in SPECTER2 | Higher |
| Stability | Mean ARI between the five runs of a setting | Higher |
| Rating | Mean score from 1 to 3 given to the top 10 words by two language models | Higher |
| Supervisor agreement | Adjusted mutual information (AMI) between the topics and the main supervisors of the works (Vinh et al., 2010) | Higher |

The agreement with supervisors assumes that a supervisor tends to work on a few subjects, so a useful map should partly follow them. AMI corrects for chance, so it is near 0 for unrelated groupings and 1 for identical ones, and higher means closer. The silhouette and the supervisor agreement were computed over all 244 works, with the works left out of a model counted as one group, so that leaving works out does not pay.

The choice followed four steps. First, for each model and input, the setting with the highest internal NPMI among those with diversity of at least 0.7 and at least five effective topics, the exponential of the entropy of the topic sizes, which rules out maps where one or two groups hold almost every work. When no setting met both thresholds, the most diverse one was taken, as happened for LDA and Top2Vec on the English abstracts. Second, within each input, the model with the lowest mean rank over the seven criteria, first place being the best on a criterion, with equal weights and ties sharing the mean rank. Its sensitivity was checked by 15 variants, the full ranking with ties given the best position and each criterion left out in turn under both ways of treating ties. Third, among the winners of the three inputs that cover at least 90% of the works, the input with the lowest mean rank over the criteria that do not depend on its own text, that is, all but coherence. Fourth, the seed whose partition agreed most with the other four was kept as the final run. These rules are the second version, written after a first round and told at the start of the results. OpenAlex entered the choice only through the coherence reference, sampled from the topics of the program's works, and the agreement with those topics was measured after the choice.

### 3.4 Independent checks of the choice

Three checks used information that the ranking did not use. The first compared the partitions with the full texts. The 239 bodies were cut into pieces of about 1,000 words, embedded with BGE-M3 and averaged per work, and the share of each work's ten nearest bodies in the same topic was compared with the share expected from 100 random shuffles of the labels. This lift over chance is higher when the topics follow the full texts better. The second refitted each model on 20 bootstrap samples drawn with replacement and compared the resulting partition of all 244 works with the original one. The third ran the three inputs on the 238 works they share. In addition, BERTopic with outliers reassigned was rerun with fewer UMAP neighbors, 5 and 10 instead of 15, as one might try on a small corpus, and its best setting joined the English ranking as a ninth candidate. Finally, each work received the normalized sum of its abstract and body vectors, and k-means with ten groups was run on these combined vectors and, as a control, on the abstract vectors alone.

### 3.5 Labels, validation and facets

Qwen3-14B wrote a label for each final topic, at first from its top ten words and the titles of its three most representative works, then, in a second version, from up to 15 titles of the topic. No retrieval-augmented generation was used in this or any other step, since each prompt holds the whole text it needs, one record or the titles of one topic.

The validation followed the design of a check by people, with language models in their place. The first step was an expert reading. A language model, Claude (Anthropic), was asked to act as a nanoscience reviewer, read the titles of all 244 works under their topic and record the common theme, which works fit it and whether each label names it. The expert reader was thus a model and not a person. In the second step, each record was shown with the ten labels to two local models, Qwen3-14B, which wrote them, and Gemma 4, which did not, and each model chose one. If the labels describe their topics, the models should put the works back where NMF put them, measured by accuracy, the share of records put back, and Cohen's kappa, which is 1 for perfect agreement and 0 for chance (Cohen, 1960), higher being better for both.

Facets describe every work along separate axes, following the idea of concept induction (Lam et al., 2024) but with closed lists so the results can be counted. A local model read the title, keywords and English abstract of each work and answered in a fixed structured format with a quote from the record as evidence, the main nanosystem among 10 classes, the main application among 12, and yes or no for 8 methods. The lists were written from the expert reading and are a reading aid for this program, not a standard taxonomy. Qwen3-14B gave the answers used, and Gemma 4 answered the same prompt to measure agreement.

### 3.6 OpenAlex classification and trends

Version 2 of the OpenAlex topic classifier is a Qwen3-8B language model with a final layer over 4,516 topics, which reads the title, the abstract and the venue of a work, cut at 384 tokens, the word pieces that language models read (OurResearch, 2026). Its developers report 82% accuracy for the main topic against an answer key also written by language models. It was applied in two ways to the Portuguese title and the English abstract of each work, since no English title exists. The first was the online service of OpenAlex, which costs US$0.01 per work within a free daily allowance of US$1 per key. Only one key was used, and when the daily allowance ran out the remaining works waited for its reset. The second was the released weights on the local graphics card, loaded with 8-bit numbers so that the model fits in its memory, reading exactly the text sent to the service. The agreement between the two answered the first part of RQ4.

Each local topic was compared with the OpenAlex topics of its works, and the two classifications as a whole through AMI. For the trends, the footprint of each local topic was the set of OpenAlex topics holding at least two of its works, or its most frequent one. The yearly articles and reviews in each footprint, in the world and with an author from a Brazilian institution, were obtained from the OpenAlex service from 2008 to 2025 and divided by all articles and reviews of the same scope. The change from the first to the last period was measured for the footprint and for the program as the base 2 logarithm of the ratio of shares, positive for growth and negative for decline, adding half a work to each local count so that an absent line stays finite, and the two were compared by Spearman's rank correlation, which goes from -1 to 1 and is higher when the two put the lines in the same order. To test the role of supervisors, the expected share of each line in a period was computed as if every main supervisor kept the topic mix of all their works, so that only their arrival and departure could change it, and its change was compared with the observed one.

Finally, every grouping of the works was compared with every other through AMI, among them the topic models, the OpenAlex topic, subfield and field, the label reassignment, the facets, the main supervisor, the research line recorded in the repository, and the communities found by the Louvain method (Blondel et al., 2008) in a network of people where two works are linked by every person they share as supervisor, co-supervisor or committee member.

### 3.7 Computing environment

All the work ran on one desktop computer with an Intel Core i7-13700 processor, an NVIDIA RTX A4000 graphics card with 16 GB of memory and 12 GB of RAM for Linux inside Windows (WSL2) running Ubuntu 26.04 LTS. The graphics card computed the embeddings, served Qwen3-14B and Gemma 4 through Ollama 0.33.3 and ran the OpenAlex classifier, which needs about 25 GB in 16-bit numbers and took 8.3 GB in 8 bits. The grid of 750 runs took 33 minutes and each TopicGPT run about an hour. Every tool and model was free and ran locally, except the OpenAlex service, whose cost, about US$2.5 for the tags, stayed within its free daily allowance.

## 4 Results and discussion

The results start with what changed in the method along the way, then follow the research questions, and close with all groupings on one scale and the limitations.

### 4.1 What was tested and what changed

The first version of the ranking chose BERTopic with HDBSCAN on the introduction and conclusion, with three groups that covered only 67% of the works, because the silhouette was then computed only on the works that received a topic, diversity is higher when few groups repeat words, and the language models rated broad ones best. That map could not serve the comparison with OpenAlex or the trends, so the English NMF with 15 topics was chosen by hand. The ranking was then revised into the version of Section 3.3, and the revised rules, applied to the saved runs, chose that same NMF without a manual step. A review of the code also found errors, among them Top2Vec ignoring the saved vectors, the merging step of TopicGPT corrupting labels and the section rules missing some chapter headings, and after the fixes the full-text input grew from 196 to 238 works and the whole pipeline ran again. On the corrected data the revised rules chose NMF with ten topics on the English abstracts, while the first version still picks a five-topic NMF on the full text. A composite of automatic measures can thus prefer a coarse map, as Hoyle et al. (2021) warned for automatic evaluation in general.

### 4.2 Which model gives a useful map

Two of the criteria are enough to see why one model stood out. Coherence asks whether the top words of a topic tend to appear in the same texts, and stability asks whether a new run with another random start gives the same grouping. Fig. 3 places every model at its chosen setting on these two axes. NMF is the only one high on both, with almost identical maps on every run. BERTopic with k-means is stable but less coherent, Top2Vec is stable but its word lists hardly hang together, and LDA, FASTopic and TopicGPT change from run to run.

**Fig. 3** Coherence and stability of the models at their chosen settings on the English abstracts. Coherence is the NPMI of the top words of each topic on the modeled texts, stability the ARI between runs with five seeds, and higher is better on both. Top2Vec, far to the left, is drawn at the edge with its value

![Model choice](../images/fig10_model_choice.png)

Fig. 4 shows how six of the measures changed with the number of topics for every model on the English abstracts, with the setting chosen for each model highlighted. NMF had the highest internal coherence at almost every number of topics and the highest stability at most of them, BERTopic with HDBSCAN the highest external coherence and silhouette, while LDA and FASTopic stayed unstable at any number of topics, and BERTopic with HDBSCAN left from 10% to 25% of the works without a topic.

**Fig. 4** Measures against the number of topics, English abstracts. Each line is a model across its settings, the larger marker is the setting chosen, higher is better in every panel, and TopicGPT, with a single setting of 51 topics on average, is left out

![Measures by number of topics](../images/fig01_measures_by_topics.png)

Table 3 gives the final ranking on the English abstracts. NMF with ten topics had the lowest mean rank. It covered every work, its runs were almost identical, and it ranked first on coherence and stability and second on diversity, rating and supervisor agreement, while it ranked low on the silhouette. Its coherence lead holds on its own texts only. On the OpenAlex reference its NPMI was negative, so its top words met there less often than by chance, below LDA and both HDBSCAN variants, and the internal NPMI served both to pick its setting and in the ranking. BERTopic with outliers reassigned came second, about one rank behind, and the variant with fewer UMAP neighbors ranked just below it, so fewer neighbors did not help. NMF was first in all 15 variants of the ranking.

**Table 3** Models at their chosen settings on the English abstracts. NPMI is shown on the modeled texts and on the OpenAlex reference, and the mean rank was computed with the tuned BERTopic variant as a ninth candidate. Higher is better in every column except the mean rank, where lower is better

| Model (setting) | Coverage | NPMI | NPMI reference | Stability | Mean rank |
|---|---|---|---|---|---|
| NMF (K=10) | 1.00 | 0.088 | -0.023 | 0.996 | 2.83 |
| BERTopic HDBSCAN, outliers reassigned (min. size 6) | 1.00 | 0.053 | 0.020 | 0.48 | 3.81 |
| BERTopic k-means (K=12) | 1.00 | 0.028 | -0.034 | 0.70 | 4.74 |
| Top2Vec (min. size 10) | 1.00 | -0.460 | -0.243 | 0.74 | 4.88 |
| BERTopic HDBSCAN (min. size 6) | 0.84 | 0.067 | 0.005 | 0.40 | 4.93 |
| FASTopic (K=12) | 1.00 | -0.145 | -0.105 | 0.33 | 5.74 |
| LDA (K=5) | 1.00 | 0.005 | 0.029 | 0.32 | 6.40 |
| TopicGPT | 1.00 | -0.012 | -0.101 | 0.33 | 7.64 |

TopicGPT came last. Its three runs kept 85, 133 and 73 topics, of which 45 to 57 were used, often broad labels at the level of a discipline such as 'Materials Science' or 'Toxicology', and the runs agreed with each other at an ARI of only 0.33, where 1 would mean identical runs, since the topics changed with the reading order. This matches the uneven breadth and the need for human guidance reported for such models (Mu, Bai, et al., 2024; Li et al., 2025). The two raters agreed weakly, with an ordinal alpha of 0.42, where 1 is full agreement, on the English topics and 0.24 overall, and gave their highest mean rating to Top2Vec, whose word lists had the lowest coherence, so the ratings were kept as one criterion among seven and not as a judge.

The choice of ten topics sits inside the noise of coherence. The mean internal NPMI of NMF was 0.0883 with ten topics and 0.0879 with 15, a difference of 0.0004, and the two maps agree at an AMI of 0.69, on a scale where 1 means identical, the ten lines being mostly unions of the fifteen. The finer map gave its own line to a few studies of nanotechnology and society, which the coarser one places with carbon nanotubes, so the number remains a choice to discuss with the program.

The independent checks qualified the result without changing it. Every partition grouped the full-text bodies far above chance. At equal numbers of topics, BERTopic with k-means grouped the bodies best and NMF second at every value from 5 to 30, and at their chosen settings the two were almost tied (lift over chance 0.419 and 0.416, higher being better), while the HDBSCAN variants and Top2Vec, with fewer topics, reached higher lifts (0.43 to 0.48), although the bodies were embedded with the encoder the embedding models used. Under bootstrap resampling, BERTopic with k-means was the most robust (mean ARI 0.45, higher meaning more robust) and NMF third (0.39, interval from 0.28 to 0.52), with overlapping intervals among the first five. The near-perfect agreement of NMF across seeds thus reflects its almost deterministic start, and when the works changed every model agreed with its original partition at a mean ARI of only 0.27 to 0.45. The word-count model was therefore as good as the meaning-based ones on this corpus, in line with Lamirel et al. (2026), with BERTopic close behind and ahead on the two checks. The next question was whether the text itself mattered.

### 4.3 Does the text change the map

NMF won on every input, with 20 topics on the Portuguese abstracts and 15 on the introduction and conclusion. Over the 244 works, the English abstracts ranked first, with a mean rank of 1.50, where lower is better, against 2.00 for the introduction and conclusion and 2.50 for the Portuguese abstracts. On the 238 works that have every input, the introduction and conclusion came first instead, by a small margin (1.58 against 1.75, with the Portuguese version at 2.67), on diversity, silhouette and rating, and they suited four of the seven models run on every text best. Their chosen settings were fragile, though. Adding the complete PDF of a single work moved NMF on this input from 30 to 15 topics and BERTopic with k-means from 25 to 8. The full texts may thus give slightly better topics where they exist, which partly agrees with Syed and Spruit (2017), but the final model stayed on the English version, which covers every work and feeds the OpenAlex classifier.

The source text changed the borders of the topics more than the seed did. With the English setting and seed, NMF agreed with itself on the Portuguese abstracts at an ARI of 0.52, where 1 means the same grouping, and on the introduction and conclusion at 0.47, against 0.996 between its own runs, and the Portuguese and full-text maps agreed with the final one at an AMI of 0.56, about as much as another model on the same input. Word counts cannot mix an English abstract with a Portuguese body, since one concept would become two words, but a multilingual encoder can. In a single k-means run per setting, without intervals, the combined vectors scored better than the abstract vectors alone on every measure tested, all of them higher when better. The silhouette in SPECTER2 rose from 0.044 to 0.070, the agreement with supervisors from 0.29 to 0.35 and with OpenAlex topics from 0.302 to 0.327, and the stability across seeds from 0.39 to 0.53. Joining the full text in vector space is thus promising for a meaning-based map. The next step was to name and check the topics of the chosen one.

### 4.4 Labels, validation and facets

Table 4 lists the ten research lines by size, with the short form of their second-version labels and the results of the two validation steps. The lines are recognizable areas of nanoscience, from drug carriers tested in animals and topical nanocapsules to carbon nanotubes, graphene simulations, water treatment and liposomes.

**Table 4** The ten research lines, the works that fit the theme in the expert reading and the share of works reassigned to the line from its label (mean of two models)

| No. | Line (short label) | Fit (of works) | Reassigned |
|---|---|---|---|
| 1 | Nanocarriers for drug delivery in animals | 36 of 43 | 0.71 |
| 2 | Topical nanocapsules for drug delivery | 30 of 33 | 0.61 |
| 3 | Carbon nanotubes synthesis and properties | 20 of 31 | 0.42 |
| 4 | Nanomaterials for water pollutant removal | 21 of 25 | 0.92 |
| 5 | Graphene-molecule interactions and functionalization | 20 of 24 | 0.71 |
| 6 | Nanostructured systems with essential oils | 20 of 23 | 0.76 |
| 7 | Nanocomposites for medical and radiation use | 17 of 22 | 0.55 |
| 8 | Nanostructured formulations for disease treatment | 16 of 17 | 0.76 |
| 9 | Liposomal formulations development and characterization | 12 of 13 | 0.88 |
| 10 | Gene expression and pathways in cancer | 11 of 13 | 0.85 |

In the expert reading, 203 of the 244 works (83%) fit the theme of their topic. The most mixed one gathers carbon nanotubes with six works on nanotechnology and society and a few others, and bioinformatics shares a line with cancer studies. The first labels, written from three titles, were too narrow or wrong. Only 2 of 10 fit their topic and 3 missed it, as when the line of Amazonian fruit extracts against inflammation was called a treatment of neuropsychiatric disease. With up to 15 titles, 6 labels fit, 4 fit in part and none missed, at the cost of some detail, since the açaí extracts are no longer named. That judgment is not blind, because the same reader wrote the prompt of the second version after its reading.

The reassignment test does not depend on that reader. Given only the ten names, the two models put 68% to 70% of the works back in their NMF line, with a kappa of 0.65 to 0.66, where 1 is perfect and 0 chance, against 64% to 68% with the first version. Gemma 4, which did not write the labels, did as well as Qwen3-14B, so the result is not only a model recognizing its own words, although the two models agreed with each other (kappa 0.75 to 0.76) more than with NMF. The lines the reader found mixed tended to be put back worst (Spearman 0.60, where 1 would mean the same order, p = 0.07, not significant with ten lines), the carbon nanotube line lowest at 0.42. The labels thus carry most of what separates the topics, in line with the scientometric studies of model-written labels (Kozlowski et al., 2026; Murray et al., 2026), but they still need people who know the program.

Fig. 5a shows where the lines lie with respect to each other. Each dot is a thesis or dissertation, placed so that similar abstracts lie close together, and the topics whose average abstracts are most alike were grouped into areas. Three areas appear. Formulations for health gather lines 1, 2, 6, 8 and 9, with 129 works on drug carriers, topical nanocapsules, essential oils, plant extracts against disease and liposomes. Nanomaterials and their uses gather numbers 3, 4, 5 and 7, with 102 studies on carbon nanotubes, water treatment, graphene and composites for medicine and radiation. Cancer bioinformatics, line 10 with 13 works, stands apart. These areas match how the program is organized in practice, a pharmaceutical side and a materials side, with a small group working on data.

**Fig. 5** Map of the 244 works by the meaning of their English abstracts. Each dot is a work and works with similar abstracts lie close together, the axes having no units. a) Colored by the three areas that group the ten research lines, with the number of each line from Table 4 at its center. b) The same map colored by the OpenAlex field of each work's main topic, with the areas outlined

![Document map](../images/fig08_document_map.png)

The expert reading also showed why some lines mix. They group works by a nanosystem such as liposomes, an application such as water treatment, or a method such as simulation or animal studies, and the facets keep these axes apart. Both models gave a valid answer for every work. They agreed on the nanosystem with a kappa of 0.85 and on the use with 0.73, out of a perfect 1, and less on whether a work involved data analysis. A check of 30 random works by title, by the same model reader, found the class of nanostructure plausible in all 30 and the application right in 25, wrong in 1 and not decidable in 4. The facets agreed more with the topics on the kind of nanostructure (AMI 0.44, higher meaning closer) than on the use (0.32), so the lines are closer to research groups working with one kind of nanostructure. Fig. 6 shows how the share of each period changed for the classes that moved most.

**Fig. 6** Share of the works of each period by main nanosystem (a) and main application (b), as read from each record by Qwen3-14B. Colored lines are the classes that changed most, labeled with their works in the three periods, and gray lines are the other classes

![Facets by period](../images/fig11_facet_slopes.png)

The program moved from carbon nanotubes, 19 works from 2008 to 2014 and then 3 and 1, toward nanoemulsions (0, 12 and 13 works), lipid carriers (5, 14 and 17) and composite biomaterials (2, 9 and 18), while polymeric nanocapsules fell in the last period (22, 24 and 13). It also moved from studying materials for their own properties (18, 4 and 0 works) toward uses such as water treatment (4, 6 and 12). With 76 to 84 works per period, a shift of a few works is within chance, so the reading rests on the large moves. This second view describes the history of the program in terms its members use, and it leads to the question of where those subjects stand in the world.

### 4.5 The program in OpenAlex

The classifier answered the first part of RQ4. Run locally, it needed 8.3 GB of the graphics card, classified the whole corpus in 81 seconds and gave the same main topic as the online route for 235 of the 244 works (96%), with a median probability of 0.91, out of 1, for the chosen topic. The local model read exactly the text sent online, and cutting the abstracts to the length accepted there changed none of the 244 main topics, so the 9 differences come from the 8-bit weights or from how the service is set up. The agreement shows that the free route reproduces the paid one, not that the answer is correct. A program absent from the database can thus be placed in the global taxonomy at no cost. Its theses fell into 92 OpenAlex topics, 45 subfields and 17 fields. OpenAlex has no field of nanoscience, so the program appears spread over Materials Science (52 works), Pharmacology, Toxicology and Pharmaceutics (45), Medicine (33) and Engineering (31), among others.

Fig. 5b colors the same map by these categories. The two large areas lean to different disciplines, but neither belongs to one. The health area has 42 of its 129 works in Pharmacology, Toxicology and Pharmaceutics, 24 in Medicine, 20 in Agricultural and Biological Sciences and 18 in Materials Science, over 11 fields in all. The other large area has 33 of its 102 theses in Materials Science, 26 in Engineering and 14 in Environmental Science, spread over 13. Within the lines, some sit in one place, such as the topical nanocapsules, 22 of 33 works in Pharmacology, Toxicology and Pharmaceutics, of which 58% share one OpenAlex topic, and the water treatment line, 13 of 25 in Environmental Science and 7 in Energy. Others spread widely, such as the animal studies, over Medicine (12), Pharmacology (11), Biochemistry (8) and Materials Science (7). Even the line with the clearest match shares its works among 10 OpenAlex topics. The agreement between the two classifications was low to moderate, with an AMI of 0.32, where 1 would mean the same grouping, between NMF and the OpenAlex topics, and from 0.22 to 0.37 for the other models, so no local map reproduces the global one. Part of this agreement may come from the coherence reference, sampled from the same global topics. The local lines are not a coarser copy of the global categories. They cut across them, as Suominen and Toivanen (2016) found for topic models and human classifications and Xie and Waltman (2025) for text and citation clusters, which is expected in an interdisciplinary field. The footprint of each line in the database then allowed its change over time to be compared with the world.

### 4.6 Does the program follow the world

Fig. 7 compares, for each line, the change of its share among the program's works from the first to the last period with the change of its footprint in OpenAlex, in the world and in Brazil.

**Fig. 7** Change of the share of each research line from the first period, 2008 to 2014, to the last, 2021 to 2026, in the program, in the world and in Brazil, as the base 2 logarithm of the ratio of shares, where 1 means the share doubled, 0 no change and -1 halved. Half a work is added to each local count, so the top line, from 0 to 14 works, gets a finite but large value of 4.8

![Trends against the world and Brazil](../images/fig04_trends.png)

Across the ten lines, the Spearman correlation between the local and the global changes was 0.49 (p = 0.15), where 1 would mean the same order, with 7 of 10 lines moving in the same direction, so there is no evidence that the program followed the world, and none against it with ten points. Brazil followed the world closely, with a correlation of 0.83 (p = 0.003), which is expected in part since Brazilian articles belong to the global counts. The program made its own moves. The line of nanostructured formulations for disease treatment, mostly plant extracts against inflammation, grew from 0 to 14 works while its footprint grew modestly (0.68 on the log scale, where 1 means the share doubled), and the topical nanocapsules fell from 16 to 6 works while their footprint grew (0.82). Carbon nanotubes, 20 of the 76 works of the first period and 5 in the last, were the only line where the program and the world both fell strongly.

The supervisors matched these moves better. If every main supervisor had kept the topic mix of all their works, their arrival and departure alone would have produced changes that agree closely with the observed ones (Spearman 0.94, close to the maximum of 1, p < 0.001). This needs a careful reading. Of the 22 supervisors active in the first period and 15 in the last, only 7 were active in both, and for someone present in one period only the expected change equals the observed one by construction. The test is a decomposition, not an independent prediction. It shows that the change came mostly from turnover and much less from those who stayed changing their subjects, and it says nothing about why people arrived or left. The supervisor agreement was also one of the ranking criteria, so the chosen map was partly selected to follow supervisors. The counts per line and period are small, often under ten works, so Fig. 7 shows directions and not exact rates. The last step put every view on one scale.

### 4.7 All groupings on one scale

Fig. 8 gives the AMI of every other grouping with the final map of ten lines, over the works both cover. An AMI of 0 means the two groupings share no more than chance, and 1 that they are identical. The full matrix of 17 groupings, with every pair, is available as supplementary material with the data.

**Fig. 8** Agreement of every other grouping of the works with the final map of ten research lines, measured by adjusted mutual information. The shaded bands mark the range of the other topic models and of OpenAlex and the main supervisor

![All groupings on one scale](../images/fig09_agreement_bars.png)

Four readings stand out. First, the other topic models match the final map at 0.52 to 0.69 whatever the model, language or text, and 0.47 to 0.71 with each other in the full matrix, so the program's structure is found by all of them with different borders, and the reassignment by labels comes as close to NMF as another such model. K-means on the abstract vectors alone reaches 0.46. Second, the OpenAlex topic stands at the level of the main supervisor, about a third, below the topic models, and its coarser levels agree even less, 0.29 for the subfield and 0.27 for the field. The facets agree with OpenAlex no more (0.29 to 0.31), since OpenAlex sorts by discipline and not by nanosystem. Third, the people network and the research line recorded in the repository agree with almost nothing but the main supervisor, since committee members sit on the committees of many groups and the recorded line carries almost no information about the subject. Fourth, the combined vectors of abstract and full text stand closest to BERTopic with outliers reassigned. The disagreement between views is itself a finding. The program's lines combine a kind of nanostructure, a use and a method, the global taxonomy sorts the same works by discipline, and a useful description needs both.

### 4.8 Limitations

The study covers a single program, so its conclusions on models apply to corpora of a few hundred works. The quality of the topics was judged by automatic measures and by language models, and the expert reader was a model too, so no judgment by people entered the study. Qwen3-14B wrote the TopicGPT topics, rated every model, wrote the labels and extracted the facets, so these signals are not independent, and the facet lists were defined by this study. The number of groups was chosen inside the noise of coherence, the rules were revised once after a first round, the coherence that favored NMF was its internal one, and the full-text check and the combined vectors use the same encoder as the embedding models. The supervisor agreement served both as a ranking criterion and as an explanation of change, and the OpenAlex topics shaped the coherence reference. OpenAlex categories are themselves the output of a classifier trained on answers written by a language model, so they serve as a reference and not as ground truth. The trends rest on small counts and compare periods of defenses with publication years of articles. Finally, the OpenAlex service is paid beyond a small daily allowance. This work used a single key and waited for the daily reset when needed, and every step can be repeated for free with the local classifier, which matched the service for 96% of the works.

## 5 Conclusions

This paper presented a study of the 244 dissertations and theses of the Nanosciences program of Universidade Franciscana, defended from 2008 to 2026, with topic models, language models and the OpenAlex classification of science. Across 753 runs on three kinds of text, a ranking rule revised once after a first round chose a classic word-count method with ten topics on the English abstracts, first in all 15 variants of the ranking, stable and covering every work, with the meaning-based BERTopic close behind and ahead on two independent checks. The Portuguese abstracts and the full-text sections moved some works between topics but kept the same subjects, and joining abstract and full text in one vector space raised the separation, stability and agreement with supervisors and OpenAlex of a single clustering, in one run per setting and without intervals. Labels written by local language models put 68% to 70% of the works back in their line, and the facets reached a kappa of 0.85 for the nanosystem and 0.73 for the application between two of them, where 1 is perfect agreement. The OpenAlex classifier, run locally, gave the same main topic as its online service for 235 of the 244 works and spread the program over 92 topics in 17 fields. Over time, there was no evidence that the program followed the world, and its changes matched the arrival and departure of supervisors, a decomposition in which only 7 supervisors were active in both the first and the last period.

The general objective was achieved. The literature placed the study among classic, embedding and language model approaches, three inputs came from the abstracts and the full texts, one model was chosen from 753 runs scored by the same code, the effect of the text was measured, the topics were labeled, checked and complemented by facets, the works were placed in OpenAlex at no cost, and their changes were compared with the world, Brazil and the supervisors.

Every model received the same texts and vocabulary and was scored by the same code, the independent checks qualified the choice without changing it, the errors found by a review were corrected and everything was run again, and every number can be traced in the public repository. The study also showed that automatic measures can prefer coarse maps and that labels written by models can be wrong, so the final word still belongs to people.

Future work will improve on the validation and apply the pipeline to other programs. First, the professors and students of the program will repeat the two validation steps on the lines, labels and facets, so that people and models can be compared, and will choose between the maps of ten and 15 topics. Second, the same pipeline will run on the other programs of the university and on other libraries of the national catalog, combining the data gathering process of the companion study, NMF on the English abstracts with BERTopic as a check, labels and facets by local language models, and the OpenAlex classifier run locally or with a single key to its service. Third, the map will be built on the combined vectors of abstract and full text and offered to each program in a modern interactive interface, where its members can explore the lines, facets and trends and correct the names.

## Statements and Declarations

**Funding.** This study was financed in part by the Coordenação de Aperfeiçoamento de Pessoal de Nível Superior, Brasil (CAPES), Finance Code 001.

**Competing interests.** The authors have no competing interests to declare.

**Data availability.** The code, the derived data, the notebooks, the methodology documents and the full matrix of agreement between groupings (data/synthesis_ami.csv) are available at https://github.com/luizbcardoso/astas-topicmodel. The records of the works are public in the digital library of Universidade Franciscana.

**Use of generative AI.** Generative AI tools were used to translate and revise the text and to improve the performance of the code utilizing the Claude Code tool.

## References

Abdelrazek, A., Eid, Y., Gawish, E., Medhat, W., & Hassan, A. (2023). Topic modeling algorithms and applications: A survey. *Information Systems, 112*, Article 102131. https://doi.org/10.1016/j.is.2022.102131

Angelov, D. (2020). *Top2Vec: Distributed representations of topics* (arXiv:2008.09470). arXiv. https://doi.org/10.48550/arXiv.2008.09470

Artifex Software. (2026). *pymupdf4llm* (Version 2.1) [Computer software]. https://github.com/pymupdf/pymupdf4llm

Bascur, J. P., Verberne, S., van Eck, N. J., & Waltman, L. (2025). Which topics are best represented by science maps? An analysis of clustering effectiveness for citation and text similarity networks. *Scientometrics, 130*(2), 1181–1199. https://doi.org/10.1007/s11192-024-05218-6

Baumann, J., Röttger, P., Urman, A., Wendsjö, A., Plaza-del-Arco, F. M., Gruber, J. B., & Hovy, D. (2025). *Large language model hacking: Quantifying the hidden risks of using LLMs for text annotation* (arXiv:2509.08825). arXiv. https://doi.org/10.48550/arXiv.2509.08825

Bavaresco, A., Bernardi, R., Bertolazzi, L., Elliott, D., Fernández, R., Gatt, A., Ghaleb, E., Giulianelli, M., Hanna, M., Koller, A., Martins, A., Mondorf, P., Neplenbroek, V., Pezzelle, S., Plank, B., Schlangen, D., Suglia, A., Surikuchi, A. K., Takmaz, E., & Testoni, A. (2025). LLMs instead of human judges? A large scale empirical study across 20 NLP evaluation tasks. In *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers)* (pp. 238–255). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.acl-short.20

Blei, D. M. (2012). Probabilistic topic models. *Communications of the ACM, 55*(4), 77–84. https://doi.org/10.1145/2133806.2133826

Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet allocation. *Journal of Machine Learning Research, 3*, 993–1022. https://www.jmlr.org/papers/v3/blei03a.html

Blondel, V. D., Guillaume, J.-L., Lambiotte, R., & Lefebvre, E. (2008). Fast unfolding of communities in large networks. *Journal of Statistical Mechanics: Theory and Experiment, 2008*(10), Article P10008. https://doi.org/10.1088/1742-5468/2008/10/P10008

Cao, Q., Cheng, X., & Liao, S. (2023). A comparison study of topic modeling based literature analysis by using full texts and abstracts of scientific articles: A case of COVID-19 research. *Library Hi Tech, 41*(2), 543–569. https://doi.org/10.1108/LHT-03-2022-0144

Cardoso, L. B., Braga, M. P., Fachim, G. A., da Silva, W. L., & Martins, M. O. (2026). *An automated pipeline from a digital library to a structured database: Exploring a nanosciences graduate program* [Preprint, submitted to Disciplinarum Scientia, Série Naturais e Tecnológicas]. ResearchGate. https://doi.org/10.13140/RG.2.2.15334.59204

Chen, J., Xiao, S., Zhang, P., Luo, K., Lian, D., & Liu, Z. (2024). M3-Embedding: Multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation. In *Findings of the Association for Computational Linguistics: ACL 2024* (pp. 2318–2335). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.findings-acl.137

Churchill, R., & Singh, L. (2022). The evolution of topic modeling. *ACM Computing Surveys, 54*(10s), 1–35. https://doi.org/10.1145/3507900

Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46. https://doi.org/10.1177/001316446002000104

Constantino, I., Kojaku, S., Fortunato, S., & Ahn, Y.-Y. (2025). Representing the disciplinary structure of physics: A comparative evaluation of graph and text embedding methods. *Quantitative Science Studies, 6*, 263–280. https://doi.org/10.1162/qss_a_00349

de Souza, M., & Souza, R. R. (2021). Mapeamento de conhecimento científico: Modelagem de tópicos das teses e dissertações do Programa de Pós-Graduação em Ciência da Informação da UFMG. *Em Questão, 27*(3), 228–250. https://doi.org/10.19132/1808-5245273.228-250

Dieng, A. B., Ruiz, F. J. R., & Blei, D. M. (2020). Topic modeling in embedding spaces. *Transactions of the Association for Computational Linguistics, 8*, 439–453. https://doi.org/10.1162/tacl_a_00325

Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A., Mody, A., Truitt, S., Metropolitansky, D., Ness, R. O., & Larson, J. (2024). *From local to global: A graph RAG approach to query-focused summarization* (arXiv:2404.16130). arXiv. https://doi.org/10.48550/arXiv.2404.16130

Egger, R., & Yu, J. (2022). A topic modeling comparison between LDA, NMF, Top2Vec, and BERTopic to demystify Twitter posts. *Frontiers in Sociology, 7*, Article 886498. https://doi.org/10.3389/fsoc.2022.886498

Gemma Team. (2026). *Gemma 4 technical report* (arXiv:2607.02770). arXiv. https://doi.org/10.48550/arXiv.2607.02770

Grootendorst, M. (2022). *BERTopic: Neural topic modeling with a class-based TF-IDF procedure* (arXiv:2203.05794). arXiv. https://doi.org/10.48550/arXiv.2203.05794

Hayes, A. F., & Krippendorff, K. (2007). Answering the call for a standard reliability measure for coding data. *Communication Methods and Measures, 1*(1), 77–89. https://doi.org/10.1080/19312450709336664

Honnibal, M., Montani, I., Van Landeghem, S., & Boyd, A. (2020). *spaCy: Industrial-strength natural language processing in Python* [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.1212303

Hosseiny Marani, A., & Baumer, E. P. S. (2023). A review of stability in topic modeling: Metrics for assessing and techniques for improving stability. *ACM Computing Surveys, 56*(5), 1–32. https://doi.org/10.1145/3623269

Hoyle, A., Goel, P., Peskov, D., Hian-Cheong, A., Boyd-Graber, J., & Resnik, P. (2021). Is automated topic model evaluation broken? The incoherence of coherence. In *Advances in Neural Information Processing Systems 34* (pp. 2018–2033). Curran Associates. https://doi.org/10.48550/arXiv.2107.02173

Hoyle, A. M., Calvo-Bartolomé, L., Boyd-Graber, J. L., & Resnik, P. (2025). ProxAnn: Use-oriented evaluations of topic models and document clustering. In *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 15872–15897). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.acl-long.772

Hubert, L., & Arabie, P. (1985). Comparing partitions. *Journal of Classification, 2*(1), 193–218. https://doi.org/10.1007/BF01908075

Kozlowski, D., Pradier, C., & Benz, P. (2026). Generative AI for automatic topic labelling. *The Canadian Journal of Information and Library Science, 49*(2), 26–34. https://doi.org/10.5206/cjils-rcsib.v49i2.24099

Lam, M. S., Teoh, J., Landay, J. A., Heer, J., & Bernstein, M. S. (2024). Concept induction: Analyzing unstructured text with high-level concepts using LLooM. In *Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems* (Article 766, pp. 1–28). ACM. https://doi.org/10.1145/3613904.3642830

Lamirel, J.-C., Lareau, F., Prouteau, T., & Malaterre, C. (2026). Bag-of-words or embedding-based topic models? Comparing LDA, BERTopic, and six other methods. *Scientometrics, 131*(9), 6213–6237. https://doi.org/10.1007/s11192-026-05745-4

Lau, J. H., Newman, D., & Baldwin, T. (2014). Machine reading tea leaves: Automatically evaluating topic coherence and topic model quality. In *Proceedings of the 14th Conference of the European Chapter of the Association for Computational Linguistics* (pp. 530–539). Association for Computational Linguistics. https://doi.org/10.3115/v1/E14-1056

Lee, D. D., & Seung, H. S. (1999). Learning the parts of objects by non-negative matrix factorization. *Nature, 401*(6755), 788–791. https://doi.org/10.1038/44565

Lepori, B., Andersen, J. P., & Donnay, K. (2026). Opinion paper: Generative AI and the future of scientometrics. *Scientometrics, 131*(7), 4307–4325. https://doi.org/10.1007/s11192-026-05667-1

Leydesdorff, L., & Nerghes, A. (2017). Co-word maps and topic modeling: A comparison using small and medium-sized corpora (*N* < 1,000). *Journal of the Association for Information Science and Technology, 68*(4), 1024–1035. https://doi.org/10.1002/asi.23740

Li, Z., Calvo-Bartolomé, L., Hoyle, A. M., Xu, P., Stephens, D. K., Fung, J. F., Dima, A., & Boyd-Graber, J. L. (2025). Large language models struggle to describe the haystack without human help: A social science-inspired evaluation of topic models. In *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 7583–7604). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.acl-long.375

McInnes, L., Healy, J., & Astels, S. (2017). hdbscan: Hierarchical density based clustering. *Journal of Open Source Software, 2*(11), Article 205. https://doi.org/10.21105/joss.00205

McInnes, L., Healy, J., & Melville, J. (2018). *UMAP: Uniform manifold approximation and projection for dimension reduction* (arXiv:1802.03426). arXiv. https://doi.org/10.48550/arXiv.1802.03426

Mu, Y., Bai, P., Bontcheva, K., & Song, X. (2024). *Addressing topic granularity and hallucination in large language models for topic modelling* (arXiv:2405.00611). arXiv. https://doi.org/10.48550/arXiv.2405.00611

Mu, Y., Dong, C., Bontcheva, K., & Song, X. (2024). Large language models offer an alternative to the traditional approach of topic modelling. In *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)* (pp. 10160–10171). ELRA and ICCL. https://aclanthology.org/2024.lrec-main.887/

Murray, D., Ni, C., Gu, W., & Hubbard, T. (2026). Using language models to label clusters of scientific documents. *Scientometrics, 131*(4), 2303–2332. https://doi.org/10.1007/s11192-025-05445-5

Murugaraj, K., Lamsiyah, S., During, M., & Theobald, M. (2025). Topic-RAG for historical newspapers: Enhancing information retrieval in humanities research through topic-based retrieval-augmented generation. *Computational Humanities Research, 1*, Article e15. https://doi.org/10.1017/chr.2025.10018

OurResearch. (2026). *OpenAlex topic classification* (Version 2.0.0) [Computer software and model]. GitHub. https://github.com/ourresearch/openalex-topic-classification

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://www.jmlr.org/papers/v12/pedregosa11a.html

Pham, C. M., Hoyle, A., Sun, S., Resnik, P., & Iyyer, M. (2024). TopicGPT: A prompt-based topic modeling framework. In *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)* (pp. 2956–2984). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.naacl-long.164

Priem, J., Piwowar, H., & Orr, R. (2022). *OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts* (arXiv:2205.01833). arXiv. https://doi.org/10.48550/arXiv.2205.01833

Prouteau, T., Lareau, F., Dugué, N., Lamirel, J.-C., & Malaterre, C. (2026). When numbers tell half the story: Human-metric alignment in topic model evaluation. In *Proceedings of the Fifteenth Language Resources and Evaluation Conference (LREC 2026)* (pp. 5970–5980). European Language Resources Association. https://doi.org/10.63317/387fiwstpipw

Řehůřek, R., & Sojka, P. (2010). Software framework for topic modelling with large corpora. In *Proceedings of the LREC 2010 Workshop on New Challenges for NLP Frameworks* (pp. 45–50). ELRA. https://is.muni.cz/publication/884893/en

Röder, M., Both, A., & Hinneburg, A. (2015). Exploring the space of topic coherence measures. In *Proceedings of the Eighth ACM International Conference on Web Search and Data Mining* (pp. 399–408). ACM. https://doi.org/10.1145/2684822.2685324

Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics, 20*, 53–65. https://doi.org/10.1016/0377-0427(87)90125-7

Rüdiger, M., Antons, D., Joshi, A. M., & Salge, T.-O. (2022). Topic modeling revisited: New evidence on algorithm performance and quality metrics. *PLOS ONE, 17*(4), Article e0266325. https://doi.org/10.1371/journal.pone.0266325

Shahi, G. K., & Hummel, O. (2025). On the effectiveness of large language models in automating categorization of scientific texts. In *Proceedings of the 27th International Conference on Enterprise Information Systems (ICEIS 2025)* (pp. 544–554). SCITEPRESS. https://doi.org/10.5220/0013299100003929

Singh, A., D'Arcy, M., Cohan, A., Downey, D., & Feldman, S. (2023). SciRepEval: A multi-format benchmark for scientific document representations. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 5548–5566). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.emnlp-main.338

Smetana, M., & Khazanovich, L. (2026). Mapping scientific literature with large language models and topic modeling. *Scientometrics, 131*(6), 3853–3895. https://doi.org/10.1007/s11192-026-05643-9

Spielberger, G., Artinger, F. M., Reb, J., & Kerschreiter, R. (2025). *Retrieval augmented generation for topic modeling in organizational research: An introduction with empirical demonstration* (arXiv:2502.20963). arXiv. https://doi.org/10.48550/arXiv.2502.20963

Stammbach, D., Zouhar, V., Hoyle, A., Sachan, M., & Ash, E. (2023). Revisiting automated topic model evaluation with large language models. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 9348–9357). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.emnlp-main.581

Sugimoto, C. R., Li, D., Russell, T. G., Finlay, S. C., & Ding, Y. (2011). The shifting sands of disciplinary development: Analyzing North American library and information science dissertations using latent Dirichlet allocation. *Journal of the American Society for Information Science and Technology, 62*(1), 185–204. https://doi.org/10.1002/asi.21435

Suominen, A., & Toivanen, H. (2016). Map of science with topic modeling: Comparison of unsupervised learning and human-assigned subject classification. *Journal of the Association for Information Science and Technology, 67*(10), 2464–2476. https://doi.org/10.1002/asi.23596

Syed, S., & Spruit, M. (2017). Full-text or abstract? Examining topic coherence scores using latent Dirichlet allocation. In *2017 IEEE International Conference on Data Science and Advanced Analytics (DSAA)* (pp. 165–174). IEEE. https://doi.org/10.1109/DSAA.2017.61

Tan, T., Clark, O. J., Derry, M. J., Millar, P., Nentwich, M., Pickston, J., Terrill, N., Wagner, A., Walters, A. C., Watson, M., Rocca-Serra, P., Sansone, S.-A., & Collins, S. P. (2026). Topic classification of synchrotron experiment proposals using the OpenAlex model: Enhancing metadata granularity and assessing live service feasibility. *Journal of Synchrotron Radiation, 33*(5), 1589–1604. https://doi.org/10.1107/S1600577526006685

Thelwall, M., & Pinfield, S. (2024). The accuracy of field classifications for journals in Scopus. *Scientometrics, 129*(2), 1097–1117. https://doi.org/10.1007/s11192-023-04901-4

van Eck, N. J., & Waltman, L. (2024, January 24). *An open approach for classifying research publications*. Leiden Madtrics, CWTS. https://www.leidenmadtrics.nl/articles/an-open-approach-for-classifying-research-publications

Vasilas, K., Frost, M., Spalevic, M., Haustein, S., Wang, L., & Kozlowski, D. (2026). *Assessing the quality of OpenAlex Topics as a classification system* [Conference paper]. 30th International Conference on Science and Technology Indicators, Antwerp. Zenodo. https://doi.org/10.5281/zenodo.22656226

Vinh, N. X., Epps, J., & Bailey, J. (2010). Information theoretic measures for clusterings comparison: Variants, properties, normalization and correction for chance. *Journal of Machine Learning Research, 11*, 2837–2854. https://www.jmlr.org/papers/v11/vinh10a.html

Wang, H., Prakash, N., Hoang, N. K., Hee, M. S., Naseem, U., & Lee, R. K.-W. (2023). Prompting large language models for topic modeling. In *2023 IEEE International Conference on Big Data (BigData)* (pp. 1236–1241). IEEE. https://doi.org/10.1109/BigData59044.2023.10386113

Wu, X., Nguyen, T., Zhang, D. C., Wang, W. Y., & Luu, A. T. (2024). FASTopic: Pretrained Transformer is a fast, adaptive, stable, and transferable topic model. In *Advances in Neural Information Processing Systems 37* (pp. 84447–84481). Curran Associates. https://doi.org/10.52202/079017-2683

Xie, Q., & Waltman, L. (2025). A comparison of citation-based clustering and topic modeling for science mapping. *Scientometrics, 130*(5), 2497–2522. https://doi.org/10.1007/s11192-025-05324-z

Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng, B., Yu, B., Gao, C., Huang, C., Lv, C., Zheng, C., Liu, D., Zhou, F., Huang, F., Hu, F., Ge, H., Wei, H., Lin, H., Tang, J., . . . Qiu, Z. (2025). *Qwen3 technical report* (arXiv:2505.09388). arXiv. https://doi.org/10.48550/arXiv.2505.09388

Yang, X., Zhao, H., Phung, D., Buntine, W., & Du, L. (2025). LLM reading tea leaves: Automatically evaluating topic models with large language models. *Transactions of the Association for Computational Linguistics, 13*, 357–375. https://doi.org/10.1162/tacl_a_00744

Yang, X., Zhao, H., Xu, W., Qi, Y., Lu, J., Phung, D., & Du, L. (2024). *Neural topic modeling with large language models in the loop* (arXiv:2411.08534). arXiv. https://doi.org/10.48550/arXiv.2411.08534
