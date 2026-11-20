import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))
from utils import get_logger

logger = get_logger('diagrams')

IMAGES_DIR = ROOT / 'images'
CM = 1 / 2.54
INK = '#0b0b0b'
INK_SECONDARY = '#52514e'
FILL = '#f3f8fe'
ACCENT = '#184f95'
ACCENT_LIGHT = '#9ec5f4'
FONT_SIZE = 10

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'Liberation Sans', 'DejaVu Sans'],
    'font.size': FONT_SIZE,
    'svg.fonttype': 'none',
})


def new_canvas(width, height):
    fig = plt.figure(figsize=(width * CM, height * CM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect('equal')
    ax.axis('off')
    return fig, ax


def save_figure(fig, name):
    for extension in ('svg', 'png'):
        fig.savefig(IMAGES_DIR / f'{name}.{extension}', dpi=200, facecolor='white')
    plt.close(fig)
    logger.info(f'Saved images/{name}.svg and .png')


def text(ax, x, y, label, **kwargs):
    options = {'ha': 'center', 'va': 'center_baseline', 'color': INK, 'fontsize': FONT_SIZE, 'linespacing': 1.15}
    options.update(kwargs)
    ax.text(x, y, label, **options)


def arrow(ax, start, end, color=INK):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle='-|>', mutation_scale=10, linewidth=0.9,
                                 color=color, shrinkA=0, shrinkB=0))


def line(ax, points, color=INK, width=0.9):
    xs = [point[0] for point in points]
    ys = [point[1] for point in points]
    ax.plot(xs, ys, color=color, linewidth=width, solid_capstyle='butt')


def box(ax, x, y, width, height, fill=FILL, edge=INK, radius=0.25):
    ax.add_patch(FancyBboxPatch((x - width / 2, y - height / 2), width, height,
                                boxstyle=f'round,pad=0,rounding_size={radius}',
                                facecolor=fill, edgecolor=edge, linewidth=0.9))


def numbered_step(ax, x, y, width, height, number, heading, body):
    box(ax, x, y, width, height)
    ax.add_patch(Circle((x - width / 2, y + height / 2), 0.24, facecolor=ACCENT, edgecolor='none'))
    text(ax, x - width / 2, y + height / 2, str(number), color='white', fontsize=9, fontweight='bold')
    top = y + height / 2
    text(ax, x, top - 0.45, heading, fontsize=9, fontweight='bold', color=ACCENT)
    text(ax, x, top - 0.8, body, fontsize=8, va='top')


def graphical_abstract():
    fig, ax = new_canvas(16, 7.6)
    height, gap = 4.15, 0.25
    y = 7.3 - height / 2
    steps = [
        (2.9, 'Corpus', '244 theses and\ndissertations,\n2008 to 2026\n\nEnglish abstracts;\nPortuguese\nabstracts and\nfull-text sections\nas checks'),
        (3.3, 'Six model families', 'LDA, NMF,\nBERTopic (k-means,\nHDBSCAN), Top2Vec,\nFASTopic, TopicGPT\n\ngrid of settings,\n5 runs each'),
        (3.1, 'Same measures', 'coherence (also on\n18,400 OpenAlex\nabstracts),\ndiversity, coverage,\nstability, agreement\nwith supervisors\n\ntwo language\nmodels as raters'),
        (1.9, 'Freeze one', 'NMF,\n15 topics'),
        (3.15, 'In OpenAlex', 'OpenAlex classifier\nrun locally on a\ngraphics card\n(same topic as the\nonline service for\n96% of works)\n\nworld and Brazil\ntrends, 2008 to 2025'),
    ]
    total = sum(step[0] for step in steps) + gap * (len(steps) - 1)
    left = (16 - total) / 2
    for index, (width, heading, body) in enumerate(steps):
        x = left + width / 2
        numbered_step(ax, x, y, width, height, index + 1, heading, body)
        if index < len(steps) - 1:
            arrow(ax, (left + width + 0.02, y), (left + width + gap - 0.02, y))
        left = left + width + gap

    ax.add_patch(FancyBboxPatch((0.15, 0.1), 15.7, 2.5, boxstyle='round,pad=0,rounding_size=0.2',
                                facecolor='white', edgecolor=INK_SECONDARY, linewidth=0.8))
    text(ax, 0.45, 2.25, 'Main results', ha='left', fontsize=9.5, fontweight='bold')
    results = [('NMF', 'stable, all works\ncovered, readable'),
               ('Newer models', 'not better on\n244 texts'),
               ('No gain', 'from Portuguese or\nfrom full text'),
               ('92 topics', 'in 17 OpenAlex\nfields hold the\n15 subjects'),
               ('Own path', 'program does not\nfollow the world;\nBrazil does')]
    column = 15.7 / 5
    for index, (headline, label) in enumerate(results):
        x = 0.15 + column / 2 + index * column
        text(ax, x, 1.55, headline, fontsize=11, fontweight='bold', color=ACCENT)
        text(ax, x, 1.15, label, fontsize=8, color=INK_SECONDARY, va='top')
    save_figure(fig, 'diagram1_graphical_abstract')


def action(ax, x, y, width, height, label, notebook):
    box(ax, x, y, width, height)
    notebook_top = y - height / 2 + 0.15 + 0.31 * (notebook.count('\n') + 1)
    text(ax, x, (y + height / 2 + notebook_top) / 2, label, fontsize=8.5, va='center')
    text(ax, x, y - height / 2 + 0.15, notebook, fontsize=8, color=INK_SECONDARY, va='bottom')


def decision(ax, x, y, size=0.3):
    points = [(x - size, y), (x, y + size), (x + size, y), (x, y - size)]
    ax.add_patch(Polygon(points, closed=True, facecolor='white', edgecolor=INK, linewidth=0.9))


def initial_node(ax, x, y):
    ax.add_patch(Circle((x, y), 0.2, facecolor=INK, edgecolor=INK))


def final_node(ax, x, y):
    ax.add_patch(Circle((x, y), 0.24, facecolor='white', edgecolor=INK, linewidth=0.9))
    ax.add_patch(Circle((x, y), 0.14, facecolor=INK, edgecolor=INK))


def activity_diagram():
    fig, ax = new_canvas(16, 8.25)
    first_height, height = 2.1, 1.8
    half_height = height / 2
    top, middle, bottom = 7.1, 3.9, 1.0

    initial_node(ax, 0.3, top)
    first_row = [
        (2.05, 2.6, 'Prepare corpora', '02_corpus,\n02b_fulltext'),
        (4.8, 2.5, 'Fit models\n(grid, 3 inputs,\n5 seeds)', '03_topic_models,\n04_topicgpt'),
        (8.0, 3.3, 'Build reference\ncorpora', '05a_reference_corpora'),
        (11.2, 2.5, 'Score every run', '05b_evaluation'),
        (14.3, 3.1, 'Choose setting\nper model\n(highest NPMI,\ndiversity ≥ 0.7)', '05b_evaluation'),
    ]
    arrow(ax, (0.5, top), (first_row[0][0] - first_row[0][1] / 2, top))
    for index, (x, width, label, notebook) in enumerate(first_row):
        action(ax, x, top, width, first_height, label, notebook)
        if index < len(first_row) - 1:
            following = first_row[index + 1]
            arrow(ax, (x + width / 2, top), (following[0] - following[1] / 2, top))

    choose_model_x = 14.3
    decision_x, merge_x = 12.0, 10.3
    freeze_x, tag_x, compare_x = 8.35, 5.3, 2.1
    action(ax, choose_model_x, middle, 3.1, height, 'Choose model per\ninput, then input\n(lowest mean rank)',
           '05b_evaluation')
    decision(ax, decision_x, middle)
    decision(ax, merge_x, middle)
    action(ax, freeze_x, middle, 2.6, height, 'Freeze it,\nmost typical seed', '05b_evaluation')
    action(ax, tag_x, middle, 2.9, height, 'Tag works with\nOpenAlex (local\nand online)', '06a_openalex_tags')
    action(ax, compare_x, middle, 2.9, height, 'Compare with\nOpenAlex topics', '06b_local_global')
    arrow(ax, (choose_model_x, top - first_height / 2), (choose_model_x, middle + half_height))
    arrow(ax, (choose_model_x - 1.55, middle), (decision_x + 0.3, middle))
    arrow(ax, (decision_x - 0.3, middle), (merge_x + 0.3, middle))
    text(ax, (decision_x + merge_x) / 2, middle + 0.4, "[rule's choice\ncovers all works\nand is detailed]",
         fontsize=8, va='bottom')
    arrow(ax, (merge_x - 0.3, middle), (freeze_x + 1.3, middle))
    arrow(ax, (freeze_x - 1.3, middle), (tag_x + 1.45, middle))
    arrow(ax, (tag_x - 1.45, middle), (compare_x + 1.45, middle))

    authors_x = 11.15
    action(ax, authors_x, bottom, 2.8, height, 'Authors choose\nthe next winner\n(English NMF)', '05b_evaluation')
    arrow(ax, (decision_x, middle - 0.3), (decision_x, bottom + half_height))
    text(ax, decision_x + 0.12, (middle + bottom) / 2, '[else]', fontsize=8, ha='left')
    arrow(ax, (merge_x, bottom + half_height), (merge_x, middle - 0.3))

    trends_x, cards_x, end_x = 2.1, 5.3, 7.7
    action(ax, trends_x, bottom, 2.9, height, 'Trends in the world\nand in Brazil', '06c_trends')
    action(ax, cards_x, bottom, 2.9, height, 'Topic cards and\nvalidation material', '07_final_topics')
    final_node(ax, end_x, bottom)
    arrow(ax, (compare_x, middle - half_height), (trends_x, bottom + half_height))
    arrow(ax, (trends_x + 1.45, bottom), (cards_x - 1.45, bottom))
    arrow(ax, (cards_x + 1.45, bottom), (end_x - 0.24, bottom))
    save_figure(fig, 'diagram2_activity')


graphical_abstract()
activity_diagram()
