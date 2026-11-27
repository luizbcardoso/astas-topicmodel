"""Small BibTeX helpers shared by doi2bib.py and check_bib.py.

No dependencies beyond requests. The parser reads the subset of BibTeX
that these scripts write: @type{key, field = {value}, ...}.
"""
import re
import time

import requests

HEADERS = {"User-Agent": "springer-latex-skill/1.0 (reference check)"}


def parse_bib(text):
    """Return a list of dicts with 'type', 'key' and lower-case field names."""
    entries = []
    pos = 0
    while True:
        start = text.find("@", pos)
        if start < 0:
            break
        brace = text.find("{", start)
        entry_type = text[start + 1:brace].strip().lower()
        depth = 0
        end = brace
        for end in range(brace, len(text)):
            if text[end] == "{":
                depth += 1
            elif text[end] == "}":
                depth -= 1
                if depth == 0:
                    break
        body = text[brace + 1:end]
        pos = end + 1
        if entry_type in ("comment", "preamble", "string"):
            continue
        key, _, rest = body.partition(",")
        entry = {"type": entry_type, "key": key.strip()}
        for name, value in split_fields(rest):
            name = name.lower()
            if name in ("key", "type"):
                # BibTeX fields that would clash with the entry's own key and type.
                name = "field_" + name
            entry[name] = value
        entries.append(entry)
    return entries


def split_fields(body):
    """Yield (name, value) pairs from 'name = {value}, ...'."""
    i = 0
    while i < len(body):
        match = re.match(r"\s*,?\s*([A-Za-z_-]+)\s*=\s*", body[i:])
        if not match:
            break
        name = match.group(1)
        i += match.end()
        if body[i] == "{":
            depth = 0
            for j in range(i, len(body)):
                if body[j] == "{":
                    depth += 1
                elif body[j] == "}":
                    depth -= 1
                    if depth == 0:
                        break
            value = body[i + 1:j]
            i = j + 1
        else:
            match = re.match(r'"([^"]*)"|([^,\s]+)', body[i:])
            value = match.group(1) or match.group(2)
            i += match.end()
        yield name, " ".join(value.split())


def fetch_csl(doi):
    """CSL-JSON metadata from doi.org (works for Crossref and DataCite DOIs)."""
    url = "https://doi.org/" + doi
    headers = dict(HEADERS)
    headers["Accept"] = "application/vnd.citationstyles.csl+json"
    for attempt in range(3):
        try:
            response = requests.get(url, headers=headers, timeout=30)
        except requests.RequestException:
            time.sleep(2)
            continue
        if response.status_code == 200:
            try:
                return response.json()
            except ValueError:
                return None
        if response.status_code == 404:
            return None
        time.sleep(2)
    return None


def csl_year(csl):
    # The print (issue) year is the one APA cites; online-first comes earlier.
    for field in ("published-print", "issued", "published-online", "created"):
        parts = csl.get(field, {}).get("date-parts") or [[None]]
        if parts[0] and parts[0][0]:
            return str(parts[0][0])
    return ""


def csl_first(csl, field):
    value = csl.get(field, "")
    if isinstance(value, list):
        value = value[0] if value else ""
    return str(value)


def plain(text):
    """Lower-case letters and digits only, for loose comparison of titles."""
    text = re.sub(r"\\[a-zA-Z]+|[{}$\\]", "", text)
    return re.sub(r"[^a-z0-9]", "", text.lower())
