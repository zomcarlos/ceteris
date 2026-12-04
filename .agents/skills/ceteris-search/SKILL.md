---
name: ceteris-search
description: Search real academic literature via free OpenAlex and Crossref APIs (tools/query_openalex.py), verify DOIs, and append deduplicated BibTeX entries to paper/refs.bib.
kind: utility
---

# Ceteris Search — Verified Bibliography Lookup

## Objective
Query free academic APIs (OpenAlex and Crossref) via `tools/query_openalex.py` to find real papers or resolve exact DOIs, and cleanly append verified, deduplicated BibTeX entries to `paper/refs.bib`.

## Required Inputs
- Search query terms or exact DOI (if omitted when invoking `/ceteris-search`, ask the researcher for topic keywords, author/year, or DOI in one short line).
- `paper/refs.bib` (for DOI deduplication when appending).

## Procedure
1. **Interactive-First Intake:** If the researcher passed keywords or a DOI inline, run the lookup immediately. If invoked bare (`/ceteris-search`), ask one brief question: what topic/keywords, author+year, or DOI to search.
2. Execute the deterministic lookup script:
   - Keyword search: `python3 tools/query_openalex.py --query "<terms>" --limit 5`
   - Exact DOI lookup: `python3 tools/query_openalex.py --doi "<doi>"`
3. Present the numbered verified results (title, authors, year, venue, citation count, DOI) concisely to the researcher.
4. When the researcher selects one or more result indices to add (or explicitly asks to add an exact DOI), append programmatically with DOI deduplication:
   - `python3 tools/query_openalex.py --query "<terms>" --limit 5 --append <INDEX> --bib paper/refs.bib` (or `--doi "<doi>" --append 1 --bib paper/refs.bib`).
5. Confirm the exact BibTeX key(s) added to `paper/refs.bib` (or report if skipped as an existing DOI duplicate).

## Rules and Constraints
- Never fabricate BibTeX entries, authors, publication years, venues, or DOIs from model memory.
- Never write an entry to `paper/refs.bib` lacking both `doi` and `url`.
- Rely strictly on `tools/query_openalex.py` (or a verified local Zotero export provided by the researcher); never require paid API keys.

## Output Format
- Chat output: numbered markdown list of verified works with DOIs.
- Target file (when appending): `paper/refs.bib` with clean lowercase ASCII keys (`lastnameyearword`) and verifiable `doi`/`url`.

## Completion Criteria
- Every reference presented or appended comes verbatim from OpenAlex/Crossref output, has a verifiable `doi` or `url`, and introduces zero duplicate DOIs in `paper/refs.bib`.
