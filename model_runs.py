import json
import os

from utils import read_jsonl

RUN_FILES = {
    "en": ["data/runs_en.jsonl", "data/runs_topicgpt.jsonl"],
    "pt": ["data/runs_pt.jsonl"],
    "fulltext": ["data/runs_fulltext.jsonl"],
}
FINAL_PATH = "data/final_model.json"
LABELS_PATH = "data/topic_labels.json"


def read_runs():
    runs = []
    for name, paths in RUN_FILES.items():
        for path in paths:
            for run in read_jsonl(path):
                run["input"] = name
                runs.append(run)
    return runs


def aligned_labels(run, work_ids):
    # TopicGPT runs were made on the English abstracts and carry no ids
    labels_by_id = dict(zip(run.get("ids", work_ids), run["labels"]))
    return [labels_by_id.get(work_id, -1) for work_id in work_ids]


def read_final_run(runs):
    with open(FINAL_PATH, encoding="utf-8") as file:
        final = json.load(file)
    key = (final["input"], final["model"], final["setting"], final["seed"])
    for run in runs:
        if (run["input"], run["model"], run["setting"], run["seed"]) == key:
            return final, run
    raise ValueError(f"final run not found: {key}")


def labels_key(final):
    return f"{final['input']}|{final['model']}|{final['setting']}|{final['seed']}"


def topic_names(final, final_run):
    names = {}
    for topic, words in final_run["topics"].items():
        names[int(topic)] = ", ".join(words[:3])
    if os.path.exists(LABELS_PATH):
        with open(LABELS_PATH, encoding="utf-8") as file:
            saved = json.load(file).get(labels_key(final), {})
        for topic, labels in saved.items():
            names[int(topic)] = labels.get("short_en", labels["en"])
    return names
