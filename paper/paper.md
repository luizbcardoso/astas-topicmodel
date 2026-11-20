# Mapping the research subjects of a graduate program with topic models and the OpenAlex taxonomy: a comparison on 244 nanoscience theses and dissertations

## Abstract

Graduate programs keep their dissertations and theses in digital libraries, but the subjects they study are rarely summarized, and such documents are seldom indexed by the databases that classify research worldwide. This study asked which kind of topic model gives a useful map of a small program, whether the text chosen changes that map, and how the result relates to a global classification of science. The case was a Brazilian nanoscience program with 244 works defended from 2008 to 2026. Six families of topic models were fitted on the English abstracts over a grid of settings, each repeated five times, and scored with the same measures. A classic word-count model, non-negative matrix factorization with 15 topics, gave the most balanced map. It covered every work and repeated its topics across runs, while the newer models were unstable, too coarse or slow. Portuguese abstracts gave a similar map, and the introduction and conclusion of the full texts did not improve it. The classifier of the open database OpenAlex, run on an ordinary desktop computer, matched its online service for 96% of the works and spread the program over 92 topics in 17 fields. Over time, the program's subjects did not change in step with the world, while Brazilian research did. Automatic measures also preferred a coarse map, and a language model wrote a misleading label, so people must still check the result. The approach is free and can be repeated for other programs absent from global databases.

**Keywords:** Science mapping, Research classification, Text mining, Model stability, Large language models

## 1 Introduction

In the context of academic research, graduate programs record their dissertations and theses in digital libraries. In Brazil, these libraries feed a national catalog, and each record carries the title, the abstracts, the supervisors and the full text of the work. Read one at a time, the records serve whoever looks for a specific study. Taken together, they could also show what a program studies, how its subjects change and where they stand in the research of the world, questions that matter to the program, to its evaluators and to students choosing where to apply.

The case of this study is the graduate program in Nanosciences of Universidade Franciscana, in southern Brazil, whose first master's dissertation was defended in 2008 and first doctoral thesis in 2015. A previous study gathered and cleaned its records into 244 distinct works (Cardoso et al., manuscript submitted) and found that their keywords cannot describe its subjects, since about 80% of them appear in a single work. The records also carry a research line, but it holds a few broad areas filled in inconsistently, such as 'Interdisciplinar' or an engineering code of the national funding agency. A summary must therefore come from the texts themselves.

Topic modeling is the usual way to find subjects in a collection of texts without reading every one. A model groups documents that use similar words and describes each group by its most typical words (Blei, 2012). Some models count which words appear together, some group texts by their meaning, and the newest ask a large language model, the kind of system behind conversational assistants, to write the topics. Comparisons disagree on which works best, and most of them use thousands of documents (Egger & Yu, 2022; Rüdiger et al., 2022; Lamirel et al., 2026). A single program has a few hundred works, so few that some models give different topics each time they run.

A local map also raises a second question, how the program's subjects relate to the research of the world. The open database OpenAlex (Priem et al., 2022) classifies every indexed work into one of about 4,500 topics, grouped in subfields, fields and domains (van Eck & Waltman, 2024). Dissertations and theses of small institutions are seldom indexed, however, and in November 2026 only 20 dissertations of the whole university were found there. OpenAlex released the model it uses to classify new works (OurResearch, 2026), so the program's works can be classified the same way, compared with the local subjects and followed over time against the world and Brazil.

This study was guided by four research questions (RQ). RQ1 asked which kind of topic model gives the same readable map each time it runs on 244 works, RQ2 whether the text used changes it, comparing the English abstract, the Portuguese abstract and the introduction and conclusion of the full text, RQ3 whether the OpenAlex classifier can be run locally in place of its paid service and how the local subjects relate to the OpenAlex topics, and RQ4 whether the program's subjects changed in step with the same topics in the world and in Brazil. The working hypotheses (H) were that the newer models would outperform the classic ones (H1), that the longer texts would serve better than the abstracts (H2), that the local classifier would reproduce the service (H3), and that the program would follow the world's trends (H4).

The general objective of this work was to find the research subjects of a graduate program from the texts of its works and to place them in the global landscape of OpenAlex. The specific objectives were i) to review the families of topic models and how they are evaluated, ii) to prepare three inputs from the same works, iii) to run one model of each family with many settings and score all of them with the same measures, iv) to choose one model with rules set before the final runs and check the choice by reading its topics, v) to classify the works with the OpenAlex model and compare both classifications, and vi) to compare the change of each subject over time with the world and Brazil. In short, the classic word-count model gave the clearest map, the language and length of the text mattered little, the global classifier could be run at no cost, and the program's subjects followed a course of their own. Figure 1 summarizes the process and these results.

**Fig. 1** The process and the main results of the study

![Graphical abstract](../images/diagram1_graphical_abstract.png)

The text has four more sections. The next one presents the families of models, their evaluation and the related work, the third the data and methods, the fourth the results, discussed against earlier studies, and the last one the conclusions.

## 2 Background and related work

This section presents the models compared, then how their quality is measured, and closes with the studies that applied topic models to theses or related them to global classifications.

### 2.1 Families of topic models

Surveys group topic models into families by the way they represent a text (Churchill & Singh, 2022; Abdelrazek et al., 2023). The oldest family counts words. Latent Dirichlet Allocation (LDA) assumes that each document mixes a few topics and each topic is a distribution over words, and it estimates both from the counts (Blei et al., 2003). Non-negative matrix factorization (NMF) reaches a similar result by algebra, splitting the table of word weights per document into two smaller tables with no negative entries, one of documents by topics and one of topics by words (Lee & Seung, 1999).

A second family starts from embeddings, lists of numbers produced by a language model so that texts with similar meaning lie close to each other. BERTopic compresses these vectors with Uniform Manifold Approximation and Projection (UMAP) (McInnes et al., 2018), groups them with a clustering algorithm, either k-means, which needs the number of groups, or HDBSCAN, which finds it from the density of the points (McInnes et al., 2017), and describes each group by the words that set it apart (Grootendorst, 2022). Top2Vec places documents and words in the same space and names each group by the words nearest to its center (Angelov, 2020). Neural topic models train a network to produce topics, and FASTopic, a recent one, learns them from given embeddings and is reported to be fast and stable (Wu et al., 2024). Finally, large language models can write the topics themselves. TopicGPT asks such a model to propose labels while reading the documents, merges them and then assigns each document to one label (Pham et al., 2024). These differences in how a model reads a text call for measures that judge all of them on equal terms.

### 2.2 Evaluating topic models

No single measure decides which model is better. Coherence asks whether the top words of a topic tend to occur together, usually through the normalized pointwise mutual information (NPMI) of word pairs (Röder et al., 2015). It is usually counted on a large reference corpus of the same domain, where it tracks human judgments closely (Lau et al., 2014). Diversity is the share of distinct words among the top words of all topics (Dieng et al., 2020). Stability asks whether repeated runs give the same grouping (Hosseiny Marani & Baumer, 2023), commonly measured by the adjusted Rand index (ARI), which is 1 for identical partitions and close to 0 for random ones (Hubert & Arabie, 1985).

These measures have known limits. Hoyle et al. (2021) showed that automatic coherence can disagree with human judgment, mostly when comparing neural models, and Rüdiger et al. (2022) found that coherence did not track accuracy against a known classification. Stammbach et al. (2023) proposed asking large language models to rate topics and found these ratings close to human ones, while Prouteau et al. (2026) found that automatic measures and human judgments diverge most in specialized domains. For this reason, the present study combined coherence with measures of grouping, coverage and stability and with ratings from two language models.

### 2.3 Related work

Comparisons on tweets and on scientific articles show that the classic models remain competitive. Egger and Yu (2022), judging mostly by reading the topics of 31,800 tweets, found BERTopic and NMF the most useful and LDA the weakest. Rüdiger et al. (2022) found NMF the most accurate below about 20 topics, and Lamirel et al. (2026), on 16,917 philosophy of science articles, found that Top2Vec had high coherence but low recall and that the word-count models stayed close to the newer ones. Leydesdorff and Nerghes (2017) warned that in corpora of fewer than a thousand documents topic models may group words by shared wording rather than meaning, which makes small collections a hard case.

Topic models have also been applied to dissertations and theses. Sugimoto et al. (2011) used LDA on 3,121 dissertations in library and information science to trace how the field changed over eight decades, and de Souza and Souza (2021) fitted LDA to the works of a single Brazilian graduate program, finding 14 topics related to its research lines. Both used a single model, so they could not say whether another would describe the program differently.

Relating such topics to an established classification has been treated as a dialogue rather than a test. Suominen and Toivanen (2016) compared a topic model of Finnish science with the classification assigned by people and found that neither was superior, since the model revealed bodies of knowledge that the fixed categories missed. Xie and Waltman (2025) found that topics and citation clusters of the same documents overlap only partly, and Thelwall and Pinfield (2024) showed that the field labels of a major database often disagree with the titles and abstracts of the articles. OpenAlex topics come from citation clusters (van Eck & Waltman, 2024) and are assigned to new works by a classifier, whose earlier version reached a precision from 54% to 83% depending on the field in an independent check (Vasilas et al., 2026). Tan et al. (2026) applied it to texts outside OpenAlex, experiment proposals at a synchrotron, and experts judged at least one of its topics relevant for most of them. No study was found that classified the works of a graduate program with it, the gap this study addresses, using OpenAlex as a reference to locate the program and not as a ground truth.

## 3 Data and methods

The study was organized as a pipeline of Jupyter notebooks, one per stage, each reading the files written by the previous one, so that any stage can be repeated alone. Figure 2 shows the stages as a diagram of the Unified Modeling Language (UML), where the black dot is the start, rounded boxes are actions, the diamond is a decision with its conditions in brackets and the circled dot is the end. Every stage has a document describing its methods and results, and every number in this text can be traced to a log line or a file of results. The code, the documents and the derived data are available at https://github.com/luizbcardoso/astas-topicmodel.

**Fig. 2** Activity diagram of the pipeline, with the notebook that runs each step

![Activity diagram](../images/diagram2_activity.png)

### 3.1 Corpus

The corpus is the 244 dissertations and theses of the Nanosciences program, 180 master's dissertations and 64 doctoral theses, defended from 2008 to 2026. For the time analysis they were split into three periods, from 2008 to 2014 (76 works, master's only), from 2015 to 2020 (84) and from 2021 to 2026 (82), and the two works without a defense date were left out of this analysis only.

The main input is the English abstract, the only text available for all 244 works in one language and the language in which the OpenAlex classifier and the embedding models were mostly trained. Two other inputs answered RQ2. The Portuguese abstract exists for 243 works. The introduction and the conclusion were taken from the full texts, on the premise that they state the problem and the findings in the authors' words, while the chapters of methods and results are dominated by technical detail. Of the 291 files listed for the works, 281 were downloaded in Portable Document Format (PDF), one per work was converted to plain text with headings by pymupdf4llm (Artifex Software, 2026), and the two sections were located by their headings. Both were found and written in Portuguese in 196 works, which formed this input.

The texts were reduced to lists of words with spaCy (Honnibal et al., 2020), keeping the base form of nouns, proper nouns and adjectives. Words about writing a thesis rather than its subject ('study', 'result', 'objective') and generic adjectives ('high', 'new') were removed, singular and plural forms were unified, and frequent pairs such as 'zeta_potential' were joined with gensim (Řehůřek & Sojka, 2010). Words found in fewer than two works or in more than half of them were dropped, which left 2,448 distinct words in the vocabulary of the English abstracts, shared by every model on that input. Table 1 describes the three inputs.

**Table 1** The three inputs prepared from the same works

| Measure | English abstracts | Portuguese abstracts | Introduction and conclusion |
|---|---|---|---|
| Works | 244 | 243 | 196 |
| Words in the texts | 86,831 | 91,591 | 319,325 |
| Median words per work | 342 | 366 | 1,480 |
| Distinct words | 6,997 | 8,591 | 20,309 |
| Words kept after cleaning | 31,381 | 29,997 | 105,193 |

### 3.2 Models and settings

One model of each family was compared, so that the answer to RQ1 speaks of kinds of model and not only of libraries. LDA and NMF ran in scikit-learn (Pedregosa et al., 2011), BERTopic in two variants, with k-means and with HDBSCAN, and Top2Vec and FASTopic in their own libraries. The models that need the number of topics K, namely LDA, NMF, FASTopic and BERTopic with k-means, were run for eight values from 5 to 30. BERTopic with HDBSCAN and Top2Vec find the number themselves, controlled by the minimum size of a group, which took six values from 4 to 15 works. Each setting was run with five seeds, which change the random starting point of every model, giving 220 runs per input and 660 in all.

Every run was reduced to the same output, the topic of each work and the 25 top words of each topic, taken from the shared vocabulary. The embedding models all received the same vectors, computed by the multilingual model BGE-M3 (Chen et al., 2024), so that their differences come from the models and not from the representation. Some libraries needed adjustments to receive the same input. BERTopic removed the underscore of joined pairs and fitted its word counter on one document per topic, so it was given the shared vocabulary as a fixed list, and Top2Vec, whose default minimum word frequency of 50 would leave almost no words in 244 abstracts, was set to keep the whole vocabulary.

TopicGPT was rewritten with the prompts published by its authors, because the official package would replace libraries used by the rest of the pipeline and relies on cloud services. It ran with Qwen3-14B (Yang et al., 2025), an openly released language model, through the Ollama server on the local graphics card, with its reasoning mode turned off and temperature zero. Its topics are labels, so their top words were taken with the same class-based weighting that BERTopic uses, over the works assigned to each label. Each run needed about 500 calls to the model and an hour, so it was run three times with different reading orders and on the English abstracts only.

### 3.3 Measures and the choice of a model

Table 2 lists the measures. Coherence was computed on two references for each input. The internal one is the modeled texts. For the English abstracts, the external one was built from 18,400 abstracts of articles and reviews indexed by OpenAlex from 2008 to 2025, up to 200 from each of the 92 OpenAlex topics where the program's works fall, with 1.46 million words after cleaning. For the Portuguese inputs it was the body of the theses written in Portuguese, without the introduction and conclusion when these were the modeled text.

**Table 2** Measures applied to every run

| Criterion | Measure |
|---|---|
| Coherence | NPMI of the top 10 words, on the modeled texts and on an external reference |
| Diversity | Share of distinct words among the top 25 words of all topics |
| Coverage | Share of the works of the input that receive a topic |
| Grouping | Silhouette (Rousseeuw, 1987) of the assigned works in SPECTER2, an embedding model trained on scientific papers (Singh et al., 2023), which no topic model used |
| Stability | Mean ARI between the five runs of a setting |
| Rating | Mean score from 1 to 3 given to the top 10 words by Qwen3-14B and Gemma 4 E4B (Gemma Team, 2026), with the prompt of Stammbach et al. (2023) |
| Supervisor agreement | Adjusted mutual information (AMI) between the topics of the assigned works and their main supervisors (Vinh et al., 2010) |

The rating used two language models from different developers, at temperature zero, and their agreement was measured by Krippendorff's ordinal alpha (Hayes & Krippendorff, 2007). The agreement with supervisors assumes that a supervisor tends to work on a few subjects, so a useful map should partly follow them. AMI corrects for chance, so it is near 0 for unrelated groupings and 1 for identical ones. Word coherence by the C_V measure was also computed and placed the same two models, NMF and BERTopic with HDBSCAN, at the top.

The choice followed three rules. First, for each model and input, the setting with the highest internal NPMI among those with diversity of at least 0.7. Second, within each input, the model with the lowest mean rank over all measures, with equal weights. Third, among the three winners, the input with the lowest mean rank over the measures that do not depend on the input's own text, namely coverage, diversity, silhouette, stability, rating and supervisor agreement. The run kept was the seed whose partition agreed most with the other four, the most typical one. These rules were written before the final runs, after a first round on the English abstracts had led to three changes in the measures, the external reference for coherence, coverage counted over all 244 works and a common space for the silhouette. The global taxonomy entered the choice only through the external reference, sampled from the OpenAlex topics of the works, and the agreement with those topics was measured after the choice.

### 3.4 OpenAlex classification and trends

Version 2 of the OpenAlex topic classifier is a Qwen3-8B language model with a final layer over 4,516 topics, which reads the title, the abstract and the venue of a work, cut at 384 tokens, the word pieces that language models read (OurResearch, 2026). Its developers report 82% accuracy for the main topic against an answer key also written by language models. It was applied in two ways to the Portuguese title and the English abstract of each work, since no English title exists. The first was the online service of OpenAlex, which costs US$0.01 per work within a free daily allowance of US$1 per key. A single key was used, and when the allowance ran out the remaining works waited for the daily reset. The second was the released weights on the local graphics card, loaded with 8-bit numbers so that the model fits in its memory. The agreement between the two answered the first part of RQ3.

For the second part, each subject of the chosen model was compared with the global topics of its documents, through the share of the most frequent one, and the two classifications as a whole through AMI. For RQ4, the footprint of each subject was defined as the OpenAlex topics holding at least two of its works, or its most frequent topic when none did. The number of articles and reviews per year in each footprint, in the world and with an author from a Brazilian institution, was obtained from the OpenAlex service by grouping on the publication year from 2008 to 2025, and divided by all articles and reviews of the same scope and years. The change of each footprint from the first to the last period was compared with the change of the subject among the program's works, both as the base 2 logarithm of the ratio of shares, after adding half a work to each local count so that a subject absent in one period stays finite. The local and global changes were compared by Spearman's rank correlation. Finally, Qwen3-14B proposed a short label for each subject from its top ten words and the titles of its three most representative works.

### 3.5 Computing environment

All the work ran on one desktop computer with an Intel Core i7-13700 processor, an NVIDIA RTX A4000 graphics card with 16 GB of memory, and from 7.8 to 11 GB of memory plus 12 GB of swap available to Linux running inside Windows. The graphics card computed the embeddings, ran the OpenAlex classifier and served the language models. The code used Python 3.12, and the versions of every library are listed in the repository. The grid of 660 runs took about an hour, each TopicGPT run about another hour, the conversion of the full texts 79 minutes and the local classification of all works 81 seconds. Every tool and model was free and ran locally, except the OpenAlex service, whose cost stayed within its free allowance. Language models were used in three places of the method, to write the topics of TopicGPT, to rate the topics of every model and to propose the labels of the final subjects. Generative AI tools were used only to translate and edit the text and to improve the performance of the code.

## 4 Results and discussion

The results follow the research questions, from the choice of a model to the program's place in the world.

### 4.1 Which model gives a useful map

Figure 3 shows how six of the measures changed with the number of topics for every model on the English abstracts, with the setting chosen by the first rule highlighted. NMF had the highest internal coherence at every number of topics and a high stability, BERTopic with HDBSCAN the highest external coherence, while LDA and FASTopic stayed unstable at any number of topics. Top2Vec, from a minimum group size of 8, collapsed into one to three topics.

**Fig. 3** Measures against the number of topics, English abstracts. Each line is a model across its settings, the larger marker is the setting chosen, and TopicGPT, with a single setting of 44 topics on average, is left out

![Measures by number of topics](../images/fig01_measures_by_topics.png)

Table 3 compares the models at their chosen settings. NMF with 15 topics had the lowest mean rank. It covered every work, its five runs agreed the most (ARI 0.84) and it had the highest internal coherence and, with BERTopic with k-means, the strongest agreement with supervisors (AMI 0.33). It ranked low on the silhouette and only fourth on diversity. BERTopic with HDBSCAN came second, with the highest external coherence and the second highest silhouette, but it left 10% of the works without a topic and put most of the rest in a few large groups. LDA, the usual baseline, was unstable, so another run would describe the program differently. FASTopic reached perfect diversity only because its topics shared no words, while their coherence was among the lowest. TopicGPT found 52, 62 and 18 topics in its three runs, often broad labels such as the name of a discipline, and changed most from one run to another, and its third run assigned only 104 of the 244 works.

**Table 3** Models at their chosen settings, English abstracts. Topics is the mean over seeds

| Model | Topics | Coverage | NPMI | NPMI ext. | Diversity | Silhouette | Stability | Mean rank |
|---|---|---|---|---|---|---|---|---|
| NMF | 15 | 1.00 | 0.090 | -0.023 | 0.83 | 0.04 | 0.84 | 2.3 |
| BERTopic HDBSCAN | 6 | 0.90 | 0.076 | 0.031 | 0.84 | 0.18 | 0.74 | 2.6 |
| BERTopic k-means | 12 | 1.00 | 0.028 | -0.034 | 0.77 | 0.07 | 0.70 | 3.4 |
| LDA | 5 | 1.00 | 0.015 | 0.016 | 0.77 | 0.05 | 0.30 | 3.9 |
| FASTopic | 8 | 1.00 | -0.144 | -0.079 | 1.00 | 0.05 | 0.32 | 4.2 |
| Top2Vec | 2.4 | 1.00 | -0.439 | -0.201 | 0.90 | 0.19 | 0.22 | 4.3 |
| TopicGPT | 44 | 0.81 | -0.024 | -0.096 | 0.75 | -0.06 | 0.15 | 6.1 |

The external coherence of NMF was slightly negative. Its topics are specific, with words such as the name of a drug or of a plant species studied in a few works, which rarely occur together in the global abstracts even when they belong together in the program. The choice was also checked for its sensitivity. NMF stayed first when any single measure was left out, except coverage, without which BERTopic with HDBSCAN came first, and the two tied when equal values shared the average rank instead of the best one. Within NMF, 10, 12 and 15 topics had nearly the same internal coherence (0.088 to 0.090), so 15 is one good setting among close neighbors rather than a unique optimum.

H1 was not supported on this corpus. The classic factorization model matched or beat the newer ones, as NMF did below about 20 topics in Rüdiger et al. (2022) and as the word-count models did in Lamirel et al. (2026), who also found Top2Vec weak in recall. The instability of LDA agrees with the dispersion of its results reported by Rüdiger et al. (2022). With a model for each input in hand, the next question was whether the input itself mattered.

### 4.2 Does the text change the subjects

NMF won on the Portuguese abstracts too, with 20 topics and a stability of 0.70. To compare the languages directly, each model was run with its English setting and seed on the Portuguese abstracts, and the two partitions were compared over the works they share. BERTopic with HDBSCAN grouped the works almost the same way in both languages (ARI 0.68), close to how much it agreed with itself across seeds (0.74), as expected from a multilingual embedding model. NMF agreed less across languages (0.54) than across its own runs (0.84), since its words are counted separately in each language. The language of the abstract therefore changes the details but not the overall map.

The introduction and conclusion gave partitions that differed more from those of the English abstracts (ARI from 0.26 to 0.51). Within this input, NMF chose 30 topics and every model covered at most the 196 works with both sections, 80% of the program. H2 was not supported. The abstracts, short and written to state the subject, served the purpose better than longer texts, and they are also the field that every library records. The winner within this input, however, led to the most instructive result of the comparison.

### 4.3 When the rules chose a coarse map

The third rule, comparing the winners of the three inputs, chose BERTopic with HDBSCAN on the introduction and conclusion, with only three topics that covered 67% of the 244 works. It won by a small margin, a mean rank of 1.67 against 1.83 for NMF on the English abstracts, because three of the shared measures reward a few broad groups. The silhouette is higher when groups are few, large and apart, and it was computed only on the works that received a topic. Diversity is higher when there are few topics to repeat words. The language models rated broad topics best, so that Top2Vec, with two or three topics, received the highest rating of all, 2.88 against 2.43 for NMF, and the two raters agreed only weakly, with an ordinal alpha of 0.36 on the English topics and 0.32 overall.

A map with three groups that leaves a third of the program out cannot answer RQ3 or RQ4, so the English NMF with 15 topics was chosen instead, and its most typical run was kept. This decision was taken after seeing the results, and the choice of the rules is kept in the files of the study. Had the rules required a coverage of at least 0.9, which no model on the introduction and conclusion reached, the English NMF would have been chosen over the Portuguese one, with a mean rank of 1.17 against 1.83. The episode is itself a finding. A composite of automatic measures, even one built with care, can prefer a coarse and incomplete map, which agrees with Hoyle et al. (2021) that automatic evaluation alone is not enough and supports keeping people in the final choice. The results that follow rest on this choice.

### 4.4 The research subjects and their place in OpenAlex

Table 4 lists the 15 subjects found by NMF, with the labels proposed by Qwen3-14B and the OpenAlex topic most frequent among their works. The subjects are recognizable areas of nanoscience, from nanoemulsions of essential oils and topical formulations to carbon nanotubes, graphene and radiation shielding, and one subject gathers studies about nanotechnology itself, such as patents and public knowledge. Reading the words against the labels also showed a mislabel. The subject called "Nanomedicine for memory enhancement" has top words such as 'animal', 'mouse', 'brain' and 'creatine', and it gathers behavioral studies in animals rather than nanomedicine. A label written by a model is a hypothesis to be checked by people who know the program.

**Table 4** Research subjects of the program, their most frequent OpenAlex topic and their works in the first (2008 to 2014) and last (2021 to 2026) periods

| Subject (label proposed by the language model) | Works | Most frequent OpenAlex topic (share of works) | First | Last |
|---|---|---|---|---|
| Nanoemulsions and essential oils applications | 32 | Essential Oils and Antimicrobial Activity (16%) | 1 | 10 |
| Nanomedicine for memory enhancement | 23 | Nanoparticle-Based Drug Delivery (22%) | 11 | 0 |
| Carbon nanotube synthesis and applications | 23 | Carbon Nanotubes in Composites (48%) | 18 | 1 |
| Graphene-molecule interactions | 20 | Graphene research and applications (40%) | 6 | 7 |
| Nanocapsule topical formulations | 18 | Advancements in Transdermal Drug Delivery (94%) | 11 | 2 |
| Radiation attenuating nanocomposites | 17 | Radiation Shielding Materials Analysis (18%) | 4 | 7 |
| Nanoparticle drug delivery for tissue repair | 15 | Curcumin's Biomedical Applications (20%) | 2 | 11 |
| Adsorption using graphene-based materials | 14 | Adsorption and biosorption for pollutant removal (79%) | 2 | 6 |
| Photocatalytic nanomaterials for water treatment | 13 | Advanced Photocatalysis Techniques (38%) | 2 | 10 |
| Nanotechnology and societal impact | 12 | Nanotechnology research and applications (25%) | 3 | 5 |
| Liposomal formulations with antimony and arsenic trioxide | 12 | Nanoparticle-Based Drug Delivery (50%) | 1 | 6 |
| Anti-inflammatory nanoemulsions from açaí | 12 | Phytochemistry Medicinal Plant Applications (25%) | 1 | 9 |
| Nanocapsule drug delivery | 12 | Nanoparticle-Based Drug Delivery (25%) | 5 | 3 |
| Carbon nanotube toxicity | 11 | Graphene and Nanomaterials Applications (55%) | 6 | 3 |
| Cancer genetic pathways and immune interaction | 10 | Bioinformatics and Genomic Networks (20%) | 3 | 2 |

The classifier answered the first part of RQ3. Run locally, it needed 8.3 GB of the graphics card, classified the whole corpus in seconds and gave the same main topic as the online service for 235 of the 244 documents (96%). H3 was supported. Since both routes use the same released model, the agreement shows that 8-bit numbers and the shortened text sent to the service barely change the answer, not that the answer is correct. A program whose works are not indexed can thus be placed in the global taxonomy at no cost. The 244 works fell into 92 OpenAlex topics, 45 subfields and 17 fields. OpenAlex has no field of nanoscience, so the program appears spread over Materials Science (52 works), Pharmacology, Toxicology and Pharmaceutics (45), Medicine (33) and Engineering (31), among others.

Figure 4 crosses the subjects with the OpenAlex fields. Some sit in one place, such as the topical formulations, 17 of 18 in Pharmacology, and the adsorption studies, 11 of 14 in Environmental Science, each also concentrated in a single OpenAlex topic. Others spread widely, such as the essential oils, whose 32 works fall in 19 global topics and about ten fields. The agreement between the two classifications was moderate, with an AMI of 0.34 between NMF and the OpenAlex topics, close to that of BERTopic and TopicGPT (0.31 to 0.36) and above LDA (0.22) and Top2Vec (0.10). Part of this agreement may come from the external reference of the choice, which was sampled from the same OpenAlex topics. The local subjects are not a coarser copy of the global categories. They cut across them, as Suominen and Toivanen (2016) found for topic models and human classifications and Xie and Waltman (2025) for topics and citation clusters, which is expected in an interdisciplinary field. Knowing where each subject sits, its footprint could then be followed over time.

**Fig. 4** Works of each research subject by OpenAlex field

![Research subjects by OpenAlex field](../images/fig05_openalex_fields.png)

### 4.5 Does the program follow the world

Figure 5 compares, for each subject, the change of its share among the program's works from the first to the last period with the change of its footprint in OpenAlex, in the world and in Brazil. Across the 15 subjects, the Spearman correlation between the local and the global changes was 0.19 (p = 0.49), and only 9 moved in the same direction, so there is no evidence that the program followed the global trend. Between the program and Brazil the correlation was 0.07. Brazil, in contrast, followed the world closely, with a correlation of 0.91, which is expected in part since Brazilian works belong to the world counts and share the same footprints. H4 was not supported, although 15 subjects give little power to detect a weak association.

**Fig. 5** Change of the share of each research subject from the first period, 2008 to 2014, to the last, 2021 to 2026, in the program, in the world and in Brazil

![Trends against the world and Brazil](../images/fig04_trends.png)

The program made its own moves. Nanoemulsions, the anti-inflammatory extracts of açaí and drug delivery for tissue repair grew much faster in the program than in the world, while photocatalysis grew at about the world's pace. Carbon nanotubes, which held 18 of the 76 works of the first period, fell to one work in the last, and the behavioral studies in animals disappeared, while the same topics stayed stable or grew in the world. These shifts may follow the program's own history more than global demand. In each subject a single supervisor holds from a fifth to more than four fifths of the works, so the arrival or departure of one professor can change the map, a link this study did not test. The counts per subject and period are small, often under ten works, so the figure shows directions and not exact rates.

### 4.6 What was tested and not kept

Several options were tested and left out of the final map, and they are reported so that others need not repeat them. TopicGPT is a promising way to obtain labels, but on 244 works its runs were slow, unstable and broad. The introduction and conclusion of the full texts cost the conversion of 244 documents and lost 48 works without improving the subjects. The ratings by language models were kept as one measure among many, since their weak agreement and their preference for broad topics make them unfit to decide alone.

### 4.7 Limitations

The study covers a single program, so its conclusions on models apply to corpora of a few hundred works and may not hold for larger ones. The quality of the subjects was judged by automatic measures and by language models, and the same model, Qwen3-14B, wrote the TopicGPT topics, rated every model and proposed the final labels, so these signals are not independent. The mislabel found in Table 4 shows why a human check is still needed. The settings were chosen and scored on the same data, the measures were revised after a first round, and the final model was chosen after seeing the results, as reported in Section 4.3. The silhouette and the supervisor agreement were computed only on the works that received a topic, which favors models that leave works out. OpenAlex topics are themselves the output of a classifier trained on answers written by a language model, so they serve as a reference and not as ground truth. The trends rest on small counts and compare the program's three periods with publication years of articles, two different kinds of output. Finally, the OpenAlex service is paid beyond a small free allowance, and this study chose to stay within it and rely on the local classifier, so that every step can be repeated at no cost.

## 5 Conclusions

This paper presented a comparison of six families of topic models on the 244 dissertations and theses of the Nanosciences program of Universidade Franciscana, defended from 2008 to 2026, and placed the resulting research subjects in the OpenAlex classification of science. Across 660 runs on three kinds of text and three of TopicGPT, a classic word-count model with 15 topics gave the most balanced map. It covered every work, repeated its subjects across runs and described recognizable areas of the program, while the newer models were unstable, put almost every work in one or two groups or needed an hour per run. The OpenAlex classifier, run locally, gave the same main topic as its online service for 96% of the works and spread the program over 92 topics in 17 fields, and the program's subjects changed over time in ways that did not follow the world, unlike Brazilian research as a whole.

The general objective was achieved, and so were the specific ones, with one change, since the model was finally chosen by reading its topics after the rules preferred a coarse map.

The comparison is fair because every model received the same texts and vocabulary and was scored by the same code, because coherence was also measured against 18,400 global abstracts and groups were checked with an independent description of the texts, and because the chosen model gave nearly the same subjects in repeated runs. Of the four hypotheses, only the one on the local classifier held. On this corpus, newer models and longer texts did not improve the map of a small program, while the global classifier could be reproduced at no cost.

The study also showed that automatic measures and language models can prefer coarse maps and write misleading labels, so the final word on the subjects still belongs to people. Future work could i) validate the subjects and their labels with the professors and students of the program, ii) apply the same pipeline to the other programs of the university and to other libraries of the national catalog, iii) relate the shifts in the subjects to the arrival and departure of supervisors, and iv) offer the map as an interactive tool for the program.

## Statements and Declarations

**Funding.** This study was financed in part by the Coordenação de Aperfeiçoamento de Pessoal de Nível Superior, Brasil (CAPES), Finance Code 001.

**Competing interests.** The authors have no competing interests to declare.

**Data availability.** The code, the derived data and the methodology documents are available at https://github.com/luizbcardoso/astas-topicmodel. The records of the works are public in the digital library of Universidade Franciscana.

## References

Abdelrazek, A., Eid, Y., Gawish, E., Medhat, W., & Hassan, A. (2023). Topic modeling algorithms and applications: A survey. *Information Systems, 112*, Article 102131. https://doi.org/10.1016/j.is.2022.102131

Angelov, D. (2020). *Top2Vec: Distributed representations of topics* (arXiv:2008.09470). arXiv. https://doi.org/10.48550/arXiv.2008.09470

Artifex Software. (2026). *pymupdf4llm* (Version 2.1) [Computer software]. https://github.com/pymupdf/pymupdf4llm

Blei, D. M. (2012). Probabilistic topic models. *Communications of the ACM, 55*(4), 77–84. https://doi.org/10.1145/2133806.2133826

Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet allocation. *Journal of Machine Learning Research, 3*, 993–1022. https://www.jmlr.org/papers/v3/blei03a.html

Chen, J., Xiao, S., Zhang, P., Luo, K., Lian, D., & Liu, Z. (2024). M3-Embedding: Multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation. In *Findings of the Association for Computational Linguistics: ACL 2024* (pp. 2318–2335). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.findings-acl.137

Churchill, R., & Singh, L. (2022). The evolution of topic modeling. *ACM Computing Surveys, 54*(10s), 1–35. https://doi.org/10.1145/3507900

de Souza, M., & Souza, R. R. (2021). Mapeamento de conhecimento científico: Modelagem de tópicos das teses e dissertações do Programa de Pós-Graduação em Ciência da Informação da UFMG. *Em Questão, 27*(3), 228–250. https://doi.org/10.19132/1808-5245273.228-250

Dieng, A. B., Ruiz, F. J. R., & Blei, D. M. (2020). Topic modeling in embedding spaces. *Transactions of the Association for Computational Linguistics, 8*, 439–453. https://doi.org/10.1162/tacl_a_00325

Egger, R., & Yu, J. (2022). A topic modeling comparison between LDA, NMF, Top2Vec, and BERTopic to demystify Twitter posts. *Frontiers in Sociology, 7*, Article 886498. https://doi.org/10.3389/fsoc.2022.886498

Gemma Team. (2026). *Gemma 4 technical report* (arXiv:2607.02770). arXiv. https://doi.org/10.48550/arXiv.2607.02770

Grootendorst, M. (2022). *BERTopic: Neural topic modeling with a class-based TF-IDF procedure* (arXiv:2203.05794). arXiv. https://doi.org/10.48550/arXiv.2203.05794

Hayes, A. F., & Krippendorff, K. (2007). Answering the call for a standard reliability measure for coding data. *Communication Methods and Measures, 1*(1), 77–89. https://doi.org/10.1080/19312450709336664

Honnibal, M., Montani, I., Van Landeghem, S., & Boyd, A. (2020). *spaCy: Industrial-strength natural language processing in Python* [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.1212303

Hosseiny Marani, A., & Baumer, E. P. S. (2023). A review of stability in topic modeling: Metrics for assessing and techniques for improving stability. *ACM Computing Surveys, 56*(5), 1–32. https://doi.org/10.1145/3623269

Hoyle, A., Goel, P., Peskov, D., Hian-Cheong, A., Boyd-Graber, J., & Resnik, P. (2021). Is automated topic model evaluation broken? The incoherence of coherence. In *Advances in Neural Information Processing Systems 34* (pp. 2018–2033). Curran Associates. https://doi.org/10.48550/arXiv.2107.02173

Hubert, L., & Arabie, P. (1985). Comparing partitions. *Journal of Classification, 2*(1), 193–218. https://doi.org/10.1007/BF01908075

Lamirel, J.-C., Lareau, F., Prouteau, T., & Malaterre, C. (2026). Bag-of-words or embedding-based topic models? Comparing LDA, BERTopic, and six other methods. *Scientometrics, 131*(9), 6213–6237. https://doi.org/10.1007/s11192-026-05745-4

Lau, J. H., Newman, D., & Baldwin, T. (2014). Machine reading tea leaves: Automatically evaluating topic coherence and topic model quality. In *Proceedings of the 14th Conference of the European Chapter of the Association for Computational Linguistics* (pp. 530–539). Association for Computational Linguistics. https://doi.org/10.3115/v1/E14-1056

Lee, D. D., & Seung, H. S. (1999). Learning the parts of objects by non-negative matrix factorization. *Nature, 401*(6755), 788–791. https://doi.org/10.1038/44565

Leydesdorff, L., & Nerghes, A. (2017). Co-word maps and topic modeling: A comparison using small and medium-sized corpora (*N* < 1,000). *Journal of the Association for Information Science and Technology, 68*(4), 1024–1035. https://doi.org/10.1002/asi.23740

McInnes, L., Healy, J., & Astels, S. (2017). hdbscan: Hierarchical density based clustering. *Journal of Open Source Software, 2*(11), Article 205. https://doi.org/10.21105/joss.00205

McInnes, L., Healy, J., & Melville, J. (2018). *UMAP: Uniform manifold approximation and projection for dimension reduction* (arXiv:1802.03426). arXiv. https://doi.org/10.48550/arXiv.1802.03426

OurResearch. (2026). *OpenAlex topic classification* (Version 2.0.0) [Computer software and model]. GitHub. https://github.com/ourresearch/openalex-topic-classification

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://www.jmlr.org/papers/v12/pedregosa11a.html

Pham, C. M., Hoyle, A., Sun, S., Resnik, P., & Iyyer, M. (2024). TopicGPT: A prompt-based topic modeling framework. In *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)* (pp. 2956–2984). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.naacl-long.164

Priem, J., Piwowar, H., & Orr, R. (2022). *OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts* (arXiv:2205.01833). arXiv. https://doi.org/10.48550/arXiv.2205.01833

Prouteau, T., Lareau, F., Dugué, N., Lamirel, J.-C., & Malaterre, C. (2026). When numbers tell half the story: Human-metric alignment in topic model evaluation. In *Proceedings of the Fifteenth Language Resources and Evaluation Conference (LREC 2026)* (pp. 5970–5980). European Language Resources Association. https://doi.org/10.63317/387fiwstpipw

Řehůřek, R., & Sojka, P. (2010). Software framework for topic modelling with large corpora. In *Proceedings of the LREC 2010 Workshop on New Challenges for NLP Frameworks* (pp. 45–50). ELRA. https://is.muni.cz/publication/884893/en

Röder, M., Both, A., & Hinneburg, A. (2015). Exploring the space of topic coherence measures. In *Proceedings of the Eighth ACM International Conference on Web Search and Data Mining* (pp. 399–408). ACM. https://doi.org/10.1145/2684822.2685324

Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics, 20*, 53–65. https://doi.org/10.1016/0377-0427(87)90125-7

Rüdiger, M., Antons, D., Joshi, A. M., & Salge, T.-O. (2022). Topic modeling revisited: New evidence on algorithm performance and quality metrics. *PLOS ONE, 17*(4), Article e0266325. https://doi.org/10.1371/journal.pone.0266325

Singh, A., D'Arcy, M., Cohan, A., Downey, D., & Feldman, S. (2023). SciRepEval: A multi-format benchmark for scientific document representations. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 5548–5566). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.emnlp-main.338

Stammbach, D., Zouhar, V., Hoyle, A., Sachan, M., & Ash, E. (2023). Revisiting automated topic model evaluation with large language models. In *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 9348–9357). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.emnlp-main.581

Sugimoto, C. R., Li, D., Russell, T. G., Finlay, S. C., & Ding, Y. (2011). The shifting sands of disciplinary development: Analyzing North American library and information science dissertations using latent Dirichlet allocation. *Journal of the American Society for Information Science and Technology, 62*(1), 185–204. https://doi.org/10.1002/asi.21435

Suominen, A., & Toivanen, H. (2016). Map of science with topic modeling: Comparison of unsupervised learning and human-assigned subject classification. *Journal of the Association for Information Science and Technology, 67*(10), 2464–2476. https://doi.org/10.1002/asi.23596

Tan, T., Clark, O. J., Derry, M. J., Millar, P., Nentwich, M., Pickston, J., Terrill, N., Wagner, A., Walters, A. C., Watson, M., Rocca-Serra, P., Sansone, S.-A., & Collins, S. P. (2026). Topic classification of synchrotron experiment proposals using the OpenAlex model: Enhancing metadata granularity and assessing live service feasibility. *Journal of Synchrotron Radiation, 33*(5), 1589–1604. https://doi.org/10.1107/S1600577526006685

Thelwall, M., & Pinfield, S. (2024). The accuracy of field classifications for journals in Scopus. *Scientometrics, 129*(2), 1097–1117. https://doi.org/10.1007/s11192-023-04901-4

van Eck, N. J., & Waltman, L. (2024, January 24). *An open approach for classifying research publications*. Leiden Madtrics, CWTS. https://www.leidenmadtrics.nl/articles/an-open-approach-for-classifying-research-publications

Vasilas, K., Frost, M., Spalevic, M., Haustein, S., Wang, L., & Kozlowski, D. (2026). *Assessing the quality of OpenAlex Topics as a classification system* [Conference paper]. 30th International Conference on Science and Technology Indicators, Antwerp. Zenodo. https://doi.org/10.5281/zenodo.22656226

Vinh, N. X., Epps, J., & Bailey, J. (2010). Information theoretic measures for clusterings comparison: Variants, properties, normalization and correction for chance. *Journal of Machine Learning Research, 11*, 2837–2854. https://www.jmlr.org/papers/v11/vinh10a.html

Wu, X., Nguyen, T., Zhang, D. C., Wang, W. Y., & Luu, A. T. (2024). FASTopic: Pretrained Transformer is a fast, adaptive, stable, and transferable topic model. In *Advances in Neural Information Processing Systems 37* (pp. 84447–84481). Curran Associates. https://doi.org/10.52202/079017-2683

Xie, Q., & Waltman, L. (2025). A comparison of citation-based clustering and topic modeling for science mapping. *Scientometrics, 130*(5), 2497–2522. https://doi.org/10.1007/s11192-025-05324-z

Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng, B., Yu, B., Gao, C., Huang, C., Lv, C., Zheng, C., Liu, D., Zhou, F., Huang, F., Hu, F., Ge, H., Wei, H., Lin, H., Tang, J., . . . Qiu, Z. (2025). *Qwen3 technical report* (arXiv:2505.09388). arXiv. https://doi.org/10.48550/arXiv.2505.09388
