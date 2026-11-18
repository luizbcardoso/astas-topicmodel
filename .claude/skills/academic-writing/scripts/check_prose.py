import re
import sys
from collections import Counter
from pathlib import Path

STOP_WORDS = '''which their there these those about other while where because between before after under every
first second three could would should being during since were with from that this have into than them they
also only each when then more most some many does over such both same what will just like through para como pela pelo
entre sobre quando foram também mais esse essa isso este esta seus suas pelos pelas'''
STOP = set(STOP_WORDS.split())
MAX_REPEAT = 4
ABSTRACT_LIMIT = 250


def paragraphs(text):
    body = text.split('## REFERENCES')[0].split('## REFERÊNCIAS')[0]
    return [p.strip() for p in body.split('\n\n') if p.strip()]


def is_prose(paragraph):
    return not paragraph.startswith(('|', '*', '!', '#', '$', '>', '```'))


def repeated_words(paragraph):
    words = [w.lower() for w in re.findall(r"[A-Za-zÀ-ú']+", paragraph)]
    counts = Counter(w for w in words if len(w) > 3 and w not in STOP)
    return [(w, n) for w, n in counts.most_common() if n >= MAX_REPEAT]


def section_text(text, heading):
    start = text.find(heading)
    if start < 0:
        return None
    return text[start:].split('\n\n')[1]


def figure_order(text):
    numbers = [int(n) for n in re.findall(r'^\*Figure (\d+) ', text, flags=re.M)]
    return numbers == sorted(numbers) and numbers == list(range(1, len(numbers) + 1)), numbers


def cited_references(text):
    body, _, references = text.partition('## REFERENCES')
    missing = []
    for entry in references.strip().split('\n\n'):
        surname = re.split(r'[,.]', entry.strip(), maxsplit=1)[0].strip()
        if surname and surname.lower() not in body.lower():
            missing.append(surname)
    return missing


def main(path):
    text = Path(path).read_text(encoding='utf-8')
    for index, paragraph in enumerate(paragraphs(text)):
        if not is_prose(paragraph):
            continue
        repeats = repeated_words(paragraph)
        if repeats:
            print(f'[repeat] paragraph {index} "{paragraph[:50]}…": {repeats}')
        if re.search(r'[—–]', paragraph):
            print(f'[dash] paragraph {index} "{paragraph[:50]}…"')
        if '`' in paragraph:
            print(f'[monospace] paragraph {index} "{paragraph[:50]}…": use \'quotes\' in the body font, not backticks')
        if re.search(r'[a-z]: [a-z]', paragraph):
            print(f'[colon] paragraph {index} "{paragraph[:50]}…"')
    for heading in ('## ABSTRACT', '## RESUMO'):
        abstract = section_text(text, heading)
        if abstract is None:
            continue
        words = len(abstract.split())
        flag = 'OVER LIMIT' if words > ABSTRACT_LIMIT else 'ok'
        print(f'[abstract] {heading[3:]}: {words} words ({flag}); parentheses: {abstract.count("(")}')
    undated = re.findall(r'^\*Source: (?![^*]*\(\d{4}\))[^*]*\*', text, flags=re.M)
    print(f'[sources] without a year: {len(undated)}')
    in_order, numbers = figure_order(text)
    print(f'[figures] captions {numbers} in order: {in_order}')
    missing = cited_references(text)
    print(f'[references] not cited in the body: {missing or "none"}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'paper/paper.md')
