---
name: academic-writing
description: Luiz's academic writing style for papers and reports (Disciplinarum Scientia, TCC style, ABNT). Use whenever writing or revising any paper, abstract, resumo, methodology text or report meant for publication, in this repo or a new one (e.g. the topic modeling paper). Paper-agnostic; the review loop lives in the paper-review skill.
---

# Academic writing, Luiz's style

These rules come from Luiz's published paper (Cardoso et al., 2026, Disciplinarum Scientia, doi.org/10.37779/nt.v27i3.5745) and from his corrections on the first pipeline paper. They apply to every paper. Facts about a specific paper (numbers, sources) never go in this skill.

Supporting files:
- `structure.md`: what each section contains and how it opens and closes, with model sentences.
- `references-abnt.md`: ABNT NBR 6023:2025 and NBR 10520:2023, and how to find and verify references.
- `scripts/check_prose.py PAPER.md`: mechanical checks (repeated words, colons, dashes, abstract length and parentheses, figure order, uncited references). Run it before every hand-over.

## 1. The paper tells a story

- **Context first, then narrow down.** Abstract, resumo and introduction open with the setting, then the institution, then the system, then the gap. Model: "In the context of academic research, dissertations and theses should be recorded in a digital library. The Universidade Franciscana (UFN) keeps … in …, built with …". Never open with a persona, a student's point of view or a sweeping claim.
- **When Luiz gives a model sentence, follow it closely.** Do not pad it with explanations ("the federal agency that evaluates…") or extra citations at the first line.
- **Discovery narrative.** Results read as what happened: we downloaded, the counts matched, we read the records and found a problem, we checked whether the source has it too, so it had to be fixed before the planned use.
- **Each part hooks the next.** Every paragraph, subsection and section ends with a bridge sentence to what follows. Nothing is introduced and then forgotten.
- **Introduction, results and conclusion each tell the whole story.** Many readers read only those three.
- **Standalone.** The paper never depends on a larger work (thesis, series). Later uses appear only as motivation or future work.
- **Cut side findings** that do not serve the story, even if interesting.

## 2. Plain, natural prose

- **Grandma test** for introduction and conclusion: no jargon, every acronym explained, few numbers in the introduction.
- **No colons and no dashes** (em or en) in sentences. Ranges are written "from 2008 to 2014". References, equations and code are exempt.
- **Say what a thing does** instead of naming jargon ("data gathering and cleaning process", not "ETL"). Tool names belong in Materials and methods.
- **Vary the wording.** No content word four or more times in one paragraph; use synonyms (repository, website, entries, it) or rephrase. Keep a word only when it is the subject and a synonym would blur the meaning.
- **Bland, evidence-level terms.** Avoid specialist words the reader may not know (e.g. "embargo"); describe what the data shows ("the record marks the file as restricted").
- **Pronouns.** Use they/them for people whose pronouns are unknown.
- **One font only.** No monospace (backticks) for commands, fields, file names or examples, in the text, tables or diagrams that are not pictures. Write them in the body font between single quotes: 'ListRecords', 'Rech , Virginia'. `scripts/check_prose.py` flags backticks.

- **Red flags of robotic text.** Rewrite on sight:
  - Fancy or archaic verbs and connectors: 'draws', 'delves', 'unveils', 'sheds light', 'leverages', 'harnesses', 'underscores', 'thus' at the start of a clause. Prefer 'shows', 'describes', 'uses', 'therefore', or no connector.
  - Inflated nouns and adjectives: 'landscape', 'tapestry', 'realm', 'pivotal', 'crucial', 'robust', 'seamless', 'comprehensive', 'novel'.
  - Metaphors for a measurement: 'put the theses back in place'. Say what was measured ('given only the names, the models assigned most theses to the same line').
  - Changes with no start or end: 'a move toward X'. Give from what, to what and between which periods.
  - Triplets for rhythm ('A, B and C') when only one item matters, and 'not only … but also'.
  - Hyphenated jargon compounds ('word-count', 'meaning-based', 'language-model') in prose for a general reader.
  - Claims that compare with something the paper did not measure, or measured only roughly. Name what was compared ('worldwide publications on the matching OpenAlex topics', not 'world trends').

- **Depth where it matters, plain where most people read.** Introduction, abstract and conclusion are short, plain and flowing, with few numbers and no method jargon. Methods and results may go into the weeds (settings, measures, values), but each paragraph still opens with a plain sentence saying what it shows and why it matters, and closes with a bridge.
- **One idea per sentence.** Split sentences with more than two commas of asides; put the subject and verb early; avoid long noun stacks ('the full-text section rules input').
- **Keywords are plain terms a reader would search**, not method names ('Text mining', not 'Non-negative matrix factorization'), and repeat no word or concept of the title.

## 3. Every claim is backed

- **No unbacked affirmative claims.** A general statement ("every university…", "one of the most used…", "the most varied history") needs a reference or this work's own data. Otherwise hedge to what was observed ("the deposit dates show…", "which suggests…") or cut it.
- **Every citation must support its sentence.** Do not cite documentation for something it does not say.
- **Claims at the strength of the evidence.** "Still labeled as restricted", not "still closed", when only the label was checked. "Its decisions agreed with", not "confirmed", for indirect checks.
- **Neutral toward the source.** The source is not "bad" or "full of errors"; it serves its own purpose (one page per work) and needs care when used as a whole. Say "inconsistencies", "deposited twice", "come from the deposits", never "the problem is in the library itself", "a poorer copy" or "a filing error of the repository". Frame what the work adds as analysis the source does not present, not as fixing its failures.
- **Every measure says which way is better.** Each time a score is given (coherence, kappa, AMI, rank, correlation, log ratio…), say in plain words whether higher or lower is better, or what 0 and 1 mean ("0.65, where 1 is perfect and 0 chance"). Do the same in table captions (a "Better" column or a note), figure captions and axis labels ("higher is better", "← fell · grew →"), so a reader who does not know the measure can still read the plot.
- **Every number is checked** against the docs and data of the repo. Same quantity, same unit everywhere (records vs works).
- **The text matches the figure as it is now.** After changing a plot, remove sentences about details it no longer shows.

## 4. Figures, tables and equations

- **Introduce before showing.** Each figure, table, listing and equation is announced and explained in the text before it appears ("Figure 5 shows…"). Captions above, the source below.
- **Every source line has a year** (ABNT "Fonte: Construção dos autores (2026)"): "Source: the authors (2026)." for our own work; "Source: adapted from Author (year)." when taken from another paper, which must be in the references; "Source: Institution (year)." for a screenshot or page of a website, with that page in the references. `scripts/check_prose.py` counts source lines without a year.
- **Tables synthesize.** About 5 to 8 rows and 2 to 4 columns. The text must read well without them.
- **Figures for print.** Single column, 16 cm wide, text at least 9 pt, few legend entries, no explanations inside the plot. **The font in every plot and diagram matches the body font of the template** (Times New Roman for Disciplinarum Scientia; change it in the figure code if the template changes), and a picture never carries a title: the caption does that job. Open every PNG with vision before handing over. The coding rules for producing them are in the pipeline-coding skill.
- **UML as real diagrams** with proper notation (stick-figure actors, ovals and boundary; class boxes with multiplicities; start, decision and final nodes), drawn in code, at most about 8 cm tall. Simple diagrams first (use case, domain model), then process (activity). Explain the notation in one sentence.
- **Graphical abstract** as Figure 1 in the introduction, with the case-study results in plain words.
- **Exploratory data before a model.** Describe the corpus first (documents, words, distinct words, per group or language), as topic modeling papers do.
- **After moving or cutting a figure or table**, renumber and check every cross-reference.

## 5. Submission rules

- **Anonymous (blind) submission.** No author line, affiliations or acknowledgments in the submitted version; nothing that identifies the authors ("the first author", "our previous paper", the repository address). Authors are added only in the final version after acceptance.
- **Only what the template asks for.** No extra sections such as "Data and code availability" unless the template or the journal requires them. Where the code lives is one sentence in the Methodology, with the tools (e.g. "hosted on GitHub, address omitted for the blind review").

## 6. Abstract, resumo and keywords

- One paragraph each, at most 250 words, same content in English and Portuguese.
- No parentheses, acronyms, tool names, formulas, citations or figures. Spell names out ("Universidade Franciscana").
- Order: context, institution, gap found, what was built, where it ran, main numbers, what the result allows.
- Each validation result is said in a sentence a reader can follow (what was compared, with what, and what it showed), and each number connects to the sentence before it. Include what the analysis revealed, not only the cleaning.
- Limits come from the journal's author guidelines ("Diretrizes para Autores" / "Normas"), not only the template; read both. Disciplinarum Scientia NT: abstract at most 250 words (no character limit), with objective, method, results and conclusion; title at most two lines in each language; article at most 15 pages including figures and tables (20 for a review).
- Keywords: 3 to 5, short (one or two words) and specific to the work, comma-separated, in alphabetical order in each language, ending with a period.
- **The abstract tells what was found, in plain words.** No method jargon or hyphenated compounds ('word-count', 'meaning-based', 'language-model'); explain a method in a short clause if needed ('topic models, which group texts that share words or meaning'). Give what each approach found, how the views relate and the change over time, with few numbers, then the takeaway and future work.
- The abstract states the objective explicitly ("The objective of this work was to build …").
- Every acronym is spelled out at its first use in the body, with the acronym in parentheses (PDF, UML, HTTP, CNPq, SQL), even when it seems common.

## 6b. Fitting the page limit

Check the page count in the Word render (the journal's tool), not LibreOffice, which runs about one page longer. Cut in this order, keeping the story intact: i) sentences that repeat a number or idea already given (introduction anticipating results, conclusion restating objectives one by one), ii) theory that the results do not use, condensing subsections, iii) figures whose numbers the text already states, iv) small tables that read well as a sentence, v) screenshots shrunk to 60 to 70% width. Move a figure after the next paragraph when it leaves a blank gap at the bottom of a page. Leave some slack on the last page for the author footnotes of the final version. No keyword may repeat a word of the title, checked in both languages (e.g. "dados" in a Portuguese title rules out "Qualidade de dados").
- Title: general enough to make an impression on someone outside the field, says what the work is ("An automated pipeline from … to …: exploring …"), never criticizes the source or the institution, and promises only what the paper delivers.

## 7. Objectives and conclusion

- The introduction states "The general objective of this work was …", then "The specific objectives were i) …, ii) …". Each specific objective must map to a section where it is done.
- **The conclusion is text only.** No figure, table, diagram or equation in the conclusions; future work is described in plain sentences, short and to the point ("Future work will improve on the … and apply … to …", then first, second, third).
- The conclusion opens with an overview stated in achieved numbers: "This paper presented a … that …", then how many items, from when, snapshot date, what came out and how it contrasts with what the source showed. No author wishes and no repeated reasons.
- Then "the general objective was achieved, and so were the specific ones", briefly closing each one. Then why the result is reliable, then future work as i), ii), iii).

## 8. Before handing over

1. Run `scripts/check_prose.py` on the draft and fix what it reports.
2. Re-read introduction, results and conclusion alone: do they each tell the whole story?
3. Check every reference against `references-abnt.md`.
4. Open every figure with vision.
5. For a full review, use the paper-review skill (examining committee).
6. When Luiz gives new general feedback, add it here and to memory.
