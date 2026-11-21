import re
from collections import Counter

import spacy
from gensim.models.phrases import Phrases

KEEP_POS = {"NOUN", "PROPN", "ADJ"}
SPACY_MODELS = {"en": "en_core_web_sm", "pt": "pt_core_news_sm"}

# Words about writing a thesis rather than about its subject
ACADEMIC_WORDS = {
    "en": {
        "study", "result", "work", "use", "method", "methodology", "analysis",
        "objective", "aim", "purpose", "research", "thesis", "dissertation",
        "chapter", "paper", "data", "approach", "context", "conclusion",
        "finding", "hypothesis", "evaluation", "present", "development",
    },
    "pt": {
        "estudo", "resultado", "trabalho", "uso", "utilização", "método", "metodologia",
        "análise", "objetivo", "propósito", "pesquisa", "tese", "dissertação",
        "capítulo", "artigo", "dado", "abordagem", "contexto", "conclusão",
        "hipótese", "avaliação", "presente", "desenvolvimento", "autor", "figura",
        "tabela", "parte", "forma", "tipo", "caso", "etapa", "programa", "pós-graduação",
    },
}
GENERIC_ADJECTIVES = {
    "en": {
        "high", "low", "different", "possible", "significant", "new", "great",
        "good", "important", "main", "various", "several", "able", "better",
        "best", "relevant", "large", "small", "same", "other", "certain",
        "general", "specific", "total", "higher", "lower",
    },
    "pt": {
        "alto", "baixo", "diferente", "possível", "significativo", "novo", "grande",
        "bom", "importante", "principal", "vário", "diverso", "capaz", "melhor",
        "relevante", "pequeno", "mesmo", "outro", "certo", "geral", "específico",
        "total", "maior", "menor", "primeiro", "segundo", "último",
    },
}


def load_nlp(language):
    return spacy.load(SPACY_MODELS[language], disable=["ner", "parser"])


def lemmas_of(doc, language):
    lemmas = []
    for token in doc:
        lemma = token.lemma_.lower()
        if not token.is_alpha or token.is_stop or token.pos_ not in KEEP_POS:
            continue
        if len(lemma) < 3 or lemma in ACADEMIC_WORDS[language] or lemma in GENERIC_ADJECTIVES[language]:
            continue
        lemmas.append(lemma)
    return lemmas


# A word with one of these endings is usually not a plural in 's' ('albicans', 'aureus', 'species', 'mass')
NOT_PLURAL_ENDINGS = {
    "en": ("us", "is", "ss", "ans", "ens", "cies"),
    "pt": ("us", "ss", "ans", "ens"),
}


def spelling_map(lemma_lists, language):
    lemma_counts = Counter()
    for lemmas in lemma_lists:
        lemma_counts.update(lemmas)

    spelling = {}
    for word in lemma_counts:
        shorter = word[:-1]
        if not word.endswith("s") or shorter not in lemma_counts:
            continue
        if word.endswith(NOT_PLURAL_ENDINGS[language]):
            continue
        if lemma_counts[word] > lemma_counts[shorter]:
            spelling[shorter] = word
        else:
            spelling[word] = shorter
    changed = sum(lemma_counts[word] for word in spelling)
    return spelling, changed


def apply_spelling(lemma_lists, spelling):
    unified = []
    for lemmas in lemma_lists:
        unified.append([spelling.get(lemma, lemma) for lemma in lemmas])
    return unified


def lemmatize(texts, language, nlp=None):
    if nlp is None:
        nlp = load_nlp(language)
    lemma_lists = []
    for doc in nlp.pipe(texts, batch_size=16):
        lemma_lists.append(lemmas_of(doc, language))
    return lemma_lists


def finish_tokens(lemma_lists, spelling, phrases):
    return [phrases[lemmas] for lemmas in apply_spelling(lemma_lists, spelling)]


# A reference corpus passes the spelling map and the two-word pairs of the modeled corpus,
# so its tokens are written the same way as the topic words
def tokenize(texts, language, nlp=None, spelling=None, phrases=None):
    lemma_lists = lemmatize(texts, language, nlp)
    changed = None
    if spelling is None:
        spelling, changed = spelling_map(lemma_lists, language)
    lemma_lists = apply_spelling(lemma_lists, spelling)
    if phrases is None:
        phrases = Phrases(lemma_lists, min_count=5, threshold=10)
    token_lists = [phrases[lemmas] for lemmas in lemma_lists]
    report = {
        "lemmas": sum(len(lemmas) for lemmas in lemma_lists),
        "spellings_unified": len(spelling),
        "occurrences_unified": changed,
    }
    return token_lists, spelling, phrases, report


def two_word_terms(token_lists):
    counts = Counter()
    for tokens in token_lists:
        for token in tokens:
            if "_" in token:
                counts[token] += 1
    return counts


def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()
