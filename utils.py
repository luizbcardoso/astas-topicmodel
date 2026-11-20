import json
import logging
import os
import sys

LOG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs')
os.makedirs(LOG_DIR, exist_ok=True)
LOG_PATH = os.path.join(LOG_DIR, 'pipeline.log')


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)

    if not logger.hasHandlers():
        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)

        file_handler = logging.FileHandler(LOG_PATH, mode='a', encoding='utf-8')
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
        logger.propagate = False

    return logger


def read_jsonl(path):
    rows = []
    with open(path, encoding='utf-8') as file:
        for line in file:
            rows.append(json.loads(line))
    return rows


def openalex_api_key(path='.env'):
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as file:
        for line in file:
            name, separator, value = line.strip().partition('=')
            if separator and name.strip() == 'OPENALEX_API_KEY':
                return value.strip().strip('"').strip("'")
    return None
