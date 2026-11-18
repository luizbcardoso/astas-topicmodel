# References and citations (ABNT, latest editions)

## Which sources are allowed

- **Papers only with a DOI** found on Crossref or on the publisher page. Never invent or guess a DOI.
- **arXiv preprint** (with its arXiv DOI, 10.48550/arXiv.…) only when the paper has no other DOI.
- A paper without any DOI is replaced by one that has.
- **Non-paper sources** (software documentation, specifications, laws, institutional pages) are allowed for what they define. They keep their real date. When no date can be found, use the current year (2026). Never "[20--]".
- Cite only what supports the sentence. Do not add an early citation just to back the first line.

## How to verify

```bash
curl -s "https://api.crossref.org/works/<DOI>" | python3 -c "import json,sys; m=json.load(sys.stdin)['message']; print(m['title'][0], m['author'][0]['family'], m['container-title'], m.get('volume'), m.get('issue'), m.get('page'), m['issued'])"
```

Check that the title, authors, venue, volume, issue, pages and year match the reference. Check that every reference is cited in the body (`scripts/check_prose.py` does this) and that every citation has a reference.

## Citations, NBR 10520:2023

- Mixed case inside and outside parentheses: (Rahm; Do, 2000), Rahm and Do (2000), (Smith et al., 2003), Kim et al. (2003).
- Acronyms of institutions stay upper case: (IBICT, 2026), (Open Archives Initiative, 2002).
- Two authors joined by a semicolon inside parentheses and by "and" in the text.

## References, NBR 6023:2025

In the paper's language. "Available at" / "Accessed on" in English, or "Disponível em" / "Acesso em" in Portuguese, whichever the journal asks for.

- **Journal article:** SURNAME, A. B.; SURNAME, C. Title: subtitle. **Journal**, v. 9, n. 1, p. 81-99, 2003. DOI: 10.xxxx/xxxx.
- **Electronic article with e-locator:** … **PLOS ONE**, v. 16, n. 1, e0243208, 2021. DOI: ….
- **Conference paper:** SURNAME, A. Title. In: CONFERENCE NAME, 9., 2010, City. **Proceedings** [...]. City: Publisher, 2010. p. 56-61. DOI: ….
- **Book:** SURNAME, A. **Title**: subtitle. City: Publisher, 2012. DOI: ….
- **Chapter:** SURNAME, A. et al. Title. In: EDITOR, A.; EDITOR, B. (ed.). **Book title**. City: Publisher, 2016. p. 87-90. DOI: ….
- **Preprint:** SURNAME, A.; SURNAME, B. **Title**. [*S. l.*]: arXiv, 2021. DOI: 10.48550/arXiv.xxxx. Available at: …. Accessed on: 14 Nov. 2026.
- **Software or web page:** INSTITUTION or AUTHOR. **Title**. [*S. l.*]: Publisher, 2026. Available at: URL. Accessed on: 14 Nov. 2026.
- **Law or regulation:** BRASIL. Ministério … Portaria nº 13, de 15 de fevereiro de 2006. Ementa. **Diário Oficial da União**: seção 1, Brasília, DF, n. 35, p. 15, 17 fev. 2006.

## Rules checked on the first paper (2026-11-16)

- **Event papers keep "[...]".** NBR 6023 (2018, kept in 2025) writes the proceedings title as **Anais** [...] or **Proceedings** [...]: the brackets stand for the rest of the proceedings title that is omitted. It is not a missing DOI. Model: SURNAME, A. Title. In: EVENT NAME, number., year, city. **Proceedings** [...]. City: Publisher, year. p. x-y. DOI: ….
- **City of the event only if it is known** (new in 2025). Take it from the DOI record (Crossref "event location"), not from memory; the first paper had Positano where Crossref and IEEE say Salerno.
- **Pages are consistent.** Every article, chapter and event paper has its pages (p. x-y), or its e-locator (e1058) when the journal is electronic. Online journals without pages (e.g. D-Lib Magazine) keep only volume, issue and year. The total number of pages of a whole book is optional in ABNT; add it to every book or to none, and only when the publisher page confirms it.
- **Websites and screenshots** used as a figure source get a reference: INSTITUTION. **Page title**. City: Publisher, year. Available at: URL. Accessed on: date.

More than three authors: first author followed by "et al." in both the citation and the reference. The list is in alphabetical order with one blank line between entries.
