"""Print a draft BibTeX entry for each DOI, from Crossref or DataCite metadata.

Usage:
    python doi2bib.py 10.1007/s11192-024-05218-6 [more DOIs]

The draft still needs the house style of the SKILL.md: a sentence-case title
with capitals protected in braces, and the booktitle in double braces.
"""
import sys
import unicodedata

from bibtools import csl_first, csl_year, fetch_csl

TYPES = {
    "journal-article": "article",
    "paper-conference": "inproceedings",
    "proceedings-article": "inproceedings",
    "chapter": "incollection",
    "book": "book",
}


def ascii_lower(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    letters = []
    for char in text.lower():
        if char.isalpha():
            letters.append(char)
    return "".join(letters)


def entry(doi):
    csl = fetch_csl(doi)
    if csl is None:
        return "% DOI not found: " + doi
    authors = []
    for person in csl.get("author", []):
        if person.get("family"):
            authors.append(person["family"] + ", " + person.get("given", ""))
        else:
            authors.append("{" + person.get("literal", person.get("name", "")) + "}")
    year = csl_year(csl)
    first = authors[0].split(",")[0].strip("{}") if authors else "anon"
    entry_type = TYPES.get(csl.get("type", ""), "misc")
    fields = [
        ("author", " and ".join(authors)),
        ("title", csl_first(csl, "title")),
        ("journal" if entry_type == "article" else "booktitle", csl_first(csl, "container-title")),
        ("year", year),
        ("volume", str(csl.get("volume", ""))),
        ("number", str(csl.get("issue", ""))),
        ("pages", str(csl.get("page", "")).replace("-", "--") or ("Article " + str(csl["article-number"]) if csl.get("article-number") else "")),
        ("publisher", str(csl.get("publisher", ""))),
        ("doi", doi),
    ]
    lines = ["@" + entry_type + "{" + ascii_lower(first) + year + ","]
    for name, value in fields:
        if value:
            lines.append("  " + name + " = {" + value + "},")
    lines.append("}")
    return "\n".join(lines)


for doi in sys.argv[1:]:
    print(entry(doi))
    print()
