import json
import math
from collections import Counter
from itertools import combinations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch
from gensim.corpora import Dictionary
from gensim.models.coherencemodel import CoherenceModel
from sentence_transformers import SentenceTransformer, models
from sklearn.metrics import adjusted_mutual_info_score, adjusted_rand_score, silhouette_score

import sys
sys.path.insert(0, ".")
from figure_style import FULL_WIDTH, INK, INK_SECONDARY, MODEL_COLORS, MODEL_MARKERS, MODEL_ORDER, GRID
from topic_words import ctfidf_top_words

OUT = "report/"
works = [json.loads(line) for line in open("data/corpus_en.jsonl")]
tokens = [work["tokens"] for work in works]
runs = [json.loads(line) for line in open("data/runs_old_en.jsonl")]
for seed in [0, 1]:
    details = json.load(open(f"data/topicgpt_seed{seed}.json"))
    labels = details["labels"]
    words = ctfidf_top_words([" ".join(t) for t in tokens], labels, 25)
    runs.append({"model": "TopicGPT", "setting": "qwen3:14b", "seed": seed, "labels": labels,
                 "topics": {str(k): v for k, v in words.items()}, "outliers": labels.count(-1)})

# OpenAlex primary topic of each work (local classifier, same text the API received)
topic_info = {t["id"]: t for t in json.load(open("external/openalex-topic-classification/v2/data/topics/topics.json"))}
local = {}
for line in open("data/openalex_local_tags.jsonl"):
    row = json.loads(line)
    if row["variant"] == "api_text":
        local[row["id"]] = row["top"][0][0]
openalex_subfield = [topic_info[local[w["id"]]]["subfield"]["display_name"] for w in works]
openalex_field = [topic_info[local[w["id"]]]["field"]["display_name"] for w in works]

# Coherence: internal (244 abstracts) and external (18,400 OpenAlex abstracts)
reference = [json.loads(line) for line in open("data/reference_en.jsonl")]
distinct = sorted({tuple(w[:10]) for run in runs for w in run["topics"].values()})


def scores(token_lists):
    dictionary = Dictionary(token_lists)
    kept = [t for t in distinct if sum(word in dictionary.token2id for word in t) >= 3]
    clean = [[word for word in t if word in dictionary.token2id] for t in kept]
    values = CoherenceModel(topics=clean, texts=token_lists, dictionary=dictionary, coherence="c_npmi", topn=10, processes=1).get_coherence_per_topic()
    return dict(zip(kept, values))


internal = scores(tokens)
external = scores(reference)

transformer = models.Transformer("allenai/specter2_base", max_seq_length=512)
pooling = models.Pooling(transformer.get_word_embedding_dimension(), pooling_mode="cls")
specter = SentenceTransformer(modules=[transformer, pooling], device="cuda")
vectors = specter.encode([w["text"] for w in works], batch_size=8, normalize_embeddings=True, show_progress_bar=False)
np.save("data/embeddings_specter2_en.npy", vectors)

rows = []
for run in runs:
    labels = run["labels"]
    assigned = [i for i, label in enumerate(labels) if label != -1]
    sizes = Counter(labels[i] for i in assigned)
    entropy = -sum(s / len(assigned) * math.log(s / len(assigned)) for s in sizes.values())
    words = [w for t in run["topics"].values() for w in t[:25]]
    lab = [labels[i] for i in assigned]
    rows.append({
        "model": run["model"], "setting": run["setting"], "seed": run["seed"],
        "topics": len(run["topics"]), "effective_topics": math.exp(entropy),
        "coverage": len(assigned) / 244,
        "npmi": np.nanmean([internal.get(tuple(t[:10]), np.nan) for t in run["topics"].values()]),
        "npmi_external": np.nanmean([external.get(tuple(t[:10]), np.nan) for t in run["topics"].values()]),
        "diversity": len(set(words)) / len(words),
        "silhouette": silhouette_score(vectors[assigned], lab, metric="cosine") if len(set(lab)) > 1 else np.nan,
        "ami_openalex_subfield": adjusted_mutual_info_score([openalex_subfield[i] for i in assigned], lab),
        "ami_supervisor": adjusted_mutual_info_score([works[i]["supervisor"] or "?" for i in assigned], lab),
    })
scores_df = pd.DataFrame(rows)
stability = []
for (model, setting), group in pd.DataFrame(runs).groupby(["model", "setting"]):
    pairs = [adjusted_rand_score(a, b) for a, b in combinations(group["labels"], 2)]
    stability.append({"model": model, "setting": setting, "stability": np.mean(pairs)})
settings = scores_df.groupby(["model", "setting"]).mean(numeric_only=True).reset_index().merge(pd.DataFrame(stability))

chosen = []
for model in MODEL_ORDER:
    candidates = settings[settings["model"] == model]
    diverse = candidates[candidates["diversity"] >= 0.7]
    best = diverse.sort_values("npmi", ascending=False).iloc[0] if len(diverse) else candidates.sort_values("diversity").iloc[-1]
    chosen.append(best)
chosen = pd.DataFrame(chosen).drop(columns="seed")
chosen.round(3).to_csv(OUT + "chosen_en_preliminary.csv", index=False)
print(chosen.round(3).to_string())

# Figure 1: the pipeline
fig, ax = plt.subplots(figsize=(FULL_WIDTH, 1.9))
ax.set_xlim(0, 10); ax.set_ylim(0, 2); ax.axis("off")
boxes = [
    "244 works\n(Artigo 1\ndatabase)",
    "3 inputs\nEN abstract\nPT abstract\nintro+conclusion",
    "6 models\nLDA, NMF\nBERTopic\nTop2Vec, FASTopic\nTopicGPT",
    "same metrics\ncoherence\ndiversity\ncoverage, stability\nLLM rating",
    "best model\nvs OpenAlex\nsame works\nand over time",
]
width = 1.75
for number, text in enumerate(boxes):
    x = 0.05 + number * 2.0
    ax.add_patch(FancyBboxPatch((x, 0.15), width, 1.7, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#eef4fc", ec="#2a78d6", lw=1))
    ax.text(x + width / 2, 1.0, text, ha="center", va="center", fontsize=8, color=INK, linespacing=1.3)
    if number < len(boxes) - 1:
        ax.annotate("", xy=(x + 2.0, 1.0), xytext=(x + width + 0.02, 1.0), arrowprops=dict(arrowstyle="-|>", color=INK_SECONDARY, lw=1))
fig.savefig(OUT + "r1_pipeline.png", dpi=200, bbox_inches="tight")

# Figure 2: chosen setting of each model on the main measures
panels = [("npmi_external", "Coherence (NPMI, 18k global abstracts)"), ("diversity", "Topic diversity"),
          ("coverage", "Works with a topic"), ("stability", "Same topics with another seed (ARI)")]
fig, axes = plt.subplots(2, 2, figsize=(FULL_WIDTH, 4.6), layout="constrained", sharey=True)
order = [m for m in MODEL_ORDER if m in set(chosen["model"])]
for ax, (column, label) in zip(axes.flat, panels):
    ax.grid(axis="x", visible=True); ax.grid(axis="y", visible=False)
    for position, model in enumerate(order):
        value = chosen.set_index("model").loc[model, column]
        ax.plot([0 if column != "npmi_external" else min(chosen[column].min(), 0), value], [position, position], color=GRID, lw=2, zorder=1)
        ax.scatter(value, position, s=45, color=MODEL_COLORS[model], marker=MODEL_MARKERS[model], edgecolor="white", zorder=2)
    ax.set_yticks(range(len(order)), [f"{m} ({chosen.set_index('model').loc[m, 'topics']:.0f})" for m in order])
    ax.invert_yaxis(); ax.set_xlabel(label)
fig.savefig(OUT + "r2_models.png", dpi=200, bbox_inches="tight")

# Figure 3: OpenAlex fields of the 244 works
fields = Counter(openalex_field).most_common()
top = fields[:8] + [("Other fields", sum(c for _, c in fields[8:]))]
fig, ax = plt.subplots(figsize=(FULL_WIDTH, 2.8), layout="constrained")
ax.grid(axis="x", visible=True); ax.grid(axis="y", visible=False)
names = [n for n, _ in top][::-1]; counts = [c for _, c in top][::-1]
ax.barh(names, counts, color="#2a78d6", height=0.6)
for y, c in enumerate(counts):
    ax.text(c + 0.8, y, str(c), va="center", fontsize=9, color=INK_SECONDARY)
ax.set_xlabel("Works (of 244) by OpenAlex field of their primary topic")
fig.savefig(OUT + "r3_openalex_fields.png", dpi=200, bbox_inches="tight")
print("fields", fields)
