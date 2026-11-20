# 04 TopicGPT

Notebook: `04_topicgpt.ipynb`. Inputs: `data/corpus.jsonl`, the prompts in `prompts/topicgpt/`. Outputs: `data/runs_topicgpt.jsonl` (same format as notebook 03) and `data/topicgpt_seed<n>.json` (labels, descriptions, counts and every answer of the language model).

## Why a reimplementation

The official package ('topicgpt_python' 0.2.7) installs vLLM, the Google Cloud and Gemini SDKs, the Anthropic SDK, CuPy and FlashInfer, and would replace the version of torch that the rest of the project and the OpenAlex classifier use. Its providers are cloud APIs or a vLLM server. The notebook therefore repeats the stages of the method with the authors' own prompt files, copied unchanged from the official repository (MIT license, source in `prompts/topicgpt/SOURCE.md`), and a local model served by Ollama, as the earlier ASTAS prototype did.

## Stages

1. **Generation** ('generation_1.txt'). Each abstract, in an order shuffled by the seed, is shown with the current list of topics; the model returns the topics the abstract contains, adding new ones when none fits. The list starts empty (the package's example seed topic, "Trade", comes from its bills dataset and does not fit a nanoscience corpus). Labels are compared without case.
2. **Refinement** ('refinement.txt'). Topics returned for fewer than 1% of the works (fewer than 3 of 244) are dropped, then the remaining list goes once through the merging prompt; each merged line names the new or kept topic and the topics it absorbs, found by their labels.
3. **Assignment** ('assignment.txt', 'correction.txt'). Each abstract receives the first label of the answer that exists in the final list, with the model's reasoning and a supporting quote. When no label exists, the correction prompt repeats the task with a message naming the wrong answer; a second failure leaves the work out (-1).

The second level of the topic hierarchy ('generation_2.txt') is not used: the other models produce one level, and the comparison needs one partition.

## Model and settings

- Qwen3-14B ('qwen3:14b' in Ollama 0.33.3, Q4_K_M, 9.3 GB), reasoning mode off ('think': False), temperature 0, sampling seed 0, context of 8,192 tokens.
- Seeds 0, 1 and 2 change only the reading order of the generation stage, which is where TopicGPT's topics depend on chance. Three seeds instead of five because each one needs about 500 calls to the model.
- Topic words for the metrics: TopicGPT gives labels and descriptions, not word lists, so the 25 words of each topic come from class-based TF-IDF over the works assigned to it and the shared vocabulary ('topic_words.py'), the way BERTopic names its clusters.

## Environment

- Date: 2026-11-18
- Machine: Intel i7-13700, RTX A4000 16 GB, WSL2, 7.8 GB RAM
- Python 3.12.16; Ollama 0.33.3 with qwen3:14b; requests 2.34.2; bertopic 0.17.4 (class-based TF-IDF)
