# 11 Paper figures

Notebook `11_paper_figures.ipynb`, code in `paper_figures.py`; the future-work diagram is in `paper/diagrams.py`. Inputs: the frozen run (`data/final_model.json`, runs of notebook 03), `data/topic_labels.json`, `data/embeddings_bge_m3_en.npy` (notebook 03), `data/openalex_api_tags.jsonl` and the classifier's topic list (06a, 06b), `data/synthesis_ami.csv` and `data/facet_trends.csv` (10), `data/chosen_settings_v2.csv` (05b). Outputs: `images/fig08_document_map`, `fig09_agreement_bars`, `fig10_model_choice`, `fig11_facet_slopes`, `diagram3_future`, `data/topic_areas.csv`, `data/areas_by_field.csv`. Run: 2026-11-23 (10 s).

## Why

Luiz found that a reader outside topic modeling could not see what the paper found: the field heatmap (fig05) had long rotated names, the agreement matrix (fig06) too many labels, and the facets figure (fig07) too many bars. One reviewer agent per figure, acting as a data analyst who is not a specialist, read each new figure with the paper's introduction and proposed fixes; the figures below include them.

## What

- **Document map.** UMAP (cosine, 15 neighbors, minimum distance 0.3, seed 0) of the BGE-M3 vectors of the English abstracts. The ten NMF topics are grouped into areas by average-linkage clustering of their mean vectors (cosine), cut at three groups. Each area is outlined by the convex hull of its 85% of works closest to the median, pushed 12% outward. Lines are numbered by size as in Table 4 of the paper (ties: higher NMF index first). Panel b colors the same points by the OpenAlex field of the main topic, taken as in notebook 06b (API topic, field from the classifier's topic list).
- **Agreement bars.** First column of the AMI matrix of notebook 10, 15 groupings in four families, with shaded bands for the range of the other topic models and of OpenAlex and the supervisor.
- **Model choice.** Internal NPMI against stability (ARI between seeds) for the eight candidates at their chosen settings on the English abstracts. Top2Vec (NPMI -0.46) is drawn at the left edge with its value so the others spread out.
- **Facet slopes.** Share of each period by main nanosystem and main application; the classes with the largest moves are colored and labeled with their counts per period.

## Results

| Area | Lines (Table 4 numbers) | Works | Main OpenAlex fields | Fields used |
|---|---|---|---|---|
| Nanoformulations for health | 1, 2, 6, 8, 9 | 129 | Pharmacology 42, Medicine 24, Agricultural and Biological Sciences 20, Materials Science 18 | 11 |
| Nanomaterials and their uses | 3, 4, 5, 7 | 102 | Materials Science 33, Engineering 26, Environmental Science 14, Energy 9 | 13 |
| Bioinformatics of cancer | 10 | 13 | Biochemistry, Genetics and Molecular Biology 7, Medicine 3 | 5 |

The three areas are visible as separate clouds on the map, and the OpenAlex fields cut across them: Materials Science appears in the health area too (18 works), Medicine in all three. The area names were given by reading the labels of their lines; they are a reading aid, not a result of a model.

## Not used in the paper

`diagram3_future` (the reuse pipeline) was drawn for the conclusions, but on 2026-11-23 Luiz set the rule that conclusions are text only, so future work is written in prose. The diagram is kept for the dissertation or a presentation.

## Limits

UMAP distances between clouds are not exact; the map is a picture of the vectors, not the NMF model itself, and the areas come from the same vectors. Cutting the tree at three groups was chosen for reading; at four, liposomes (line 9) become an area of their own.

## Environment

- Date: 2026-11-23
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 11 GB RAM
- Python 3.12.16; umap-learn 0.6.0; scipy 1.18.1; matplotlib 3.11.2; pandas 3.1.1
