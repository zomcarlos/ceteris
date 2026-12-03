---
name: dn-dense-anti-ai-prose
description: Use in Phase 6 right after drafting a section to strip LLM clichés via check_ai_cliches.py and insert surgical [HUMAN REWRITE] markers.
phase: 6
subagent: writing-agent
---

# DN — Dense & Anti-AI Prose

## Objective
Eliminate boilerplate verbosity and LLM lexical clichés from LaTeX sections while preserving technical accuracy and delegating core economic arguments to the researcher's own voice.

## Required Inputs
- `STATE.md` (`gate_3_results == "APPROVED"`)
- Target section in `paper/sections/*.tex`
- `artifacts/03_rigor_audit.md`
- Output of `python3 tools/check_ai_cliches.py`

## Procedure
1. Read `STATE.md` and refuse execution if `gate_3_results != "APPROVED"`.
2. Run `python3 tools/check_ai_cliches.py <file.tex>` to locate banned EN-US and PT-BR LLM expressions.
3. Perform conservative mechanical cleanup:
   - Remove filler transitions (*"it is worth noting"*, *"delve into"*, *"pivotal"*, *"tapestry"*, *"plays a fundamental role"*, *"vale ressaltar que"*, *"nesse sentido"*).
   - Break artificial three-item adjective lists and generic throat-clearing opening paragraphs.
   - Verify that zero numerical values, `\cite*` keys, or scope-calibrated verbs were altered.
4. At high-authorship passages (central thesis in Introduction, economic intuition of identification, mechanism interpretation, and closing argument in Conclusion), insert standardized LaTeX comments without deleting the draft:
   `% [HUMAN REWRITE | reason: <specific diagnosis and guiding prompt for the author>]`
5. Re-run `python3 tools/check_ai_cliches.py <file.tex>` until zero mechanical clichés remain.

## Rules and Constraints
- Never rewrite the entire paper in loops or alter estimates, equations, or BibTeX keys.
- Hard cap of at most 10 `[HUMAN REWRITE]` markers per section.
- Never remove existing `[HUMAN REWRITE]` markers without explicit human edits, and never set `gate_human_voice: "COMPLETED"`.

## Output Format
- Target file: edited section in `paper/sections/*.tex` + concise numbered checklist in reply (max 10 items with `file:line` and a sharp guiding question).
- Required LaTeX marker format:
  `% [HUMAN REWRITE | reason: <short reason>]`

## Completion Criteria
- `python3 tools/check_ai_cliches.py <file.tex>` exits with code `0` and core authorial passages are marked with `% [HUMAN REWRITE | reason: ...]`.
