import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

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
        (3.1, 'Six models', 'LDA, NMF,\nBERTopic (k-means,\nHDBSCAN), Top2Vec,\nFASTopic, TopicGPT\n\ngrid of settings,\n5 runs each'),
        (3.1, 'Same measures', 'coherence (also on\n18,400 OpenAlex\nabstracts),\ndiversity, coverage,\nstability, agreement\nwith supervisors\n\ntwo language\nmodels as raters'),
        (2.4, 'Choose, check', 'NMF,\n10 topics\n\nlabels, checks\nand facets by\nlocal language\nmodels'),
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
    results = [('NMF, 10 lines', 'first in all 15\nrankings, same map\non every run'),
               ('Labels', 'put 68 to 70% of\nworks back in\ntheir line'),
               ('Facets', 'carbon nanotubes\n19 to 1 works,\nnanoemulsions 0 to 13'),
               ('OpenAlex', 'free local copy, same\ntopic for 235 of 244;\n92 topics, 17 fields'),
               ('Supervisors', 'their turnover\nmatches the change\nof subjects')]
    column = 15.7 / 5
    for index, (headline, label) in enumerate(results):
        x = 0.15 + column / 2 + index * column
        text(ax, x, 1.6, headline, fontsize=10.5, fontweight='bold', color=ACCENT)
        text(ax, x, 1.25, label, fontsize=8, color=INK, va='top')
    save_figure(fig, 'diagram1_graphical_abstract')


def action(ax, x, y, width, height, label, notebook):
    box(ax, x, y, width, height)
    notebook_top = y - height / 2 + 0.15 + 0.31 * (notebook.count('\n') + 1)
    text(ax, x, (y + height / 2 + notebook_top) / 2, label, fontsize=8.5, va='center')
    text(ax, x, y - height / 2 + 0.15, notebook, fontsize=8, color=INK_SECONDARY, va='bottom')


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
        (14.3, 3.1, 'Choose setting\n(highest NPMI,\ndiversity ≥ 0.7,\n≥ 5 topics)', '05b_evaluation'),
    ]
    arrow(ax, (0.5, top), (first_row[0][0] - first_row[0][1] / 2, top))
    for index, (x, width, label, notebook) in enumerate(first_row):
        action(ax, x, top, width, first_height, label, notebook)
        if index < len(first_row) - 1:
            following = first_row[index + 1]
            arrow(ax, (x + width / 2, top), (following[0] - following[1] / 2, top))

    choose_model_x, choose_input_x = 14.3, 11.0
    freeze_x, tag_x, compare_x = 8.15, 5.3, 2.1
    action(ax, choose_model_x, middle, 3.1, height, 'Choose model per\ninput (lowest\nmean rank)', '05b_evaluation')
    action(ax, choose_input_x, middle, 2.9, height, 'Choose input\n(winners covering\n≥ 90% of works)', '05b_evaluation')
    action(ax, freeze_x, middle, 2.4, height, 'Freeze it,\nmost typical\nseed', '05b_evaluation')
    action(ax, tag_x, middle, 2.9, height, 'Tag works with\nOpenAlex (local\nand online)', '06a_openalex_tags')
    action(ax, compare_x, middle, 2.9, height, 'Compare with\nOpenAlex topics', '06b_local_global')
    arrow(ax, (choose_model_x, top - first_height / 2), (choose_model_x, middle + half_height))
    arrow(ax, (choose_model_x - 1.55, middle), (choose_input_x + 1.45, middle))
    arrow(ax, (choose_input_x - 1.45, middle), (freeze_x + 1.2, middle))
    arrow(ax, (freeze_x - 1.2, middle), (tag_x + 1.45, middle))
    arrow(ax, (tag_x - 1.45, middle), (compare_x + 1.45, middle))

    trends_x, cards_x, end_x = 2.1, 5.3, 7.7
    action(ax, trends_x, bottom, 2.9, height, 'Trends in the world\nand in Brazil', '06c_trends')
    action(ax, cards_x, bottom, 2.9, height, 'Topic cards and\nvalidation material', '07_final_topics')
    final_node(ax, end_x, bottom)
    arrow(ax, (compare_x, middle - half_height), (trends_x, bottom + half_height))
    arrow(ax, (trends_x + 1.45, bottom), (cards_x - 1.45, bottom))
    arrow(ax, (cards_x + 1.45, bottom), (end_x - 0.24, bottom))
    save_figure(fig, 'diagram2_activity')


def future_pipeline():
    fig, ax = new_canvas(16, 5.6)
    height, gap, width = 2.75, 0.24, 2.33
    y = 5.3 - height / 2
    steps = [
        ('Gather', 'records of each\nprogram from the\nrepository,\nduplicates\nremoved'),
        ('Extract', 'abstracts in two\nlanguages and\nsections of the\nfull texts'),
        ('Map', 'NMF on the\nEnglish abstracts;\nBERTopic and\ncombined vectors\nas checks'),
        ('Describe', 'labels and facets\nby local language\nmodels, quoting\nthe text'),
        ('Place', 'OpenAlex\nclassifier, local\nor with one\nAPI key;\nworld trends'),
        ('Show', 'an interactive\ntool with the map,\nlines, facets\nand trends'),
    ]
    total = width * len(steps) + gap * (len(steps) - 1)
    left = (16 - total) / 2
    centers = []
    for index, (heading, body) in enumerate(steps):
        x = left + width / 2
        centers.append(x)
        numbered_step(ax, x, y, width, height, index + 1, heading, body)
        if index < len(steps) - 1:
            arrow(ax, (left + width + 0.02, y), (left + width + gap - 0.02, y))
        left = left + width + gap
    # The last step is planned: dashed white box drawn over the solid one
    ax.add_patch(FancyBboxPatch((centers[5] - width / 2, y - height / 2), width, height,
                                boxstyle='round,pad=0,rounding_size=0.25', facecolor='white',
                                edgecolor=ACCENT, linewidth=0.9, linestyle='--'))
    top = y + height / 2
    text(ax, centers[5], top - 0.45, steps[5][0], fontsize=9, fontweight='bold', color=ACCENT)
    text(ax, centers[5], top - 0.8, steps[5][1], fontsize=8, va='top')
    ax.add_patch(Circle((centers[5] - width / 2, top), 0.24, facecolor=ACCENT, edgecolor='none'))
    text(ax, centers[5] - width / 2, top, '6', color='white', fontsize=9, fontweight='bold')
    bottom = y - height / 2
    text(ax, centers[0], bottom - 0.3, 'companion study', fontsize=8, color=INK_SECONDARY, style='italic')
    text(ax, (centers[1] + centers[4]) / 2, bottom - 0.3, 'this study', fontsize=8, color=INK_SECONDARY,
         style='italic')
    text(ax, centers[5], bottom - 0.3, 'planned', fontsize=8, color=INK_SECONDARY, style='italic')

    loop_top = 1.35
    ax.add_patch(FancyBboxPatch((centers[2] - width / 2, 0.1), centers[5] - centers[2] + width, loop_top - 0.1,
                                boxstyle='round,pad=0,rounding_size=0.2', facecolor='white',
                                edgecolor=ACCENT, linewidth=0.9, linestyle='--'))
    text(ax, (centers[2] + centers[5]) / 2, 0.725,
         'Members of the program check the labels and facets,\nchoose the number of lines and revise the lists',
         fontsize=8.5, color=INK)
    arrow(ax, (centers[5], bottom - 0.55), (centers[5], loop_top))
    arrow(ax, (centers[2], loop_top), (centers[2], bottom - 0.05))
    arrow(ax, (centers[3], loop_top), (centers[3], bottom - 0.05))
    save_figure(fig, 'diagram3_future')


graphical_abstract()
activity_diagram()
future_pipeline()
