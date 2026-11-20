import numpy as np
from bertopic.vectorizers import ClassTfidfTransformer
from scipy.sparse import csr_matrix
from sklearn.feature_extraction.text import CountVectorizer

MIN_DOC_COUNT = 2
MAX_DOC_SHARE = 0.5


def make_count_vectorizer():
    return CountVectorizer(tokenizer=str.split, token_pattern=None, lowercase=False,
                           min_df=MIN_DOC_COUNT, max_df=MAX_DOC_SHARE)


def ctfidf_top_words(token_texts, labels, n_words):
    vectorizer = make_count_vectorizer()
    counts = vectorizer.fit_transform(token_texts)
    vocabulary = vectorizer.get_feature_names_out()

    groups = sorted(set(labels) - {-1})
    group_counts = []
    for group in groups:
        members = [index for index, label in enumerate(labels) if label == group]
        group_counts.append(np.asarray(counts[members].sum(axis=0)).ravel())

    weights = ClassTfidfTransformer().fit_transform(csr_matrix(np.vstack(group_counts))).toarray()

    topics = {}
    for row, group in enumerate(groups):
        best = np.argsort(weights[row])[::-1][:n_words]
        topics[group] = [str(vocabulary[index]) for index in best]
    return topics
