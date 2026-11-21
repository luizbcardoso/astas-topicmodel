# 02 Corpus

Notebook `02_corpus.ipynb`, rules in `preprocess.py`. Input: `data/astas.duckdb` (table `paper`, collection '280'). Outputs: `data/corpus_en.jsonl` (English abstracts, main input), `data/corpus_pt.jsonl` (Portuguese abstracts), one line per work, and `data/preprocess_<language>.pkl` (spelling map and two-word pairs, reused by the reference corpora of notebook 05a). The full-text input is built by notebook 02b. Run: 2026-11-18.

## What was done

1. The 244 works were read from the database (read-only), ordered by defense date and handle.
2. Year and period come from the defense date: 2008 to 2014 (76 works, master's only), 2015 to 2020 (84 works, 27 theses), 2021 to 2026 (82 works, 37 theses). The 2 undated works stay in the corpus and are left out only of the time plots.
3. The main supervisor is the first name in 'supervisors'.
4. The modeling text is the abstract with whitespace normalized, nothing else changed.
5. For the bag-of-words models and the coherence measures, each abstract became a list of tokens:
   - spaCy lemmas, lowercase, alphabetic, at least 3 letters, not stopwords; only nouns, proper nouns and adjectives;
   - two lists removed: academic words and generic adjectives (below);
   - one spelling per word (below);
   - lemma pairs joined with gensim Phrases (at least 5 occurrences, score threshold 10), e.g. 'zeta_potential'.

## Why the English abstract

All 244 works have one (243 in Portuguese); titles exist only in Portuguese (1 English title); keywords are too sparse (about 80% used by one work). One language avoids the split of one concept into two topics seen in the qualification run of April 2026 ('nanopartícula' and 'nanoparticle'), and English is the language of the OpenAlex classifier and the embedding models.

Not taken: Portuguese as main input (one missing, weaker lemmas and embeddings); both languages with a multilingual model (the split problem); machine translation of titles (a model whose errors would mix with the topic models'). The Portuguese abstracts became a second input (below).

## Word lists removed

Academic words: study, result, work, use, method, methodology, analysis, objective, aim, purpose, research, thesis, dissertation, chapter, paper, data, approach, context, conclusion, finding, hypothesis, evaluation, present, development.

Generic adjectives: high, low, different, possible, significant, new, great, good, important, main, various, several, able, better, best, relevant, large, small, same, other, certain, general, specific, total, higher, lower.

Before removal, 'study' was in 179 of the 244 abstracts, 'result' in 162, 'work' and 'use' in 114, 'high' in 123. Frequent domain words ('treatment', 'cell', 'drug', 'nanoparticle') stay; the vectorizers of stage 03 drop words in more than half of the works.

## One spelling per word

spaCy leaves some domain plurals untouched when it tags them as proper nouns ('nanoparticles', 'carbon nanotubes') and cuts the final 's' of some Latin names ('phosphoru'). When a word and the same word without its final 's' both occur, both take the more frequent spelling: 57 words, 115 occurrences (0.4% of the tokens) in the first runs, e.g. cells to cell, liposomes to liposome, cnts to cnt, phosphoru to phosphorus. The rule favors frequency, not correctness: a few species names keep the short form ('albican', 'faecali') and one pair is a false match ('mas' became 'mass'), both too small to change a topic. A domain lemmatizer (scispaCy) was not added for 115 occurrences.

**Guard added on 2026-11-20** (after a code review). The rule mutilated Latin and other names ('species' to 'specie', 'albicans' to 'albican', 'elegans' to 'elegan', 'aureus' to 'aureu', 'mas' to 'mass'). A pair is now left alone when the longer form has an ending that is rarely a plural in 's' ('preprocess.py', 'NOT_PLURAL_ENDINGS'): in English 'us', 'is', 'ss', 'ans', 'ens' and 'cies'; in Portuguese 'us', 'ss', 'ans' and 'ens' ('is' and 'cies' are left out there because 'polifenóis' and 'espécies' are real plurals). Counted by the rerun of 2026-11-20 (the old map is reproduced exactly by the rule without the guard):

| Corpus | Old rule | New rule | Pairs no longer unified |
|---|---|---|---|
| English abstracts | 57 words, 115 occurrences | 50 words, 90 occurrences | 7: albicans/albican, elegans/elegan, faecalis/faecali, mas/mass, phosphoru/phosphorus, species/specie, tran/trans |
| Portuguese abstracts | 81 words, 172 occurrences | 80 words, 171 occurrences | 1: aureus/aureu |
| Introduction and conclusion | | 301 words, 912 occurrences | |

No pair was added. Acronym plurals stay unified (cnts to cnt, mnps to mnp, ntcs to ntc), and so do 'dyes', 'maps' and the Portuguese 'espécies'. The one correct unification lost is 'phosphoru' to 'phosphorus' (a lemmatizer error, 'phosphoru' now stays as it is). A list of exceptions was rejected as harder to defend than a rule on endings.

## Two-word terms

278 pairs were joined (after the spelling rule, so 'carbon_nanotube' counts 61). Most frequent: zeta_potential (77), cell_viability (67), carbon_nanotube (61), antimicrobial_activity (52), anti_inflammatory (51), free_form (48), essential_oil (48), graphene_oxide (48), antioxidant_activity (44), polydispersity_index (44), oxidative_stress (41), safety_profile (39).

## Portuguese abstracts (added 2026-11-18)

Luiz asked whether the language changes the topics. The 243 Portuguese abstracts form a second input with the same rules, spaCy 'pt_core_news_sm', and Portuguese lists of academic words (estudo, resultado, trabalho, objetivo, pesquisa, tese, dissertação, figura, tabela...) and generic adjectives (alto, baixo, diferente, novo, grande...). The rules moved to `preprocess.py` so all inputs and the reference corpora are treated alike; the English tokens were checked to be identical before and after the move.

## Overview of the corpora

Word counts follow the pipeline paper, so both papers report the same numbers (Table 4 there): totals and distinct words count letter sequences (accents included), the median per abstract splits on spaces.

| Measure | English | Portuguese |
|---|---|---|
| Works | 244 (180 dissertations, 64 theses) | 243 |
| Words (letter sequences) | 86,831 | 91,591 |
| Median words per abstract | 342 (113 to 821) | 366 |
| Distinct words | 6,997 | 8,591 |
| Lemmas kept | 34,402 | 32,906 |
| Spellings unified (occurrences) | 50 (90) | 80 (171) |
| Two-word terms | 278 | 254 |
| Tokens after preprocessing | 31,388 | 29,997 |
| Distinct tokens | 4,819 | 4,974 |
| Distinct tokens in at least 2 works | 2,453 | 2,494 |

The median English abstract grew from 297.5 words (2008 to 2014) to 339 (2015 to 2020) and 388 (2021 to 2026).

The Portuguese model is weaker on domain words: 'zeta' becomes 'zeto' ('potencial_zeto') and adjectives go to the masculine ('atividade_antimicrobiano'). The tokens stay consistent, since a word always gets the same lemma, but read worse in topic lists. A larger Portuguese model was not tried.

## Environment

- Date: 2026-11-18; rerun with the spelling guard on 2026-11-20 (overview table updated)
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; duckdb 2.0.0; pandas 3.1.1; spacy 3.8.18 with en_core_web_sm 3.8.0 and pt_core_news_sm 3.8.0; gensim 4.4.0
