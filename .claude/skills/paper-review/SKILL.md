---
name: paper-review
description: Run an examining-committee review of a paper draft with three examiner agents (methodology, writing, figures), verify their findings and revise. Use when reviewing or revising paper/*.md or any methodology write-up meant for publication. The writing rules themselves live in the academic-writing skill.
---

# Examining committee

The rules a draft must follow are in the **academic-writing** skill (style, structure, references) and the **pipeline-coding** skill (figures and code behind the numbers). This skill only runs the review.

## Loop

1. Write or revise the draft with the academic-writing skill, and run `.claude/skills/academic-writing/scripts/check_prose.py` on it.
2. Launch the three examiner agents in parallel (`.claude/agents/`), each given the draft path and any new feedback from Luiz:
   - `examiner-methodology`: facts against docs and data, soundness, threats to validity, citations.
   - `examiner-writing`: story, grandma test, template and ABNT, language.
   - `examiner-figures`: every figure, table and diagram readable and necessary at print size.
   If the custom agent types are not available in the session, use general-purpose agents told to read and follow the matching `.claude/agents/*.md` file.
3. Verify each finding yourself against code, docs and data before acting. Examiners can be wrong.
4. Revise, then run a second round only on what changed.
5. Commit paper text and figure or code changes separately (no push).
6. When Luiz gives new general feedback, add it to the academic-writing skill (or pipeline-coding, for code) and to memory, not here.

## Lessons from past reviews

- **First pipeline paper, round 1 (2026-11-14).** The draft failed the grandma test, depended on the larger dissertation, had dense tables and an 11-figure budget. Luiz asked for plain language, standalone framing and use case and domain UML.
- **Round 2.** The introduction opened with a student's point of view. The abstract had parentheses and jargon (ETL, tool names, acronyms). The prose was full of colons and dashes, and the citations used the old upper-case ABNT style. The activity diagram was too large, and a Mermaid use case was not recognized as one. Fixed by rendering all UML with matplotlib and turning the concept map into the graphical abstract.
- **Round 3 (2026-11-15/16).**
  - The paper was retold as a discovery story.
  - "Embargo" was replaced by evidence-level wording.
  - References were limited to papers with verified DOIs.
  - The introduction now opens with context, using Luiz's own model sentence. An explanatory padding of it was rejected, and so was an early citation that did not need to be there.
  - The objectives are stated as "The general objective…".
  - The conclusion opens with an overview in achieved numbers.
  - Repeated words were varied.
  - A supervision figure was replaced by a text overview and a keyword comparison by language.
- **Examiners.** They caught real errors: a library named in the docs but not used by the code, a wrong example, an overstated claim. They also made wrong ones, such as calling a doc unfixed when it had already been fixed. Always verify.
