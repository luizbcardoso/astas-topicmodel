# 04 TopicGPT

Notebook `04_topicgpt.ipynb`. Inputs: `data/corpus_en.jsonl` (English abstracts only), the prompts in `prompts/topicgpt/`. Outputs: `data/runs_topicgpt.jsonl` (same format as notebook 03) and `data/topicgpt_seed<n>.json` (labels, descriptions, counts and every answer of the language model).

## Why a reimplementation

The official package ('topicgpt_python' 0.2.7) installs vLLM, the Google Cloud, Gemini and Anthropic SDKs, CuPy and FlashInfer, and would replace the torch used by the rest of the project and the OpenAlex classifier; its providers are cloud APIs or a vLLM server. The notebook repeats the stages with the authors' prompt files, copied unchanged (MIT license, source in `prompts/topicgpt/SOURCE.md`), and a local model served by Ollama, as the earlier ASTAS prototype did.

## Stages

1. **Generation** ('generation_1.txt'). Each abstract, in an order shuffled by the seed, is shown with the current list of topics; the model returns the topics the abstract contains, adding new ones when none fits. The list starts empty (the package's example seed topic, "Trade", comes from its bills dataset and does not fit a nanoscience corpus). Labels are compared without case.
2. **Refinement** ('refinement.txt'). Topics returned for fewer than 1% of the works (fewer than 3 of 244) are dropped, then the remaining list goes once through the merging prompt; each merged line names the new or kept topic and the topics it absorbs, found by their exact labels (parser corrected on 2026-11-20, below).
3. **Assignment** ('assignment.txt', 'correction.txt'). Each abstract receives the first label of the answer that exists in the final list, with the model's reasoning and a supporting quote. When no label exists, the correction prompt repeats the task with a message naming the wrong answer; a second failure leaves the work out (-1).

The second level of the topic hierarchy ('generation_2.txt') is not used: the other models produce one level, and the comparison needs one partition.

## Model and settings

- Qwen3-14B ('qwen3:14b' in Ollama 0.33.3, Q4_K_M, 9.3 GB), reasoning mode off ('think': False), temperature 0, sampling seed 0, context of 8,192 tokens.
- Seeds 0, 1 and 2 change only the reading order of the generation stage, which is where TopicGPT's topics depend on chance. Three seeds instead of five because each needs about 500 calls to the model.
- Topic words for the metrics: TopicGPT gives labels and descriptions, not word lists, so the 25 words of each topic come from class-based TF-IDF over the works assigned to it and the shared vocabulary ('topic_words.py'), the way BERTopic names its clusters.

## Corrections of 2026-11-20

**Refinement parser.** The first version took the first '[1] Label:' of each line of the refinement answer as the new topic and absorbed every kept label found anywhere in the line, as a substring. Both parts were wrong:

- Seed 2 answered in the form '[1] A and [1] B: Merged into [1] X: description'. The parser created labels such as 'Cosmetic Science and [1] Cosmetics Science' and removed both originals: 49 of the 71 final topics were corrupted, and 140 works were left out because no assignment answer matched those labels.
- Seeds 0 and 1 answered by repeating the topics, one '[1] Label: description' per line, with no merge. Labels found inside another topic's description were absorbed: 12 of the 85 kept topics of seed 0 were removed (among them 'Nanotechnology', 'Toxicology', 'Drug Delivery Systems') and 14 of the 133 of seed 1. So all three seeds were affected, and none of the saved runs can be kept as they were.

The parser now reads two forms, 'A and B: Merged into X: description' and the package's 'X: description (A, B)', and removes only originals whose label matches exactly (without case); a line that names no original changes nothing. Applied to the saved refinement answers: seed 0 keeps its 85 topics (no merge), seed 1 its 133, and seed 2 makes 28 merges, from 101 to 73 topics, with no corrupted label. The merges are saved in `data/topicgpt_seed<n>.json` ('merges').

**Answer cache.** Every answer goes to `data/topicgpt_answers.jsonl` under a SHA-256 of the model, the token limit and the prompt; a prompt already there is not sent again and the file is only appended to. The saved runs are replayed into the cache before any new call: the notebook runs generation, refinement and assignment again, taking each saved answer in order instead of the model's, and stops if the replay does not give back the saved topics and assignments. On 2026-11-20 the replay reproduced all three seeds (489, 489 and 632 answers) and, run again, generation and refinement of every seed came from the cache with no call to the model. The assignment prompts contain the topic list, which the corrected parser changes, so the rerun asks the model again for the 244 assignments of each seed (and their corrections); generation is not repeated. 'SEEDS_TO_RUN' runs a single seed. The 'seconds' of a rerun count only that rerun, not the original generation (whole runs of 2026-11-18: 58 to 74 min per seed).

## Rerun of 2026-11-20

Generation and refinement came from the cache; the assignment ran again with the corrected topic lists (244 assignments per seed, 19.0, 20.4 and 21.5 min).

| Seed | Generated | Kept (1% rule) | Merges | Final topics | Topics used | Works left out |
|---|---|---|---|---|---|---|
| 0 | 131 | 85 | 0 | 85 | 52 | 0 |
| 1 | 139 | 133 | 0 | 133 | 57 | 0 |
| 2 | 168 | 101 | 28 | 73 | 45 | 0 |

Before the correction, the final lists held 73, 119 and 71 topics, of which 52, 62 and 18 were used, and seed 2 left 140 works out. Now every work has a topic, but the labels stay broad and generic, at the level of a discipline ('Materials Science', 'Medicine', 'Nanotechnology', 'Toxicology', 'Education'), and they change with the reading order: the three seeds agree with each other at an ARI of 0.33 (notebook 05b). In the comparison of notebook 05b, TopicGPT is last on the English abstracts under both rules (mean rank 6.71 of 8 under rule v2). The negative result therefore stands after the correction: with a local 14-billion-parameter model and the authors' prompts, TopicGPT gives labels a reader can follow, but not a partition fine enough to describe the program's research lines.

## Environment

- Date: 2026-11-18; parser and cache tested on 2026-11-20 on the saved answers, then the assignments of the three seeds rerun the same day
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; Ollama 0.33.3 with qwen3:14b; requests 2.34.2; bertopic 0.17.4 (class-based TF-IDF)
