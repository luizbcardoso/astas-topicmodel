# Automatic Mapping of Research Lines on Nanosciences Literature with Topic Modeling, LLMs and the OpenAlex classifier¹

Luiz Batista Cardoso², Mauricio Pereira Braga³, Gabriel Azenha Fachim⁴, William Leonardo da Silva⁵ and Mirkos Ortiz Martins⁶

¹ Research work developed in the Graduate Program in Nanosciences of Universidade Franciscana, part of the first author's dissertation.

² Graduate student, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. Corresponding author. luiz.bcardoso@ufn.edu.br, https://orcid.org/0009-0003-7344-4008

³ Graduate student, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. mauricio.pereira@ufn.edu.br, https://orcid.org/0009-0003-4346-5836

⁴ Graduate student, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. gabriel.afachim@ufn.edu.br, https://orcid.org/0009-0002-8511-4025

⁵ Professor, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. w.silva@ufn.edu.br, https://orcid.org/0000-0002-7804-9678

⁶ Professor, Graduate Program in Nanosciences, Universidade Franciscana, Santa Maria, RS, Brazil. mirkos@ufn.edu.br, https://orcid.org/0000-0002-3983-1624

## Abstract

Following the extraction of the records of the Graduate Program in Nanosciences of Universidade Franciscana, 244 dissertations and theses defended from 2008 to 2026, this study sought its research lines in their texts and how they compare with world science. Several topic modeling methods, which group texts that share words or meaning, were tested on the abstracts and parts of the full texts. The most reliable one found ten lines in three areas, nanoformulations for health, nanomaterials and their uses, and cancer bioinformatics. Language models running locally then named each line and sorted each thesis by its main nanomaterial and application. From the first period, 2008 to 2014, to the last, 2021 to 2026, the theses shifted from carbon nanotubes and studies of material properties toward lipid carriers, nanoemulsions, composite biomaterials and water treatment. The OpenAlex classifier, which assigns publications to global research topics, spread the same works over 92 topics in 17 fields. Its grouping matched the local one only in part, about as well as grouping by supervisor, because it sorts by discipline while each line joins a kind of nanomaterial with an application. The rise or fall of each line did not clearly follow worldwide publications on the matching OpenAlex topics, but rather the arrival and departure of supervisors. Topic modeling therefore describes the program in its own terms, while OpenAlex places it in the global classification of research. Future work will review the results with the program's members and apply the process to other programs.

**Keywords:** Brazil, Graduate education, Text mining, Thematic evolution, Theses and dissertations

## 1 Introduction

In the context of academic research, graduate programs record their dissertations and theses in digital libraries. In Brazil, these libraries feed a national catalog, and each record holds the title, the abstracts, the supervisors and the full text of the work. One record at a time, the catalog serves anyone looking for a specific study. Taken together, the records could also show what a program studies, how its subjects change and how they relate to research elsewhere. These questions matter to the program, to those who evaluate it and to students choosing where to apply.

This study takes the graduate program in Nanosciences of Universidade Franciscana, in southern Brazil, as its case. Its first master's dissertation was defended in 2008 and its first doctoral thesis in 2015. A companion study by the same authors, submitted for publication and available as a preprint (Cardoso et al., 2026), gathered and cleaned the program's records into 244 distinct works. The records alone do not say what the program studies. Most keywords are unique, since 81% of the 655 distinct English keywords appear in only one work, and the research line field holds broad categories of the national funding agencies, such as 'Interdisciplinar'. A summary of the subjects must therefore come from the texts.

Topic modeling is the usual way to find the subjects of a collection without reading every text. A topic model groups documents that use similar words and describes each group by its most typical words (Blei, 2012). Older models count words, newer ones group texts by meaning, and the most recent ask a large language model, the kind of system behind conversational assistants, to write the topics. Studies disagree on which kind works best, and most of them test thousands of documents (Egger & Yu, 2022; Rüdiger et al., 2022; Lamirel et al., 2026). A single program has a few hundred.

A map of the program also raises the question of how it relates to research elsewhere. The open database OpenAlex (Priem et al., 2022) classifies the publications it indexes into about 4,500 topics, grouped into subfields, fields and domains (van Eck & Waltman, 2024). Theses are rarely among them. In November 2026, OpenAlex listed 6,884 works of the university, but only 20 dissertations. OpenAlex has, however, released the model it uses to classify new publications (OurResearch, 2026). The program's theses can therefore be classified in the same way, compared with the local subjects and followed over time alongside the publications of the world and of Brazil.

Four research questions (RQ) guided the study. RQ1 asks which topic model gives a useful and stable map of the 244 works. RQ2 tests if the text used changes that map. RQ3 asks if language models can name and check the topics, and describe each work by its nanomaterial, application and methods. RQ4 looks at where the program sits in the OpenAlex classification, whether a free copy of the classifier running on a local computer can replace the paid online service, and whether the program's subjects changed with world publications or with its own supervisors.

The general objective of this work was to find the research lines of a graduate program in the texts of its works, check them and place them in the OpenAlex classification. The specific objectives were i) to review topic modeling methods, how they are evaluated and how language models now take part in both, ii) to prepare three texts of the same works, the English abstract, the Portuguese abstract and sections of the full text, iii) to run every method with many settings, score all runs with the same measures and choose one by a ranking rule, iv) to test whether the text changes the map, v) to name and check the topics and describe each work by its nanomaterial and application, vi) to classify the works with the OpenAlex classifier, locally and through its online service, and compare both results, and vii) to compare the change of each research line over time with world and Brazilian publications and with the supervisors. Fig. 1 summarizes the process and the main results. The next section presents the models, how they are evaluated, the use of language models and related work, the third describes the data and methods, the fourth the results and their discussion, and the last the conclusions.

**Fig. 1** The process and the main results of the study

![Graphical abstract](../images/diagram1_graphical_abstract.png)

## 2 Background and related work

This section presents the models compared, how their quality is measured, how language models changed both tasks, and the studies closest to this one.

### 2.1 Families of topic models

Surveys group topic models into families by the way they represent a text (Churchill & Singh, 2022; Abdelrazek et al., 2023). The oldest family counts words. Latent Dirichlet Allocation (LDA) assumes that each document mixes a few topics, and that each topic is a set of words with different weights. It estimates both from the word counts (Blei et al., 2003). Non-negative matrix factorization (NMF) reaches a similar result with linear algebra. It splits the table of word weights per document into two smaller tables with no negative values, one linking documents to topics and one linking topics to words (Lee & Seung, 1999).

A second family starts from embeddings. An embedding is a list of numbers that a language model produces for a text, so that texts with similar meaning get similar lists. BERTopic first compresses these lists with Uniform Manifold Approximation and Projection (UMAP) (McInnes et al., 2018). It then groups them either with k-means, which needs the number of groups in advance, or with HDBSCAN, which finds the groups from the density of the points and may leave some documents without a group (McInnes et al., 2017). Each group is described by the words that set it apart (Grootendorst, 2022). Top2Vec describes each group by the words closest to its center (Angelov, 2020). FASTopic, a recent neural model, learns topics from given embeddings and is reported to be fast and stable (Wu et al., 2024). Finally, TopicGPT asks a large language model to read the documents and propose topic names, then merges similar names and assigns each document to one of them (Pham et al., 2024). Models this different need measures that judge all of them on equal terms.

### 2.2 Evaluating topic models

No single measure decides which model is better. Coherence asks whether the top words of a topic tend to appear in the same texts. It is usually computed as the normalized pointwise mutual information (NPMI) of word pairs, or with the related C_V measure (Röder et al., 2015), and higher is better. NPMI goes from -1, for words that never appear together, through 0, for words that meet by chance, to 1, for words that always appear together. When counted on a large reference collection such as Wikipedia, coherence follows human judgment closely (Lau et al., 2014). Diversity is the share of distinct words among the top words of all topics, from 0 to 1, where higher means less repetition between topics (Dieng et al., 2020). Stability asks whether repeated runs give the same grouping (Hosseiny Marani & Baumer, 2023). It is often measured with the adjusted Rand index (ARI), which is 1 for identical groupings and close to 0 for random ones, so higher is better (Hubert & Arabie, 1985).

These measures have known limits. Hoyle et al. (2021) showed that automatic coherence can disagree with human judgment, and Rüdiger et al. (2022) found that coherence did not follow accuracy against a known classification. Prouteau et al. (2026) also found that automatic measures and human judgment do not always agree, especially in specialized fields such as their corpus of philosophy of science. Coherence is therefore best combined with measures of grouping, coverage and stability, and with some reading of the topics. Language models can now do that reading at scale.

### 2.3 Language models in topic modeling

Large language models entered topic modeling in two ways. In the first, they write the topics themselves. Examples are TopicGPT (Pham et al., 2024), PromptTopic (Wang et al., 2023) and LLooM, which asks for named concepts with explicit rules for what belongs to each (Lam et al., 2024). Early studies found that such topics had readable titles (Mu, Dong, et al., 2024). Later work found topics of uneven breadth, some not supported by the texts (Mu, Bai, et al., 2024), documents left without a topic and many calls to the model (Yang et al., 2024), and difficulties with specialized collections unless people guide the process (Li et al., 2025). In the second way, a language model only names groups found by another method. Studies in scientometrics report that such names can match those written by people (Kozlowski et al., 2026; Murray et al., 2026). Smetana and Khazanovich (2026) also used a language model to assign categories to engineering articles from their abstracts and full texts, with modest accuracy in a manual check.

Retrieval-augmented generation, in which a model is given passages retrieved for each question, is used mostly to answer questions about a collection or to summarize it (Edge et al., 2024; Murugaraj et al., 2025). Only one preprint was found that used it to discover topics (Spielberger et al., 2025). Language models now also judge topics. Their ratings agree with people on word lists (Stammbach et al., 2023; Yang, X., et al., 2025) and on groups of documents (Hoyle et al., 2025). However, their reliability varies with the task (Bavaresco et al., 2025), and small changes in the prompt can change the conclusions of a study (Baumann et al., 2025). Scientometrics has been urged to match each use of these tools to its task and goal (Lepori et al., 2026).

Two further questions shaped the design of this study. The first is which text to model. Studies with LDA found that full texts give more coherent topics than abstracts, especially in small collections (Syed & Spruit, 2017; Cao et al., 2023). Embedding models, however, read only a limited span of text, so long documents must be cut into parts or reduced to selected sections. The second question is the global reference. Classifiers based on language models now place papers into fixed schemes of fields with good accuracy (Shahi & Hummel, 2025), and OpenAlex adopted one. Yet the independent checks of OpenAlex topics assessed its earlier version (Vasilas et al., 2026) or documents of another kind (Tan et al., 2026), and maps built from text and from citations capture different subjects (Bascur et al., 2025; Constantino et al., 2025). Most of this evidence comes from thousands of documents, which leads to the studies closest to a single program.

### 2.4 Related work

Comparisons on tweets and scientific articles show that the classic models remain competitive. Egger and Yu (2022) read the topics of 31,800 tweets and found BERTopic and NMF the most useful and LDA the weakest. Among the classic methods compared against known categories by Rüdiger et al. (2022), NMF was the best below 20 topics. Lamirel et al. (2026), with 16,917 articles in philosophy of science, found Top2Vec low in recall and the models that count words close to the newer ones. Leydesdorff and Nerghes (2017) found that, in sets of fewer than a thousand documents, topic models and co-word maps gave significantly different results, a warning for small collections.

Topic models have also been applied to dissertations and theses. Sugimoto et al. (2011) used LDA on 3,121 dissertations in library and information science to trace how the field changed over eight decades. de Souza and Souza (2021) applied LDA to the works of a single Brazilian graduate program and found 14 topics related to its research lines. Both studies used one model only, so they could not tell whether another model would describe the program differently.

Relating such topics to an established classification has been treated as a dialogue rather than a test. Suominen and Toivanen (2016) compared a topic model of Finnish science with a classification made by people and found neither better. Xie and Waltman (2025) found that groups based on text and clusters based on citations overlap only in part. Thelwall and Pinfield (2024) showed that the field labels of a major database often disagree with the titles and abstracts of the articles. OpenAlex topics come from citation clusters (van Eck & Waltman, 2024), and new works are assigned to them by a classifier whose earlier version reached a precision from 54% to 83%, depending on the field (Vasilas et al., 2026). Tan et al. (2026) applied it to synchrotron proposals outside OpenAlex, and experts judged at least one of its answers relevant for most of them. In a search that was not exhaustive, no study was found that used it to classify the works of a graduate program. In that case every work counts, no citations link the documents, and the results must be repeatable on one desktop computer.

## 3 Data and methods

The study was organized as a pipeline of Jupyter notebooks, one per stage. Each notebook reads the files written by the previous one, so any stage can be repeated alone. Fig. 2 shows the stages that lead to the final topics as an activity diagram of the Unified Modeling Language (UML). The black dot is the start, rounded boxes are actions, arrows give their order and the circled dot is the end. Three later notebooks use the final topics to validate them, describe each work by facets and compare every grouping of the works. Every number in this text can be traced to a log line or a results file in the repository given in the Statements and Declarations.

**Fig. 2** Activity diagram of the pipeline up to the final topics, with the notebook that runs each step

![Activity diagram](../images/diagram2_activity.png)

### 3.1 Corpus and inputs

The corpus is the 244 dissertations and theses of the Nanosciences program, 180 master's dissertations and 64 doctoral theses, defended from 2008 to 2026. For the analysis over time, they were split into three periods, from 2008 to 2014 (76 works, all master's), from 2015 to 2020 (84) and from 2021 to 2026 (82). The two works without a defense date were left out of this analysis only.

The main input is the English abstract. It is the only text that all 244 works have in one language, and the language in which the OpenAlex classifier and the embedding models were mostly trained. The Portuguese abstract, present in 243 works, formed a second input. The third came from the full texts. It rests on the idea that the introduction and the conclusion state the problem and the findings in the authors' own words, while the chapters of methods and results are full of technical detail.

The repository lists 291 files in Portable Document Format (PDF) for the 244 works, often a complete and a partial version of the same work. One file was kept per work, the complete text when it could be downloaded and the partial version for 6 works. Each file was converted to Markdown, a plain text format that marks headings, with pymupdf4llm 2.1 (Artifex Software, 2026), which recognizes headings by their font. The conversion took 79 minutes. The introduction was taken from the first heading 'INTRODUÇÃO' followed by at least 100 words, which skips the table of contents. The conclusion was taken from the last heading such as 'CONCLUSÃO' or 'CONSIDERAÇÕES FINAIS' before the appendices and the last reference list, which skips the conclusions of articles attached to some theses. Each section ended at the next main chapter. Both sections were found, in Portuguese, in 238 works, which formed the third input. The body of the text, from the introduction to the end of the conclusion, was found in 239 works and used later as an independent check.

The texts were reduced to lists of words with spaCy (Honnibal et al., 2020), keeping the base form of nouns, proper nouns and adjectives. Words about writing a thesis rather than its subject, such as 'study', 'result' and 'objective', and generic adjectives such as 'high' and 'new' were removed. Singular and plural forms were joined unless the ending was typical of a Latin name, and frequent pairs such as 'zeta_potential' were joined with gensim (Řehůřek & Sojka, 2010). Words found in fewer than two works or in more than half of them were dropped. This gave each input one vocabulary, shared by every model. Table 1 describes the three inputs.

**Table 1** The three inputs prepared from the same works

| Measure | English abstracts | Portuguese abstracts | Introduction and conclusion |
|---|---|---|---|
| Works | 244 | 243 | 238 |
| Median words per work | 342 | 366 | 1,482 |
| Words kept after cleaning | 31,388 | 29,997 | 121,962 |
| Distinct words shared by the models | 2,452 | 2,496 | 6,514 |

### 3.2 Models and settings

Six models were compared, with BERTopic in three variants, so that the answer to RQ1 covers kinds of model and not only software libraries. LDA and NMF ran in scikit-learn (Pedregosa et al., 2011), and the others in their own libraries. LDA, NMF, FASTopic and the k-means variant of BERTopic need the number of topics, K, which took eight values from 5 to 30. The HDBSCAN variant and Top2Vec find the number of topics themselves from a minimum group size, which took six values from 4 to 15 works. The third BERTopic variant moved each work left out by HDBSCAN to its nearest topic, the remedy its documentation offers. Each setting was run with five seeds, which change the random starting point. This gave 250 runs per input and 750 in all.

Every run was reduced to the same output, the topic of each work and the 25 top words of each topic, taken from the shared vocabulary. The embedding models all received the same vectors, computed by the multilingual model BGE-M3 (Chen et al., 2024), so their differences come from the models and not from the vectors. The libraries were adjusted to use the shared vocabulary.

TopicGPT was rewritten from the prompts published by its authors, because the official package would replace libraries used by the rest of the pipeline and relies on cloud services. It ran with Qwen3-14B (Yang, A., et al., 2025), an openly released language model, served on the local computer with its reasoning mode turned off and temperature zero. Its topics are names rather than word lists, so their top words were taken with the same weighting that BERTopic uses, over the works assigned to each name. A full run needed about 500 calls to the model and about one hour. It was therefore run three times, with different reading orders, and on the English abstracts only, which brought the total to 753 runs.

### 3.3 Measures and the choice of a model

Table 2 lists the seven criteria used to score every run. Coherence was computed as NPMI and C_V on the modeled texts, and as NPMI on a larger reference collection. For the English abstracts, the reference was built from 18,400 abstracts of articles and reviews indexed by OpenAlex from 2008 to 2025. Up to 200 were taken from each of the 92 OpenAlex topics where the program's works fall, giving 1.46 million words after cleaning. For the Portuguese inputs, the reference was the body of the same works, without the introduction and conclusion when these were the modeled text, so it is longer but not independent. The silhouette, which measures how well separated the groups are, was computed with SPECTER2, an embedding model trained on scientific papers (Singh et al., 2023) that no topic model used. The rating was given by Qwen3-14B and by Gemma 4 (Gemma Team, 2026), a smaller model from another developer, with the published prompt of Stammbach et al. (2023). Their agreement was measured by Krippendorff's ordinal alpha, which is 1 for full agreement and 0 for agreement by chance (Hayes & Krippendorff, 2007).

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

The agreement with supervisors assumes that each supervisor works on a few subjects, so a useful map should partly follow them. It was measured by AMI, which corrects for chance. AMI is near 0 for unrelated groupings and 1 for identical ones, and higher means closer. The silhouette and the supervisor agreement were computed over all 244 works, with the works left out by a model counted as one group, so that leaving works out brings no advantage.

The choice followed four steps. First, for each model and input, the setting with the highest internal NPMI was taken among those with a diversity of at least 0.7 and at least five effective topics. The number of effective topics is the exponential of the entropy of the topic sizes, and this threshold rules out maps where one or two groups hold almost every work. When no setting met both thresholds, the most diverse one was taken, as happened for LDA and Top2Vec on the English abstracts. Second, within each input, the model with the lowest mean rank over the seven criteria was chosen, first place being the best on a criterion, with equal weights and tied models sharing the mean rank. The sensitivity of this ranking was checked with 15 variants, the full ranking with ties given the best position and each criterion left out in turn under both ways of treating ties. Third, among the winners of the three inputs that cover at least 90% of the works, the input with the lowest mean rank was chosen, over all criteria except coherence, which depends on the input's own text. Fourth, the seed whose grouping agreed most with the other four was kept as the final run. These rules are the second version, written after a first round that is described at the start of the results. OpenAlex entered the choice only through the coherence reference, sampled from the topics of the program's works, and the agreement with OpenAlex topics was measured only after the choice.

### 3.4 Independent checks of the choice

Three checks used information that the ranking did not use. The first compared the groupings with the full texts. The 239 bodies were cut into pieces of about 1,000 words, embedded with BGE-M3 and averaged per work. For each work, the share of its ten nearest bodies in the same topic was compared with the share expected from 100 random shuffles of the topics. This lift over chance is higher when the topics follow the full texts better. The second check refitted each model on 20 bootstrap samples, drawn with replacement, and compared the resulting grouping of all 244 works with the original one. The third ran the three inputs on the 238 works they share. In addition, BERTopic with outliers reassigned was rerun with fewer UMAP neighbors, 5 and 10 instead of 15, as one might try on a small corpus, and its best setting joined the English ranking as a ninth candidate. Finally, each work received the normalized sum of its abstract and body vectors, and k-means with ten groups was run on these combined vectors and, as a control, on the abstract vectors alone.

### 3.5 Labels, validation and facets

Qwen3-14B wrote a name, or label, for each final topic. The first version used the topic's top ten words and the titles of its three most typical works. A second version used up to 15 titles of the topic. No retrieval-augmented generation was used in this or any other step, since each prompt holds all the text it needs, one record or the titles of one topic.

The validation followed the design of a check by people, with language models in their place. The first step was an expert reading. A language model, Claude (Anthropic), was asked to act as a reviewer in nanoscience. It read the titles of all 244 works under their topic and recorded the common theme, which works fit it and whether each label named it. The expert reader was therefore a model and not a person. In the second step, each record was shown with the ten labels to two local models, Qwen3-14B, which wrote the labels, and Gemma 4, which did not, and each model chose one label. If the labels describe their topics, the models should assign each work to the same topic as NMF did. This was measured by accuracy, the share of works assigned to the same topic, and by Cohen's kappa, which is 1 for perfect agreement and 0 for chance (Cohen, 1960). Higher is better for both.

Facets describe every work along separate axes. The idea follows concept induction (Lam et al., 2024), but with closed lists, so the results can be counted. A local model read the title, keywords and English abstract of each work and answered in a fixed format. It gave a quote from the record as evidence, the main nanosystem among 10 classes, the main application among 12, and yes or no for 8 methods. The lists were written from the expert reading. They are a reading aid for this program, not a standard taxonomy. Qwen3-14B gave the answers used in the results, and Gemma 4 answered the same prompt to measure agreement.

### 3.6 OpenAlex classification and trends

Version 2 of the OpenAlex topic classifier is a Qwen3-8B language model with a final layer over 4,516 topics. It reads the title, the abstract and the venue of a work, cut at 384 tokens, the pieces of words that language models read (OurResearch, 2026). Its developers report 82% accuracy for the main topic, against an answer key also written by language models. Since no English title exists, it was applied to the Portuguese title and the English abstract of each work, in two ways. The first was the online service of OpenAlex, which costs US$0.01 per work, within a free daily allowance of US$1 per key. Only one key was used, and when the daily allowance ran out, the remaining works waited for the next day. The second was the released model on the local graphics card, loaded with 8-bit numbers so that it fits in memory, reading exactly the text sent to the service. The agreement between the two answers the first part of RQ4.

Each local topic was compared with the OpenAlex topics of its works, and the two classifications as a whole were compared through AMI. For the trends, each local topic was matched to a footprint, the set of OpenAlex topics holding at least two of its works, or its most frequent one. The yearly number of articles and reviews in each footprint was obtained from the OpenAlex service from 2008 to 2025, both worldwide and with an author from a Brazilian institution, and divided by all articles and reviews of the same scope. This gives the footprint's share of all publications in each year. The change from the first to the last period was measured, for the footprint and for the program, as the base 2 logarithm of the ratio of shares. It is positive for growth and negative for decline, and half a work was added to each local count so that a line absent in one period stays finite. The two changes were compared by Spearman's rank correlation, which goes from -1 to 1 and is higher when both put the lines in the same order. To test the role of supervisors, the expected share of each line in a period was computed as if every main supervisor had kept the topic mix of all their works, so that only their arrival and departure could change it. This expected change was then compared with the observed one.

Finally, every grouping of the works was compared with every other through AMI. The groupings included the topic models, the OpenAlex topic, subfield and field, the label reassignment, the facets, the main supervisor and the research line recorded in the repository. They also included the communities found by the Louvain method (Blondel et al., 2008) in a network of people, where two works are linked by every person they share as supervisor, co-supervisor or committee member.

### 3.7 Computing environment

All the work ran on one desktop computer with an Intel Core i7-13700 processor, an NVIDIA RTX A4000 graphics card with 16 GB of memory, and 12 GB of RAM for Linux inside Windows (WSL2), running Ubuntu 26.04 LTS. The graphics card computed the embeddings, served Qwen3-14B and Gemma 4 through Ollama 0.33.3 and ran the OpenAlex classifier, which needs about 25 GB in 16-bit numbers and took 8.3 GB in 8 bits. The grid of 750 runs took 33 minutes, and each TopicGPT run about an hour. Every tool and model was free and ran locally, except the OpenAlex service, whose cost of about US$2.5 for the tags stayed within the free daily allowance.

## 4 Results and discussion

The results start with what changed in the method along the way. They then follow the four research questions, and close with all groupings on one scale and the limitations.

### 4.1 What was tested and what changed

The first version of the ranking chose BERTopic with HDBSCAN on the introduction and conclusion. That map had only three groups and covered only 67% of the works. Three features of the first rules explain the choice. The silhouette was computed only on the works that received a topic, diversity is higher when few groups can repeat words, and the language models rated broad topics best. Such a map could not serve the comparison with OpenAlex or the trends, so the English NMF with 15 topics was chosen by hand. The ranking was then revised into the version of Section 3.3, and the revised rules, applied to the saved runs, chose that same NMF without a manual step. A review of the code also found errors. Top2Vec ignored the saved vectors, the merging step of TopicGPT corrupted labels and the section rules missed some chapter headings. After the fixes, the full-text input grew from 196 to 238 works and the whole pipeline ran again. On the corrected data, the revised rules chose NMF with ten topics on the English abstracts, while the first version still picks an NMF with five topics on the full text. A combination of automatic measures can therefore prefer a coarse map, as Hoyle et al. (2021) warned for automatic evaluation in general.

### 4.2 Which model gives a useful map

Two of the criteria are enough to see why one model stood out. Coherence asks whether the top words of a topic tend to appear in the same texts, and stability asks whether a new run with another random start gives the same grouping. Fig. 3 places every model at its chosen setting on these two axes. NMF is the only one high on both, with almost identical maps on every run. BERTopic with k-means is stable but less coherent, Top2Vec is stable but its word lists hardly hang together, and LDA, FASTopic and TopicGPT change from run to run.

**Fig. 3** Coherence and stability of the models at their chosen settings on the English abstracts. Coherence is the NPMI of the top words of each topic on the modeled texts, stability the ARI between runs with five seeds, and higher is better on both. Top2Vec, far to the left, is drawn at the edge with its value

![Model choice](../images/fig10_model_choice.png)

Fig. 4 shows how six of the measures changed with the number of topics for every model on the English abstracts, with the chosen setting of each model highlighted. NMF had the highest internal coherence at almost every number of topics, and the highest stability at most of them. BERTopic with HDBSCAN had the highest external coherence and silhouette, but left from 10% to 25% of the works without a topic. LDA and FASTopic stayed unstable at any number of topics.

**Fig. 4** Measures against the number of topics, English abstracts. Each line is a model across its settings, the larger marker is the setting chosen, higher is better in every panel, and TopicGPT, with a single setting of 51 topics on average, is left out

![Measures by number of topics](../images/fig01_measures_by_topics.png)

Table 3 gives the final ranking on the English abstracts. NMF with ten topics had the lowest mean rank. It covered every work and its runs were almost identical. It ranked first on coherence and stability, second on diversity, rating and supervisor agreement, and low on the silhouette. Its lead in coherence holds on its own texts only. On the OpenAlex reference its NPMI was negative, so its top words met there less often than by chance, below LDA and both HDBSCAN variants. The internal NPMI also served both to pick its setting and in the ranking. BERTopic with outliers reassigned came second, about one rank behind. The variant with fewer UMAP neighbors ranked just below it, so fewer neighbors did not help. NMF was first in all 15 variants of the ranking.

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

TopicGPT came last. Its three runs kept 85, 133 and 73 topics, of which 45 to 57 were used. Many were broad, at the level of a discipline, such as 'Materials Science' or 'Toxicology'. The runs agreed with each other at an ARI of only 0.33, where 1 would mean identical runs, since the topics changed with the reading order. This matches the uneven breadth and the need for human guidance reported for such models (Mu, Bai, et al., 2024; Li et al., 2025). The two raters agreed weakly, with an ordinal alpha of 0.42 on the English topics and 0.24 overall, where 1 is full agreement. They also gave their highest mean rating to Top2Vec, whose word lists had the lowest coherence. The ratings were therefore kept as one criterion among seven, and not as a judge.

The choice of ten topics sits inside the noise of coherence. The mean internal NPMI of NMF was 0.0883 with ten topics and 0.0879 with 15, a difference of 0.0004. The two maps agree at an AMI of 0.69, on a scale where 1 means identical, and the ten lines are mostly unions of the fifteen. The finer map gives its own line to a few studies of nanotechnology and society, which the coarser map places with carbon nanotubes. The number of topics therefore remains a choice to discuss with the program.

The independent checks qualified the result without changing it. Every grouping matched the full-text bodies far above chance. At equal numbers of topics, BERTopic with k-means matched the bodies best and NMF second, at every value from 5 to 30. At their chosen settings the two were almost tied, with a lift over chance of 0.419 and 0.416, where higher is better. The HDBSCAN variants and Top2Vec, with fewer topics, reached higher lifts, from 0.43 to 0.48, although the bodies were embedded with the same encoder these models used. Under bootstrap resampling, BERTopic with k-means was the most robust, with a mean ARI of 0.45, where higher means more robust. NMF was third, with 0.39 and an interval from 0.28 to 0.52, and the intervals of the first five models overlapped. The near-perfect agreement of NMF across seeds therefore reflects its almost fixed starting point. When the works themselves changed, every model agreed with its original grouping at a mean ARI of only 0.27 to 0.45. On this corpus, the model that counts words was as good as the ones based on meaning, in line with Lamirel et al. (2026), with BERTopic close behind and ahead on the two checks. The next question was whether the text itself mattered.

### 4.3 Does the text change the map

NMF won on every input, with 20 topics on the Portuguese abstracts and 15 on the introduction and conclusion. Over the 244 works, the English abstracts ranked first, with a mean rank of 1.50, where lower is better, against 2.00 for the introduction and conclusion and 2.50 for the Portuguese abstracts. On the 238 works that have every input, the introduction and conclusion came first instead, by a small margin (1.58 against 1.75, and 2.67 for the Portuguese version). They led on diversity, silhouette and rating, and were the best input for four of the seven models run on every text. Their chosen settings were fragile, though. Adding the complete PDF of a single work moved NMF on this input from 30 to 15 topics, and BERTopic with k-means from 25 to 8. The full texts may therefore give slightly better topics where they exist, which partly agrees with Syed and Spruit (2017). The final model stayed on the English abstracts, which cover every work and feed the OpenAlex classifier.

The source text changed the borders of the topics more than the seed did. With the English setting and seed, NMF agreed with itself on the Portuguese abstracts at an ARI of 0.52, where 1 means the same grouping, and on the introduction and conclusion at 0.47, against 0.996 between its own runs. The Portuguese and full-text maps agreed with the final one at an AMI of 0.56, about as much as another model on the same input. Word counts cannot mix an English abstract with a Portuguese body, since one concept would become two different words, but a multilingual encoder can. In a single k-means run per setting, without intervals, the combined vectors scored better than the abstract vectors alone on every measure tested, all of them higher when better. The silhouette in SPECTER2 rose from 0.044 to 0.070, the agreement with supervisors from 0.29 to 0.35, the agreement with OpenAlex topics from 0.302 to 0.327, and the stability across seeds from 0.39 to 0.53. Joining the full text in vector space is therefore promising for a map based on meaning. The next step was to name and check the topics of the chosen map.

### 4.4 Labels, validation and facets

Table 4 lists the ten research lines by size, with the short form of the second version of their labels and the results of the two validation steps. The lines are recognizable areas of nanoscience, from drug carriers tested in animals and topical nanocapsules to carbon nanotubes, graphene simulations, water treatment and liposomes.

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

In the expert reading, 203 of the 244 works (83%) fit the theme of their topic. The most mixed topic gathers carbon nanotubes with six works on nanotechnology and society and a few others, and bioinformatics shares a line with cancer studies. The first labels, written from three titles, were too narrow or wrong. Only 2 of 10 fit their topic and 3 missed it. For example, the line of Amazonian fruit extracts against inflammation was called a treatment of neuropsychiatric disease. With up to 15 titles, 6 labels fit, 4 fit in part and none missed, at the cost of some detail, since the açaí extracts are no longer named. This judgment is not blind, because the same reader wrote the prompt of the second version after its reading.

The reassignment test does not depend on that reader. Given only the ten labels, the two models assigned 68% to 70% of the works to the same line as NMF, with a kappa of 0.65 to 0.66, where 1 is perfect and 0 chance. The first labels reached 64% to 68%. Gemma 4, which did not write the labels, did as well as Qwen3-14B, so the result is not only a model recognizing its own words, although the two models agreed with each other (kappa 0.75 to 0.76) more than with NMF. The lines the reader found mixed tended to be reassigned worst (Spearman 0.60, where 1 would mean the same order, p = 0.07, not significant with ten lines), and the carbon nanotube line was lowest at 0.42. The labels therefore carry most of what separates the topics, in line with scientometric studies of labels written by models (Kozlowski et al., 2026; Murray et al., 2026), but they still need people who know the program.

Fig. 5a shows where the lines lie in relation to each other. Each dot is a thesis or dissertation, placed so that similar abstracts lie close together. The topics whose average abstracts are most alike were grouped into areas, and three appear. Nanoformulations for health gather lines 1, 2, 6, 8 and 9, with 129 works on drug carriers, topical nanocapsules, essential oils, plant extracts against disease and liposomes. Nanomaterials and their uses gather lines 3, 4, 5 and 7, with 102 works on carbon nanotubes, water treatment, graphene and composites for medicine and radiation. Cancer bioinformatics, line 10 with 13 works, stands apart. The program therefore shows a pharmaceutical side and a materials side, with a small group working on data.

**Fig. 5** Map of the 244 works by the meaning of their English abstracts. Each dot is a work and works with similar abstracts lie close together, the axes having no units. a) Colored by the three areas that group the ten research lines, with the number of each line from Table 4 at its center. b) The same map colored by the OpenAlex field of each work's main topic, with the areas outlined

![Document map](../images/fig08_document_map.png)

The expert reading also showed why some lines mix. They group works by a nanosystem, such as liposomes, by an application, such as water treatment, or by a method, such as simulation or animal studies. The facets keep these axes apart. Both models gave a valid answer for every work. They agreed on the nanosystem with a kappa of 0.85 and on the application with 0.73, out of a perfect 1, and less on whether a work involved data analysis. A check of 30 random works by title, by the same model reader, found the nanosystem plausible in all 30 and the application right in 25, wrong in 1 and not decidable in 4. The facets agreed more with the topics on the nanosystem (AMI 0.44, higher meaning closer) than on the application (0.32), so the lines are closer to research groups working with one kind of nanostructure. Fig. 6 shows how the share of each period changed for the classes that moved most.

**Fig. 6** Share of the works of each period by main nanosystem (a) and main application (b), as read from each record by Qwen3-14B. Colored lines are the classes that changed most, labeled with their works in the three periods, and gray lines are the other classes

![Facets by period](../images/fig11_facet_slopes.png)

From the first period to the last, the program moved away from carbon nanotubes, with 19 works from 2008 to 2014 and then 3 and 1. It moved toward nanoemulsions (0, 12 and 13 works), lipid carriers (5, 14 and 17) and composite biomaterials (2, 9 and 18), while polymeric nanocapsules fell in the last period (22, 24 and 13). It also moved from studying materials for their own properties (18, 4 and 0 works) toward uses such as water treatment (4, 6 and 12). With 76 to 84 works per period, a change of a few works is within chance, so this reading rests on the large moves. The facets tell the history of the program in terms its members use, which leads to the question of where these subjects stand in world research.

### 4.5 The program in OpenAlex

The classifier answered the first part of RQ4. Run locally, it used 8.3 GB of the graphics card, classified the whole corpus in 81 seconds and gave the same main topic as the online service for 235 of the 244 works (96%). The median probability of the chosen topic was 0.91, out of 1. The local model read exactly the text sent online, and cutting the abstracts to the length accepted online changed none of the 244 main topics. The 9 differences therefore come from the 8-bit numbers or from how the service is set up. This agreement shows that the free route reproduces the paid one, not that the answer is correct. A program absent from the database can therefore be placed in the global classification at no cost. Its theses fell into 92 OpenAlex topics, 45 subfields and 17 fields. OpenAlex has no field of nanoscience, so the program appears spread over Materials Science (52 works), Pharmacology, Toxicology and Pharmaceutics (45), Medicine (33) and Engineering (31), among others.

Fig. 5b colors the same map by OpenAlex field. The two large areas lean to different disciplines, but neither belongs to one. The health area has 42 of its 129 works in Pharmacology, Toxicology and Pharmaceutics, 24 in Medicine, 20 in Agricultural and Biological Sciences and 18 in Materials Science, over 11 fields in all. The materials area has 33 of its 102 works in Materials Science, 26 in Engineering and 14 in Environmental Science, over 13 fields. Within the lines, some sit in one place. The topical nanocapsules have 22 of their 33 works in Pharmacology, Toxicology and Pharmaceutics, and 58% of them share one OpenAlex topic. The water treatment line has 13 of its 25 works in Environmental Science and 7 in Energy. Other lines spread widely, such as the animal studies, over Medicine (12), Pharmacology (11), Biochemistry (8) and Materials Science (7). Even the line with the clearest match shares its works among 10 OpenAlex topics.

The agreement between the two classifications was low to moderate. The AMI between NMF and the OpenAlex topics was 0.32, where 1 would mean the same grouping, and from 0.22 to 0.37 for the other models, so no local map reproduces the global one. Part of this agreement may come from the coherence reference, sampled from the same global topics. The local lines are not a coarser copy of the global categories. They cut across them, as Suominen and Toivanen (2016) found for topic models and classifications made by people, and Xie and Waltman (2025) for text and citation clusters, which is expected in an interdisciplinary field. The footprint of each line in OpenAlex then allowed its change over time to be compared with publications worldwide.

### 4.6 Does the program follow the world

Fig. 7 compares, for each line, the change of its share among the program's works from the first to the last period with the change of its footprint in OpenAlex, worldwide and in Brazil.

**Fig. 7** Change of the share of each research line from the first period, 2008 to 2014, to the last, 2021 to 2026, in the program, in the world and in Brazil, as the base 2 logarithm of the ratio of shares, where 1 means the share doubled, 0 no change and -1 halved. Half a work is added to each local count, so the top line, from 0 to 14 works, gets a finite but large value of 4.8

![Trends against the world and Brazil](../images/fig04_trends.png)

Across the ten lines, the Spearman correlation between the local and the worldwide changes was 0.49 (p = 0.15), where 1 would mean the same order. Seven of the ten lines moved in the same direction as their footprint. With ten points, this is no evidence that the program followed world publications, and no evidence against it either. Brazilian publications followed the world closely, with a correlation of 0.83 (p = 0.003), which is partly expected since Brazilian articles are included in the world counts. Some lines made their own moves. The line of nanostructured formulations for disease treatment, mostly plant extracts against inflammation, grew from 0 to 14 works while its footprint grew modestly (0.68 on the log scale, where 1 means the share doubled). The topical nanocapsules fell from 16 to 6 works while their footprint grew (0.82). Carbon nanotubes, with 20 of the 76 works of the first period and 5 in the last, were the only line where both the program and the world fell strongly.

The supervisors matched these moves better. Suppose every main supervisor had kept the topic mix of all their works. Their arrival and departure alone would then have produced changes that agree closely with the observed ones (Spearman 0.94, close to the maximum of 1, p < 0.001). This result needs a careful reading. Of the 22 supervisors active in the first period and the 15 active in the last, only 7 were active in both. For a supervisor present in one period only, the expected change equals the observed one by construction. The test is therefore a decomposition, not an independent prediction. It shows that the change came mostly from turnover, and much less from supervisors who stayed and changed their subjects. It says nothing about why people arrived or left. The supervisor agreement was also one of the ranking criteria, so the chosen map was partly selected to follow supervisors. Finally, the counts per line and period are small, often under ten works, so Fig. 7 shows directions and not exact rates. The last step put every view on one scale.

### 4.7 All groupings on one scale

Fig. 8 gives the AMI of every other grouping with the final map of ten lines, over the works both cover. An AMI of 0 means the two groupings share no more than chance, and 1 that they are identical. The full matrix of 17 groupings, with every pair, is available as supplementary material with the data.

**Fig. 8** Agreement of every other grouping of the works with the final map of ten research lines, measured by adjusted mutual information. The shaded bands mark the range of the other topic models and of OpenAlex and the main supervisor

![All groupings on one scale](../images/fig09_agreement_bars.png)

Four readings stand out. First, the other topic models agree with the final map at 0.52 to 0.69, whatever the model, language or text, and at 0.47 to 0.71 with each other in the full matrix. All of them find the program's structure, with different borders. The reassignment by labels comes as close to NMF as another topic model, while k-means on the abstract vectors alone reaches 0.46. Second, the OpenAlex topic agrees with the final map about as much as the main supervisor does, about a third, below the topic models. Its coarser levels agree even less, 0.29 for the subfield and 0.27 for the field. The facets agree with OpenAlex no more (0.29 to 0.31), since OpenAlex sorts by discipline and not by nanosystem. Third, the people network and the research line recorded in the repository agree with almost nothing except the main supervisor. Committee members sit on the committees of many groups, and the recorded line carries almost no information about the subject. Fourth, the combined vectors of abstract and full text stand closest to BERTopic with outliers reassigned. The disagreement between views is itself a finding. Each line of the program combines a kind of nanostructure, a use and a method, while the global classification sorts the same works by discipline. A useful description needs both views.

### 4.8 Limitations

The study covers a single program, so its conclusions on models apply to collections of a few hundred works. The quality of the topics was judged by automatic measures and by language models, and the expert reader was also a model, so no judgment by people entered the study. Qwen3-14B wrote the TopicGPT topics, rated every model, wrote the labels and extracted the facets, so these signals are not independent. The facet lists were defined by this study. The number of topics was chosen inside the noise of coherence, and the ranking rules were revised once after a first round. The coherence that favored NMF was measured on its own texts, and the full-text check and the combined vectors use the same encoder as the embedding models. The supervisor agreement served both as a ranking criterion and as an explanation of change, and the OpenAlex topics shaped the coherence reference. OpenAlex categories are themselves the output of a classifier trained on answers written by a language model, so they serve as a reference and not as the truth. The trends rest on small counts, match each line to OpenAlex topics only approximately, and compare years of defense with years of publication. Finally, the OpenAlex service is paid beyond a small daily allowance. This work used a single key and waited for the daily reset when needed, and every step can be repeated for free with the local classifier, which matched the service for 96% of the works.

## 5 Conclusions

This paper studied the 244 dissertations and theses of the Nanosciences program of Universidade Franciscana, defended from 2008 to 2026, with topic modeling, language models and the OpenAlex classifier. Several methods were compared on the abstracts and on sections of the full texts, and a ranking rule chose a classic method that counts words, applied to the English abstracts. It found ten research lines that form three areas, nanoformulations for health, nanomaterials and their uses, and cancer bioinformatics, with almost the same map on every run. Newer methods based on meaning came close, and the method in which a language model writes the topics came last. Using the Portuguese abstracts or the full texts moved some works between groups but kept the same subjects. Language models running locally named the lines, and a test showed that the names alone were enough to assign about two thirds of the works to their line. They also described each work by its nanomaterial and application. From the first years to the most recent ones, these descriptions showed a move from carbon nanotubes and the study of material properties toward lipid carriers, nanoemulsions, composite biomaterials and water treatment. A free local copy of the OpenAlex classifier gave the same result as the online service for almost every work. It spread the program over 92 topics in 17 fields that cut across the local lines, and agreed with them about as much as the supervisors did. Over time, the program did not clearly follow world publications on the matching topics, and its changes matched the arrival and departure of supervisors.

The general objective was achieved, and so were the specific ones. The review placed the study among classic, embedding and language model approaches. Three texts were prepared from the abstracts and the full texts, one model was chosen from 753 runs scored by the same code, and the effect of the text was measured. The topics were named, checked and complemented by facets, the works were placed in OpenAlex at no cost, and their changes were compared with world and Brazilian publications and with the supervisors.

Three points support these results. Every model received the same texts and was scored by the same code, the independent checks did not change the choice, and the errors found in a review were corrected before everything was run again. Every number can also be traced in the public repository. The study also showed that automatic measures can prefer coarse maps and that labels written by models can be wrong, so the final word still belongs to people. Topic modeling describes the program in its own terms, while OpenAlex places it in the global classification of research, and the two views complement each other.

Future work will improve the validation and apply the pipeline to other programs. First, the professors and students of the program will repeat the two validation steps on the lines, labels and facets, so that people and models can be compared, and will choose between the maps of ten and 15 topics. Second, the same pipeline will run on the other programs of the university and on other libraries of the national catalog. It will combine the data gathering process of the companion study, NMF on the English abstracts with BERTopic as a check, labels and facets by local language models, and the OpenAlex classifier, run locally or with a single key to its online service. Third, the map will be built on the combined vectors of abstract and full text and offered to each program in a modern interactive interface, where its members can explore the lines, facets and trends and correct the names.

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
