# Section by section

Target template: Disciplinarum Scientia, Série Naturais e Tecnológicas (UFN). Single column, A4, Times New Roman 12, captions 10 pt above the figure, "Source" below, headings numbered in capitals (1 INTRODUCTION, 2.1 SUBSECTION IN CAPITALS). The Word template is `paper/Template - Disciplinarium Scientia.docx` in the pipeline repo.

## Title page

- English title and Portuguese title in capitals, saying what was done and on what ("A DATA GATHERING AND CLEANING PROCESS FOR … WITH … AS A CASE STUDY").
- Authors with footnotes (course, e-mail, ORCID) **only in the final version**. The submission is anonymous: no author line.
- ABSTRACT, Keywords, RESUMO, Palavras-chave (rules in SKILL.md sections 5 and 6).

## 1 Introduction

1. Context, narrowing down: the field, the institution, the system it uses, who maintains it (cited).
2. What the object looks like today, in plain words, and what it could offer when taken together ("Read one at a time… Taken together, however, …").
3. The discovery: what was tried, what was found, why it had to be fixed first.
4. What this work presents, with the graphical abstract as Figure 1 and its results in plain words.
5. "The general objective of this work was …" and "The specific objectives were i) … vii)". The first one is usually the review of concepts and related works.
6. How the text is organized, one sentence per section.

## 2 Theoretical background

- Opens with a paragraph that lists the concepts in the order the data meets them.
- Subsections build on each other, and each ends with a bridge sentence.
- Definitions are cited. Equations are numbered and every symbol is explained.
- Related works: one paragraph each, saying what they did and how this work differs, then a closing synthesis that leads into the methods.

## 3 Methodology (not "Materials and methods": no laboratory materials)

- How the research was carried out (bibliographic review, stages, version control).
- Tools with versions, hardware, what the system reads from and writes to, and where the code is hosted (address omitted while the review is blind).
- UML diagrams, simple first, each introduced and its notation explained.
- Case study: why this case, and what was run on it versus on the whole data.
- Evaluation measures listed i), ii), …, with numbered equations.

## 4 Results and discussion

- Opens with "results in the order of the pipeline".
- One subsection per stage, each ending with what the next stage receives.
- Decisions are justified with data (sensitivity, independent checks), and the checks are reported honestly (precision and recall, confidence).
- An exploratory part that describes what the clean data shows and what it offers for the next work.
- Limitations as the last subsection, including the snapshot date.

## 5 Conclusions

1. Overview in achieved numbers ("This paper presented …").
2. Objectives met.
3. Why the result is reliable and what it showed.
4. Future work i), ii), iii).

No "Data and code availability" block: the template does not ask for it. The repository is mentioned in the Methodology.

## Model sentences from Luiz

- "In the context of academic research, dissertations and theses should be recorded in a digital library."
- "O objetivo geral desta pesquisa foi … Como objetivos específicos, assumiram-se: …"
- "Para auxiliar na compreensão da pesquisa, o texto foi dividido em …"
- "Neste trabalho, foram explorados … A implementação do módulo proposto envolveu … Os resultados apresentados na Tabela 1 indicam … Com o objetivo de aprimorar os resultados, recomenda-se para trabalhos futuros: i) …"
