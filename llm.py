import hashlib
import json
import os

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
CACHE_PATH = "data/llm_answers.jsonl"


def cache_key(model, prompt, num_predict, answer_format):
    text = json.dumps([model, prompt, num_predict, answer_format], ensure_ascii=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_cache(path=CACHE_PATH):
    answers = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as file:
            for line in file:
                row = json.loads(line)
                answers[row["key"]] = row["answer"]
    return answers


# Every answer is kept in a JSONL cache (append only), so a rerun asks the model only new prompts.
# Temperature 0, seed 0 and reasoning off, as in notebooks 05b and 07.
def ask(model, prompt, cache, num_predict=200, answer_format=None, path=CACHE_PATH):
    key = cache_key(model, prompt, num_predict, answer_format)
    if key in cache:
        return cache[key]
    body = {"model": model, "prompt": prompt, "stream": False, "think": False,
            "options": {"temperature": 0, "seed": 0, "num_predict": num_predict, "num_ctx": 8192}}
    if answer_format is not None:
        body["format"] = answer_format
    response = requests.post(OLLAMA_URL, json=body, timeout=600)
    response.raise_for_status()
    answer = response.json()["response"].strip()
    cache[key] = answer
    with open(path, "a", encoding="utf-8") as file:
        file.write(json.dumps({"key": key, "model": model, "answer": answer}, ensure_ascii=False) + "\n")
    return answer
