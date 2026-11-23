import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import umap
from matplotlib.patches import Polygon
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial import ConvexHull

import figure_style
from figure_style import FULL_WIDTH, GRID, INK, INK_SECONDARY, MODEL_COLORS, panel_label, save_figure
from model_runs import read_final_run, read_runs, topic_names
from utils import get_logger, read_jsonl

logger = get_logger("paper_figures")

AREA_COLORS = ["#2a78d6", "#eb6834", "#1baf7a"]
OTHER_COLOR = "#c9c8c3"
SEED = 0
TOPICS_PATH = "external/openalex-topic-classification/v2/data/topics/topics.json"


def load_map_data():
    runs = read_runs()
    final, final_run = read_final_run(runs)
    names = topic_names(final, final_run)
    corpus = read_jsonl("data/corpus_en.jsonl")
    ids = [record["id"] for record in corpus]
    topic_by_id = dict(zip(final_run["ids"], final_run["labels"]))
    topics = np.array([topic_by_id[work_id] for work_id in ids])
    vectors = np.load("data/embeddings_bge_m3_en.npy")
    vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
    # Field of each work's main topic, mapped through the classifier's topic list as in notebook 06b
    with open(TOPICS_PATH, encoding="utf-8") as file:
        field_of_topic = {}
        for topic in json.load(file):
            field_of_topic[topic["id"]] = topic["field"]["display_name"]
    field_by_id = {}
    for record in read_jsonl("data/openalex_api_tags.jsonl"):
        topic_id = record["response"]["primary_topic"]["id"].rstrip("/").split("/")[-1]
        field_by_id[record["id"]] = field_of_topic[topic_id]
    fields = [field_by_id[work_id] for work_id in ids]
    return ids, topics, names, vectors, fields


def topic_areas(topics, vectors, n_areas):
    # Group the topics by the cosine distance between their mean abstract vectors
    centers = []
    for topic in range(topics.max() + 1):
        center = vectors[topics == topic].mean(axis=0)
        centers.append(center / np.linalg.norm(center))
    tree = linkage(np.array(centers), method="average", metric="cosine")
    area_of_topic = fcluster(tree, n_areas, criterion="maxclust") - 1
    return area_of_topic


def core_hull(points, share):
    # Hull of the points closest to the median, so a few far works do not stretch the outline
    center = np.median(points, axis=0)
    distances = np.linalg.norm(points - center, axis=1)
    kept = points[distances <= np.quantile(distances, share)]
    hull = ConvexHull(kept)
    corners = kept[hull.vertices]
    # Push the outline a little outward from its center
    middle = corners.mean(axis=0)
    return middle + (corners - middle) * 1.12


def draw_outlines(ax, coords, areas, colors, filled):
    for area in range(areas.max() + 1):
        corners = core_hull(coords[areas == area], 0.85)
        if filled:
            ax.add_patch(Polygon(corners, closed=True, facecolor=colors[area], alpha=0.08, edgecolor="none"))
        ax.add_patch(Polygon(corners, closed=True, facecolor="none", edgecolor=colors[area],
                             linewidth=1.2 if filled else 0.9, linestyle="-" if filled else "--",
                             joinstyle="round"))


def document_map():
    ids, topics, names, vectors, fields = load_map_data()
    area_of_topic = topic_areas(topics, vectors, 3)
    areas = area_of_topic[topics]
    logger.info(f"Areas per topic: {dict(enumerate(area_of_topic.tolist()))}")
    reducer = umap.UMAP(n_neighbors=15, min_dist=0.3, metric="cosine", random_state=SEED)
    coords = reducer.fit_transform(vectors)

    # Order the areas by their number of works, so colors follow a fixed order
    order = pd.Series(areas).value_counts().index.tolist()
    rank = {area: position for position, area in enumerate(order)}
    areas = np.array([rank[area] for area in areas])
    area_of_topic = np.array([rank[area] for area in area_of_topic])
    # Number the lines as in Table 4 of the paper: by works, ties by the higher NMF index
    sizes = pd.DataFrame({"topic": range(topics.max() + 1), "works": np.bincount(topics)})
    sizes = sizes.sort_values(["works", "topic"], ascending=[False, False])
    number_of_topic = {}
    for position, topic in enumerate(sizes["topic"]):
        number_of_topic[topic] = position + 1

    fig, axes = plt.subplots(1, 2, figsize=(FULL_WIDTH, 3.4))
    ax = axes[0]
    for area in range(3):
        mask = areas == area
        ax.scatter(coords[mask, 0], coords[mask, 1], s=9, color=AREA_COLORS[area], edgecolor="white",
                   linewidth=0.3, zorder=2)
    draw_outlines(ax, coords, areas, AREA_COLORS, True)
    for topic in range(topics.max() + 1):
        x, y = np.median(coords[topics == topic], axis=0)
        ax.text(x, y, str(number_of_topic[topic]), ha="center", va="center", fontsize=8, fontweight="bold", color=INK,
                zorder=4, bbox={"boxstyle": "circle,pad=0.18", "facecolor": "white",
                                "edgecolor": AREA_COLORS[area_of_topic[topic]], "linewidth": 0.9})
    panel_label(ax, "a")

    ax = axes[1]
    top_fields = pd.Series(fields).value_counts().index[:3].tolist()
    field_colors = {"Materials Science": "#6250d6", "Pharmacology, Toxicology and Pharmaceutics": "#eda100",
                    "Medicine": "#e87ba4"}
    field_names = {"Materials Science": "Materials Science",
                   "Pharmacology, Toxicology and Pharmaceutics": "Pharmacology",
                   "Medicine": "Medicine"}
    mask = np.array([field not in top_fields for field in fields])
    ax.scatter(coords[mask, 0], coords[mask, 1], s=6, color="#dcdbd6", edgecolor="none",
               zorder=1, label="14 other fields")
    for field in top_fields:
        mask = np.array([value == field for value in fields])
        ax.scatter(coords[mask, 0], coords[mask, 1], s=9, color=field_colors[field], edgecolor="white",
                   linewidth=0.3, zorder=3, label=field_names[field])
    draw_outlines(ax, coords, areas, AREA_COLORS, False)
    for area in range(3):
        corners = core_hull(coords[areas == area], 0.85)
        # Name above the outline, except the materials area, whose top touches the cancer area
        if area == 1:
            point = corners[np.argmin(corners[:, 1])]
            ax.text(point[0], point[1] - 0.25, AREA_SHORT[area], ha="center", va="top", fontsize=8.5,
                    color=INK, fontweight="bold")
        else:
            point = corners[np.argmax(corners[:, 1])]
            ax.text(point[0], point[1] + 0.25, AREA_SHORT[area], ha="center", va="bottom", fontsize=8.5,
                    color=INK, fontweight="bold")
    panel_label(ax, "b")
    handles, labels = ax.get_legend_handles_labels()
    order = [1, 2, 3, 0]
    ax.legend([handles[i] for i in order], [labels[i] for i in order], loc="upper center",
              bbox_to_anchor=(0.5, -0.02), ncol=2, handletextpad=0.2, markerscale=1.6, fontsize=8.5)

    area_names = area_labels(area_of_topic, number_of_topic)
    axes[0].legend(handles=[plt.Line2D([], [], marker="o", linestyle="", color=AREA_COLORS[area], markersize=5)
                            for area in range(3)],
                   labels=area_names, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=1,
                   handletextpad=0.2, fontsize=8.5)
    for ax in axes:
        ax.set_xticks([])
        ax.set_yticks([])
        ax.grid(False)
        ax.set_aspect("equal", adjustable="box")
        for side in ("left", "bottom"):
            ax.spines[side].set_visible(False)
    fig.tight_layout(w_pad=1.0)
    save_figure(fig, "fig08_document_map")
    plt.close(fig)

    table = pd.DataFrame({"nmf_topic": range(topics.max() + 1),
                          "line": [number_of_topic[topic] for topic in range(topics.max() + 1)],
                          "area": area_of_topic + 1,
                          "label": [names[topic] for topic in range(topics.max() + 1)],
                          "works": [int((topics == topic).sum()) for topic in range(topics.max() + 1)]})
    table = table.sort_values("line")
    table.to_csv("data/topic_areas.csv", index=False)
    crossing = pd.crosstab(pd.Series(areas + 1, name="area"), pd.Series(fields, name="field"))
    crossing.to_csv("data/areas_by_field.csv")
    logger.info(f"Topic areas:\n{table.to_string(index=False)}")
    return table, crossing


def area_labels(area_of_topic, number_of_topic):
    # The names come from reading the labels of the lines inside each area (logged table)
    names = []
    for area in range(3):
        members = sorted(number_of_topic[topic] for topic in range(len(area_of_topic)) if area_of_topic[topic] == area)
        word = "lines" if len(members) > 1 else "line"
        names.append(f"{AREA_TITLES[area]} ({word} {', '.join(str(member) for member in members)})")
    return names


AREA_SHORT = ["Health", "Materials", "Cancer"]
AREA_TITLES = ["Nanoformulations for health", "Nanomaterials and their uses", "Bioinformatics of cancer"]

AMI_GROUPS = [
    ("Other topic models", "#2a78d6", [
        ("NMF K=15, English", "NMF, 15 topics instead of 10"),
        ("NMF K=20, Portuguese", "NMF, Portuguese abstracts"),
        ("NMF K=15, intro + conclusion", "NMF, introduction and conclusion"),
        ("k-means K=10, abstract + full text", "Meaning vectors, abstract and full text"),
        ("BERTopic HDBSCAN+outliers, English", "BERTopic, density clusters"),
        ("BERTopic k-means K=12, English", "BERTopic, k-means"),
    ]),
    ("Language model", "#eb6834", [
        ("LLM labels (v2) reassignment", "Works sorted by the topic labels"),
        ("LLM facet: nanosystem", "Main nanosystem"),
        ("LLM facet: application", "Main application"),
    ]),
    ("OpenAlex", "#6250d6", [
        ("OpenAlex topic", "Topic (92 used)"),
        ("OpenAlex subfield", "Subfield (45)"),
        ("OpenAlex field", "Field (17)"),
    ]),
    ("Program records", "#52514e", [
        ("Main supervisor", "Main supervisor"),
        ("People network communities", "Shared committee members"),
        ("Repository research line", "Repository research line field"),
    ]),
]


def agreement_bars():
    matrix = pd.read_csv("data/synthesis_ami.csv", index_col=0)
    with_final = matrix.iloc[:, 0]
    rows = []
    for group, color, members in AMI_GROUPS:
        for key, label in members:
            rows.append((group, color, label, with_final[key]))
    fig, ax = plt.subplots(figsize=(FULL_WIDTH, 4.3))
    y = 0
    positions, labels = [], []
    group_starts = []
    previous = None
    for group, color, label, value in rows:
        if group != previous:
            if previous is not None:
                y += 0.9
            group_starts.append((group, y, color))
            previous = group
        ax.barh(y, value, height=0.62, color=color, zorder=2)
        ax.text(value + 0.01, y, f"{value:.2f}", va="center", fontsize=8.5, color=INK_SECONDARY)
        positions.append(y)
        labels.append(label)
        y += 1
    ax.set_yticks(positions, labels)
    ax.invert_yaxis()
    for group, start, color in group_starts:
        ax.text(-0.02, start - 0.85, group, transform=ax.get_yaxis_transform(), ha="right", va="center",
                fontsize=9, fontweight="bold", color=color)
    ax.axvspan(0.5, 0.7, color="#eaf2fc", zorder=0)
    ax.axvspan(0.27, 0.33, color="#f1effb", zorder=0)
    ax.set_ylim(y + 0.5, -1.6)
    ax.text(0.6, y - 0.1, "other topic models", ha="center", va="center", fontsize=8.5, color=INK_SECONDARY)
    ax.text(0.30, y - 0.1, "OpenAlex and supervisor", ha="center", va="center", fontsize=8.5,
            color=INK_SECONDARY)
    ax.set_xlim(0, 0.8)
    ax.set_xlabel("Agreement with the final map of ten lines (0 = none beyond chance, 1 = identical)")
    ax.grid(axis="x", visible=False)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    save_figure(fig, "fig09_agreement_bars")
    plt.close(fig)


MODEL_NAMES = {"LDA": "LDA", "NMF": "NMF", "BERTopic k-means": "BERTopic k-means",
               "FASTopic": "FASTopic", "BERTopic HDBSCAN": "BERTopic HDBSCAN",
               "BERTopic HDBSCAN+outliers": "BERTopic HDBSCAN,\noutliers reassigned", "Top2Vec": "Top2Vec",
               "TopicGPT": "TopicGPT"}
LABEL_POSITIONS = {"LDA": (0.035, 0.22), "NMF": (-0.06, 1.0), "BERTopic k-means": (-0.085, 0.87),
                   "FASTopic": (-0.17, 0.2), "BERTopic HDBSCAN": (0.085, 0.27),
                   "BERTopic HDBSCAN+outliers": (-0.12, 0.56), "TopicGPT": (-0.1, 0.43)}
TOP2VEC_X = -0.195


def model_choice():
    chosen = pd.read_csv("data/chosen_settings_v2.csv")
    chosen = chosen[chosen["input"] == "en"]
    fig, ax = plt.subplots(figsize=(FULL_WIDTH * 0.66, 3.4))
    ax.axvspan(0.05, 0.16, ymin=0.8 / 1.1, ymax=1, color="#fdeee8", zorder=0)
    ax.text(0.155, 0.84, "coherent\nand stable", ha="right", va="center", fontsize=8, color=INK_SECONDARY,
            linespacing=1.0)
    for _, row in chosen.iterrows():
        model = row["model"]
        x = row["npmi"]
        size = 80 if model in ("NMF", "TopicGPT") else 40
        if model == "Top2Vec":
            # Far to the left; drawn at the edge with its value so the others can spread out
            x = TOP2VEC_X
            ax.annotate(f"Top2Vec\n(coherence {row['npmi']:.2f})", (x, row["stability"]), xytext=(8, 0),
                        textcoords="offset points", fontsize=8.5, va="center", color=INK)
            ax.annotate("", (x - 0.012, row["stability"]), xytext=(x, row["stability"]),
                        arrowprops={"arrowstyle": "-|>", "color": MODEL_COLORS[model], "linewidth": 1.0})
        ax.scatter(x, row["stability"], s=size, color=MODEL_COLORS[model], marker=figure_style.MODEL_MARKERS[model],
                   edgecolor="white", linewidth=0.6, zorder=3)
        if model == "Top2Vec":
            continue
        label_x, label_y = LABEL_POSITIONS[model]
        ax.annotate(MODEL_NAMES[model], (x, row["stability"]), xytext=(label_x, label_y), fontsize=8.5,
                    va="center", ha="left", color=INK, fontweight="bold" if model == "NMF" else "normal",
                    arrowprops={"arrowstyle": "-", "color": INK_SECONDARY, "linewidth": 0.6,
                                "shrinkA": 1, "shrinkB": 4})
    ax.set_xlabel("Coherence of the topic words (NPMI)\nbetter to the right")
    ax.set_ylabel("Same map on a new run (ARI)\nbetter to the top")
    ax.set_xlim(-0.21, 0.16)
    ax.set_ylim(0, 1.1)
    ax.grid(axis="both", color=GRID)
    fig.tight_layout()
    save_figure(fig, "fig10_model_choice")
    plt.close(fig)


FACET_HIGHLIGHT = {
    "nanosystem": {"carbon nanotubes": "#2a78d6", "polymeric nanocapsules or nanoparticles": "#6250d6",
                   "lipid nanocarriers (liposomes, solid lipid nanoparticles, nanostructured lipid carriers)": "#eb6834", "nanoemulsions": "#eda100",
                   "nanocomposites, films and biomaterials": "#1baf7a"},
    "application": {"fundamental properties": "#184f95", "drug delivery and therapy": "#a8336a",
                    "environment and water treatment": "#008300"},
}
FACET_SHORT = {"carbon nanotubes": "Carbon nanotubes",
               "polymeric nanocapsules or nanoparticles": "Polymeric nanocapsules",
               "lipid nanocarriers (liposomes, solid lipid nanoparticles, nanostructured lipid carriers)": "Lipid nanocarriers", "nanoemulsions": "Nanoemulsions",
               "nanocomposites, films and biomaterials": "Composites and biomaterials",
               "fundamental properties": "Properties of materials",
               "drug delivery and therapy": "Drug delivery and therapy",
               "environment and water treatment": "Environment and water"}


def facet_slopes():
    trends = pd.read_csv("data/facet_trends.csv")
    periods = ["2008-2014", "2015-2020", "2021-2026"]
    fig, axes = plt.subplots(1, 2, figsize=(FULL_WIDTH, 3.2), gridspec_kw={"wspace": 1.3})
    titles = {"nanosystem": "Main nanosystem", "application": "Main application"}
    for ax, facet, letter in zip(axes, ["nanosystem", "application"], ["a", "b"]):
        rows = trends[trends["facet"] == facet]
        highlight = FACET_HIGHLIGHT[facet]
        for _, row in rows.iterrows():
            shares = [100 * row[f"share_{period}"] for period in periods]
            if row["value"] in highlight:
                continue
            ax.plot(range(3), shares, color=OTHER_COLOR, linewidth=1.0, zorder=1)
        label_points = []
        for _, row in rows.iterrows():
            if row["value"] not in highlight:
                continue
            shares = [100 * row[f"share_{period}"] for period in periods]
            counts = [int(row[f"works_{period}"]) for period in periods]
            color = highlight[row["value"]]
            ax.plot(range(3), shares, color=color, linewidth=2.0, marker="o", markersize=4, zorder=3)
            label_points.append([shares[2], FACET_SHORT[row["value"]], color, counts, shares[2]])
        spread_labels(label_points, 4.2 if facet == "nanosystem" else 5.0)
        for position, label, color, counts, end in label_points:
            ax.plot([2, 2.22], [end, position], color=color, linewidth=1.0, clip_on=False)
            ax.text(2.26, position, f"{label}\n{counts[0]} → {counts[1]} → {counts[2]} works", va="center",
                    fontsize=8, color=INK, linespacing=1.0, clip_on=False)
        ax.set_xticks(range(3), ["2008 to\n2014\n(76 works)", "2015 to\n2020\n(84)", "2021 to\n2026\n(82)"])
        ax.set_xlim(-0.15, 2.15)
        ax.set_ylim(-1, 38)
        ax.set_title(f"{letter}   {titles[facet]}", loc="left", fontsize=10, fontweight="bold")
    axes[0].set_ylabel("Share of the works of the period (%)")
    fig.subplots_adjust(left=0.08, right=0.78)
    save_figure(fig, "fig11_facet_slopes")
    plt.close(fig)


def spread_labels(points, gap):
    # Move end labels apart so they do not overlap, pushing each close pair both ways
    points.sort(key=label_position)
    for _ in range(100):
        for index in range(1, len(points)):
            missing = gap - (points[index][0] - points[index - 1][0])
            if missing > 0:
                points[index][0] += missing / 2
                points[index - 1][0] -= missing / 2
        points[0][0] = max(points[0][0], 0.5)


def label_position(point):
    return point[0]


if __name__ == "__main__":
    document_map()
    agreement_bars()
    model_choice()
    facet_slopes()
