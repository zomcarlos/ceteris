---
name: lt-literature-review
description: Use in Phase 3 to search real papers via OpenAlex/Crossref/Zotero, curate paper/refs.bib with DOI/URL, and synthesize gaps in 02_lit_matrix.md.
phase: 3
subagent: research-agent
---

# LT — Literature & Bibliography

## Objective
Build a verified bibliography in `paper/refs.bib` and a structured comparative literature matrix in `artifacts/02_lit_matrix.md` using exclusively auditable academic sources.

## Required Inputs
- `STATE.md` (`gate_1_design == "APPROVED"`)
- `artifacts/01_design.md`
- Domain skills listed in `active_domains`

## Procedure
1. Read `STATE.md` and refuse execution if `gate_1_design != "APPROVED"`.
2. Retrieve seminal and frontier references via `ceteris search` / `python3 tools/query_openalex.py` (OpenAlex/Crossref) and/or a local Zotero library when available.
3. Verify every selected reference: exact title, authors, publication year, journal/working-paper series, and a mandatory verifiable `doi` or institutional `url`.
4. Store clean, deduplicated entries in `paper/refs.bib` with standardized lowercase ASCII keys (`lastnameyearword`).
5. Populate `artifacts/02_lit_matrix.md` grouped by methodological/theoretical strand, contrasting data, identification strategy, key findings, and the exact gap addressed by the paper.

## Rules and Constraints
- Never insert any entry into `paper/refs.bib` from memory without querying OpenAlex, Crossref, or local Zotero.
- Never keep entries in `paper/refs.bib` lacking both `doi` and `url`.
- Never draft prose for `paper/sections/02_lit.tex` during Phase 3.

## Output Format
- Target files: `paper/refs.bib` and `artifacts/02_lit_matrix.md`.
- Required structure in `02_lit_matrix.md`: comparative table (`BibTeX Key | Year | Venue | Method / Data | Main Finding | Gap / Relation | DOI / URL`) followed by `## Gap Synthesis`.

## Completion Criteria
- Every key in `artifacts/02_lit_matrix.md` exists in `paper/refs.bib` with a valid `doi` or `url` and covers both methodological and substantive literature for the topic.
