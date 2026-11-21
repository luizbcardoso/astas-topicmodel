from pathlib import Path

import matplotlib.pyplot as plt

IMAGES_DIR = Path("images")
FULL_WIDTH = 6.3

SURFACE = "#ffffff"
INK = "#0b0b0b"
INK_SECONDARY = "#52514e"
GRID = "#e6e5e0"

# Fixed order of the categorical palette, checked with the dataviz validator (light mode)
MODEL_ORDER = ["LDA", "NMF", "BERTopic k-means", "FASTopic", "BERTopic HDBSCAN", "BERTopic HDBSCAN+outliers", "Top2Vec", "TopicGPT"]
MODEL_COLORS = {
    "LDA": "#2a78d6",
    "NMF": "#eb6834",
    "BERTopic k-means": "#1baf7a",
    "FASTopic": "#eda100",
    "BERTopic HDBSCAN": "#e87ba4",
    "BERTopic HDBSCAN+outliers": "#a8336a",
    "Top2Vec": "#008300",
    "TopicGPT": "#6250d6",
}
MODEL_MARKERS = {
    "LDA": "o",
    "NMF": "s",
    "BERTopic k-means": "^",
    "FASTopic": "D",
    "BERTopic HDBSCAN": "v",
    "BERTopic HDBSCAN+outliers": "<",
    "Top2Vec": "P",
    "TopicGPT": "*",
}

plt.rcParams.update({
    "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
    "mathtext.fontset": "custom",
    "mathtext.rm": "Arial",
    "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold",
    "font.size": 10,
    "axes.labelsize": 10,
    "axes.titlesize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "legend.handlelength": 1.6,
    "legend.columnspacing": 1.4,
    "axes.edgecolor": INK_SECONDARY,
    "axes.linewidth": 0.6,
    "axes.labelcolor": INK,
    "xtick.color": INK_SECONDARY,
    "ytick.color": INK_SECONDARY,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "axes.axisbelow": True,
    "grid.color": GRID,
    "grid.linewidth": 0.6,
    "lines.linewidth": 1.5,
    "lines.markersize": 5,
    "legend.frameon": False,
    "svg.fonttype": "none",
})


def panel_label(ax, letter):
    ax.set_title(letter, loc="left", fontweight="bold", fontsize=10)


def save_figure(fig, name):
    IMAGES_DIR.mkdir(exist_ok=True)
    for extension in ("svg", "png"):
        fig.savefig(IMAGES_DIR / f"{name}.{extension}", dpi=200, bbox_inches="tight", pad_inches=0.02)
