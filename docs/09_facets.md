# 09 Facets extracted by a language model

Notebook `09_facets.ipynb`. Inputs: `data/corpus_en.jsonl` (Portuguese title, English keywords, English abstract), the frozen run (NMF K=10) and its labels. Outputs: `data/facets.jsonl` (both models' answers per work, with a flag for the evidence found in the text), `data/facets_agreement.csv`. Answers cached in `data/llm_answers.jsonl`. Run: 2026-11-21 (two runs, below).

## Why

The expert reading (docs/08) found that the NMF topics mix three kinds of grouping: a nanosystem (liposomes, carbon nanotubes), an application (water treatment, radiation) and a method or study design (first-principles simulation, animal studies). A single partition cannot keep them apart, so a work on liposomes for skin goes either to "liposomes" or to "skin". Facets describe every work along each axis separately. This follows recent work that uses language models to extract named concepts with evidence from each document instead of inventing topics (concept induction, LLooM; Lam et al., 2024), here with closed lists so the facets can be counted and compared.

## What

For each work, a local model reads the Portuguese title, the English keywords and the English abstract (metadata and text together) and answers in JSON, constrained by a schema (Ollama 'format'):

- **evidence**: a quote of at most 25 words copied from the record, asked first so the model quotes before it classifies;
- **agent**: the drug, extract, oil or material studied (free text, at most six words);
- **nanosystem**, one of 10: polymeric nanocapsules or nanoparticles; lipid nanocarriers (liposomes, solid lipid nanoparticles, nanostructured lipid carriers); nanoemulsions; cyclodextrin inclusion complexes; carbon nanotubes; graphene, fullerenes and other 2D nanomaterials; metal or metal oxide nanoparticles; nanocomposites, films and biomaterials; other nanomaterial; no specific nanosystem;
- **application**, one of 12: drug delivery and therapy; toxicology and safety; skin, cosmetics and topical use; antimicrobial and antiparasitic; food and agriculture; environment and water treatment; radiation, imaging and medical physics; sensors, electronics and energy; construction and engineering materials; bioinformatics and health informatics; science, society, regulation and innovation; fundamental properties;
- **methods**, true or false for each of 8: synthesis or preparation; physicochemical characterization; in vitro; in vivo; human or clinical; computational simulation; data analysis or informatics; survey, documents or social analysis.

The lists were written from the expert reading of all titles (docs/08) and are a reading aid for this program, not a standard taxonomy. Qwen3-14B is the primary model; Gemma 4 (e4b) answers the same prompt for the agreement. Temperature 0, reasoning off.

## What went wrong first, and the fixes

Tested on 4 to 7 works before the full run, and corrected after the first full run:

| Problem | Seen as | Fix |
|---|---|---|
| Methods as a list: Qwen repeated "synthesis or preparation" until the token limit | answer cut, invalid JSON | one true/false field per method |
| Oil-loaded nanocapsules put among "nanocomposites"; a gas-sensor simulation called "drug delivery"; a nanostructured lipid carrier called "nanoemulsion" | wrong classes | short definitions of the confusable classes in the prompt; "read the title first" |
| **First full run:** the allowed values were only in the JSON schema, not in the prompt text. The models could not see the list and chose mostly its first items | "environment and water treatment" for 3 of 244 works, while 25 works of topic 8 are about water; skin, radiation, society never chosen | the three lists written into the prompt; whole notebook rerun |

The first full run is not used. Second run (the one reported): 4,779 s for 488 extractions.

## Results

**Validity of the answers.**
- No invalid JSON (0 of 244 for both models).
- Evidence found in the record (lower case, accents and punctuation removed, substring): Qwen3-14B 157 of 244 (64.3%), Gemma 4 213 of 244 (87.3%). Most quotes not found join two passages with '...' or rephrase slightly; the facets of these works are kept.
- **Agreement between the two models** (Cohen's kappa): nanosystem 0.85 (same class for 87% of works), application 0.73 (78%); methods 0.77 to 0.95, except "data analysis or informatics" 0.48 (the models disagree on whether statistics count).
- **Sample read by hand** (30 works drawn at random, seed 0, titles only, 2026-11-21; the reader was Claude acting as reviewer, as in docs/08): nanosystem plausible for 30 of 30; application right for 25, wrong for 1 (ascorbic acid liposomes for antioxidant activity marked "antimicrobial"), and not decidable from the title for 4 (e.g. eugenol and lemon-oil nanoemulsions, whose use the title does not state). Methods were not checked by hand (they need the abstract).

**Distribution (Qwen3-14B).** Nanosystem: polymeric nanocapsules or nanoparticles 60, lipid nanocarriers 36, nanocomposites and biomaterials 29, nanoemulsions 25, carbon nanotubes 23, graphene and 2D 22, none 20, other 12, metal or metal oxide 10, cyclodextrin complexes 7. Application: drug delivery and therapy 67, antimicrobial 31, skin and cosmetics 31, toxicology 30, fundamental properties 23, environment and water 22, sensors and energy 13, radiation and imaging 7, society and regulation 6, construction 6, food and agriculture 5, bioinformatics 3. Methods: characterization 170, synthesis 167, data analysis 124, in vitro 121, computational simulation 63, in vivo 55, survey or documents 13, human or clinical 7.

**Facets against the NMF topics.** AMI with the topics: nanosystem 0.44, application 0.32. Topic 7 is pure (13 of 13 lipid nanocarriers); topics 3 (26 of 33 polymeric nanocapsules), 8 (20 of 25 water treatment) and 6 (19 of 31 carbon nanotubes) are dominated by one value; topics 1, 6 and 9 spread over 7 to 9 applications. The topics follow the nanosystem more than the application, which matches the reading that the topics are research groups working with one kind of nanostructure.

**Facets over time** (data/facet_trends.csv, figure 07 of notebook 10): carbon nanotubes 19 works in 2008-2014, 3 and 1 after; nanoemulsions 0, 12, 13; lipid nanocarriers 5, 14, 17; nanocomposites and biomaterials 2, 9, 18; polymeric nanocapsules 22, 24, 13. Applications: "fundamental properties" 18, 4, 0 (the early program studied materials for their own sake); environment and water 4, 6, 12; drug delivery 13, 30, 24. The program moved from carbon materials and polymeric nanocapsules toward lipid carriers, nanoemulsions and composite biomaterials, and from properties toward uses.

**Limits.** The lists are this project's own; two lines of the program are small in them (bioinformatics 3 works: most of the bioinformatics works of topic 5 were classed by their disease application; society and regulation 6). One primary model; the second agrees well but is not independent of the prompt. The facets are not validated by people.

## Environment

- Date: 2026-11-21
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 11 GB RAM
- Python 3.12.16; scikit-learn 1.9.1; pandas 3.1.1; requests 2.34.2; Ollama 0.33.3 with qwen3:14b and gemma4:e4b (JSON schema output)
