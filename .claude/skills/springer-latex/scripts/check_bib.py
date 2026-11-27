"""Validate a .bib file against the DOI registry and against the paper.

Usage:
    python check_bib.py references.bib [paper.md or main.tex] [--offline]

For each entry it checks that the fields a reference needs are present
(journal, volume, pages, DOI or URL, ...), then fetches the DOI metadata
from doi.org (Crossref or DataCite) and compares first author, year,
title, volume, issue and first page. With a paper it also checks that
every cited key exists and every entry is cited.

Prints one line per problem and exits with 1 if there is any ERROR.
WARN lines need a look but may be fine (e.g. a preprint DOI whose
registry year differs from the version cited).
"""
import difflib
import re
import sys
import time

from bibtools import csl_first, csl_year, fetch_csl, parse_bib, plain

REQUIRED = {
    "article": ["author", "title", "journal", "year", "volume", "pages"],
    "inproceedings": ["author", "title", "booktitle", "year", "pages", "publisher"],
    "incollection": ["author", "title", "booktitle", "year", "pages", "publisher"],
    "book": ["author", "title", "year", "publisher"],
    "misc": ["author", "title", "year"],
}


def surname(author_field):
    first = author_field.split(" and ")[0].strip().strip("{}")
    if "," in first:
        first = first.split(",")[0]
    else:
        first = first.split(" ")[-1]
    return plain(first)


def cited_keys(path):
    text = open(path, encoding="utf-8").read()
    keys = set()
    for match in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", text):
        for key in match.group(1).split(","):
            keys.add(key.strip())
    for match in re.finditer(r"(?<![\w.])@([A-Za-z][\w:-]*\w)", text):
        keys.add(match.group(1))
    return keys


def check_entry(entry, offline):
    problems = []
    key = entry["key"]
    for field in REQUIRED.get(entry["type"], ["author", "title", "year"]):
        if not entry.get(field):
            problems.append(("ERROR", key, "missing " + field))
    if not entry.get("doi") and not entry.get("url"):
        problems.append(("ERROR", key, "no DOI and no URL"))
    if entry.get("doi", "").startswith("http"):
        problems.append(("ERROR", key, "doi field must be the bare DOI, without https://doi.org/"))
    if entry.get("pages") and re.search(r"\d-\d", entry["pages"]):
        problems.append(("WARN", key, "page range with a single hyphen, use --"))
    if offline or not entry.get("doi"):
        return problems

    csl = fetch_csl(entry["doi"])
    time.sleep(0.2)
    if csl is None:
        problems.append(("ERROR", key, "DOI does not resolve: " + entry["doi"]))
        return problems

    authors = csl.get("author") or []
    if authors:
        reg = authors[0].get("family") or authors[0].get("literal") or authors[0].get("name", "")
        if plain(reg) and plain(reg) not in surname(entry.get("author", "")) and surname(entry.get("author", "")) not in plain(reg):
            problems.append(("ERROR", key, "first author " + entry.get("author", "").split(" and ")[0] + " vs registry " + reg))
        bib_count = len(entry.get("author", "").split(" and "))
        if bib_count != len(authors) and len(authors) <= 20:
            problems.append(("WARN", key, str(bib_count) + " authors vs " + str(len(authors)) + " in registry"))

    reg_year = csl_year(csl)
    if reg_year and reg_year != entry.get("year"):
        problems.append(("WARN", key, "year " + entry.get("year", "") + " vs registry " + reg_year))

    reg_title = csl_first(csl, "title")
    ratio = difflib.SequenceMatcher(None, plain(entry.get("title", "")), plain(reg_title)).ratio()
    if ratio < 0.8:
        problems.append(("ERROR", key, "title differs from registry (" + str(round(ratio, 2)) + "): " + reg_title))
    elif ratio < 0.97:
        problems.append(("WARN", key, "title close to registry (" + str(round(ratio, 2)) + "): " + reg_title))

    pairs = [("volume", "volume"), ("number", "issue")]
    for bib_field, csl_field in pairs:
        reg_value = str(csl.get(csl_field, ""))
        if reg_value and entry.get(bib_field) and plain(reg_value) != plain(entry[bib_field]):
            problems.append(("ERROR", key, bib_field + " " + entry[bib_field] + " vs registry " + reg_value))
        if reg_value and not entry.get(bib_field) and entry["type"] == "article":
            problems.append(("WARN", key, "registry has " + bib_field + " " + reg_value + ", bib has none"))

    reg_page = str(csl.get("page", "") or csl.get("article-number", ""))
    bib_page = entry.get("pages", "")
    if reg_page and bib_page:
        reg_first = re.split(r"[-–]", reg_page)[0].strip()
        bib_numbers = re.findall(r"[A-Za-z]?\d+", bib_page)
        if reg_first and reg_first not in bib_numbers and plain(reg_first) not in plain(bib_page):
            problems.append(("ERROR", key, "pages " + bib_page + " vs registry " + reg_page))
    if reg_page and not bib_page and entry["type"] in ("article", "inproceedings"):
        problems.append(("ERROR", key, "registry has pages " + reg_page + ", bib has none"))
    if entry.get("checked"):
        # Checked by hand (field 'checked' says why): registry mismatches become warnings.
        softened = []
        for level, k, message in problems:
            if level == "ERROR" and not message.startswith("missing"):
                level = "WARN"
            softened.append((level, k, message + " (checked: " + entry["checked"] + ")"))
        problems = softened
    return problems


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    offline = "--offline" in sys.argv
    entries = parse_bib(open(args[0], encoding="utf-8").read())
    problems = []

    seen = set()
    for entry in entries:
        if entry["key"] in seen:
            problems.append(("ERROR", entry["key"], "duplicate key"))
        seen.add(entry["key"])
        problems.extend(check_entry(entry, offline))

    dois = {}
    for entry in entries:
        doi = entry.get("doi", "").lower()
        if doi and doi in dois:
            problems.append(("ERROR", entry["key"], "same DOI as " + dois[doi]))
        dois[doi] = entry["key"]

    if len(args) > 1:
        cited = cited_keys(args[1])
        for key in sorted(cited - seen):
            problems.append(("ERROR", key, "cited but not in the .bib"))
        for key in sorted(seen - cited):
            problems.append(("ERROR", key, "in the .bib but never cited"))

    for level, key, message in problems:
        print(level, key, message, sep="\t")
    errors = len([p for p in problems if p[0] == "ERROR"])
    print(len(entries), "entries,", errors, "errors,", len(problems) - errors, "warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
