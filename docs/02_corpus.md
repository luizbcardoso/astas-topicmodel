# 02 Corpus

Notebook: `02_corpus.ipynb`, rules in `preprocess.py`. Input: `data/astas.duckdb` (table `paper`, collection '280'). Outputs: `data/corpus_en.jsonl` (English abstracts, main input) and `data/corpus_pt.jsonl` (Portuguese abstracts), one line per work, and `data/preprocess_en.pkl` / `data/preprocess_pt.pkl` (spelling map and two-word pairs, reused by the reference corpora). The full-text input is built by notebook 02b (`docs/02b_fulltext.md`). Run: 2026-11-18; the Portuguese corpus and the module were added the same evening.

## What was done

1. The 244 works of the Nanosciences program were read from the database in read-only mode, ordered by defense date and handle.
2. Year and period were taken from the defense date. Periods: 2008 to 2014 (76 works, master's only), 2015 to 2020 (84 works, 27 theses), 2021 to 2026 (82 works, 37 theses). The 2 works without a defense date stay in the corpus and are left out only of the time plots.
3. The main supervisor is the first name in 'supervisors'.
4. The modeling text is the English abstract, with whitespace normalized and nothing else changed.
5. For the bag-of-words models and the coherence metrics, each abstract became a list of tokens:
   - spaCy 'en_core_web_sm' lemmas, lowercase, alphabetic, at least 3 letters, not English stopwords;
   - only nouns, proper nouns and adjectives;
   - two lists removed, academic words and generic adjectives (below);
   - one spelling per word: when a word and the same word without its final 's' both occur, both take the more frequent spelling (below);
   - pairs of lemmas that often appear together were joined with gensim Phrases (at least 5 occurrences, score threshold 10), e.g. 'zeta_potential'.

## Why the English abstract

All 244 works have one, against 243 in Portuguese; titles exist only in Portuguese (1 English title); keywords are too sparse (about 80% used by one work, pipeline paper). One language avoids the split of the same concept into two topics seen in the qualification run of April 2026 ('nanopartícula' and 'nanoparticle'). It is also the language of the OpenAlex classifier's training data and of the embedding models.

Alternatives not taken: Portuguese abstracts (one missing, fewer resources for lemmas and embeddings); both languages with a multilingual model (the split problem); machine translation of titles (adds a model whose errors would be hard to separate from the topic models'). The Portuguese abstracts stay available for a later check.

## Word lists removed

Academic words: study, result, work, use, method, methodology, analysis, objective, aim, purpose, research, thesis, dissertation, chapter, paper, data, approach, context, conclusion, finding, hypothesis, evaluation, present, development.

Generic adjectives: high, low, different, possible, significant, new, great, good, important, main, various, several, able, better, best, relevant, large, small, same, other, certain, general, specific, total, higher, lower.

Before removal, 'study' appeared in 179 of the 244 abstracts, 'result' in 162, 'work' and 'use' in 114, 'high' in 123. The lists only cover words about the writing; domain words that are frequent ('treatment', 'cell', 'drug', 'nanoparticle') stay, and the vectorizers of the next stage remove words that appear in more than half of the works.

## One spelling per word

spaCy leaves some domain plurals untouched when it tags them as proper nouns ('nanoparticles' beside 'nanoparticle', 'carbon nanotubes' beside 'carbon nanotube') and cuts the final 's' of some Latin names ('phosphorus' became 'phosphoru'). The rule above unified 57 words, 115 occurrences (0.4% of the tokens), e.g. cells to cell, liposomes to liposome, cnts to cnt, phosphoru to phosphorus. It favors frequency, not correctness, so a few species names keep the shortened form ('albican', 'faecali'), and one pair is a false match ('mas', an abbreviation, became 'mass'); both effects are too small to change a topic. A domain lemmatizer such as scispaCy was not added for 115 occurrences.

## Two-word terms

278 pairs were joined (after the spelling rule, so 'carbon_nanotube' counts 61). The most frequent: zeta_potential (77 occurrences), cell_viability (67), carbon_nanotube (61), antimicrobial_activity (52), anti_inflammatory (51), free_form (48), essential_oil (48), graphene_oxide (48), antioxidant_activity (44), polydispersity_index (44), oxidative_stress (41), safety_profile (39).

## Overview of the corpus

Word counts follow the pipeline paper so both papers report the same numbers: totals and distinct words count sequences of letters (accents included), and the median per abstract splits on spaces.

| Measure | Value |
|---|---|
| Works | 244 (180 dissertations, 64 theses) |
| Words in the abstracts | 86,831 |
| Median words per abstract | 342 (from 113 to 821) |
| Distinct words | 6,997 |
| Tokens after preprocessing | 31,381 |
| Distinct tokens | 4,812 |
| Distinct tokens in at least 2 works | 2,449 |

The median abstract grew from 297.5 words (2008 to 2014) to 339 (2015 to 2020) and 388 (2021 to 2026).

## Portuguese abstracts (added 2026-11-18)

Luiz asked whether the language changes the topics. The 243 works with a Portuguese abstract form a second input, processed by the same rules with spaCy 'pt_core_news_sm' and Portuguese lists of academic words (estudo, resultado, trabalho, objetivo, pesquisa, tese, dissertação, figura, tabela...) and generic adjectives (alto, baixo, diferente, novo, grande...). The rules moved to `preprocess.py` so both languages, the full texts and the reference corpora are treated alike; the English tokens were checked to be identical before and after the move.

| Measure | English | Portuguese |
|---|---|---|
| Works | 244 | 243 |
| Words (letter sequences) | 86,831 | 91,591 |
| Median words per abstract | 342 | 366 |
| Distinct words | 6,997 | 8,591 |
| Lemmas kept | 34,402 | 32,906 |
| Spellings unified (occurrences) | 57 (115) | 81 (172) |
| Two-word terms | 278 | 254 |
| Tokens after preprocessing | 31,381 | 29,997 |
| Distinct tokens in at least 2 works | 2,449 | 2,494 |

Both columns of words reproduce Table 4 of the pipeline paper. The Portuguese model is weaker on domain words: it lemmatizes 'zeta' to 'zeto' (so 'potencial_zeto') and puts adjectives in the masculine ('atividade_antimicrobiano'). The tokens stay consistent, since the same word always gets the same lemma, but they read worse in topic lists. A larger Portuguese model was not tried.

## Environment

- Date: 2026-11-18
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; duckdb 2.0.0; pandas 3.1.1; spacy 3.8.18 with en_core_web_sm 3.8.0 and pt_core_news_sm 3.8.0; gensim 4.4.0
