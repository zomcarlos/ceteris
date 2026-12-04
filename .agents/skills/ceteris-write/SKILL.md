---
name: ceteris-write
description: Stage 4 of 5 — Draft paper/sections/*.tex one section at a time grounded in code/outputs and refs.bib, strip AI clichés via tools/check_ai_cliches.py, and insert surgical [HUMAN REWRITE] markers.
kind: stage
stage: 4
---

# Stage 4: Ceteris Write — Scientific Writing & Anti-AI Prose

## Objective
Draft concise, rigorous Economics LaTeX sections (`paper/sections/*.tex` and `paper/main.tex` abstract/title) one section at a time, strictly bound to `artifacts/`, `code/outputs/`, and `paper/refs.bib`, followed immediately by a mechanical anti-AI cliché cleanup and surgical `% [HUMAN REWRITE | reason: ...]` annotations for the researcher's own authorial voice.

## Required Inputs
- `STATE.md` (`stages.stage_3_analysis == "APPROVED"` and `integrity.empirical_check == "PASS"`, plus `language` and `active_domains`)
- `artifacts/01_design.md`, `02_lit_matrix.md`, `03_rigor_audit.md`, `04_data_lineage.md`
- `code/outputs/`, `paper/tables/`, `paper/figures/`, and `paper/refs.bib`
- Active domain skills in `.agents/skills/domain-*/SKILL.md`

## Procedure
1. Read `STATE.md` and `artifacts/03_rigor_audit.md`. If `stages.stage_3_analysis != "APPROVED"` or `integrity.empirical_check != "PASS"`, warn concisely (and strongly recommend running `ceteris-check` on empirical outputs before drafting numbers).
2. Load active domain skills (`active_domains`). Set `current_stage: 4` and `stages.stage_4_writing: "IN_PROGRESS"`.
3. **Interactive-First Intake:** Inspect `paper/sections/*.tex` to see which sections are still placeholder vs. drafted. If the researcher named a target section inline, work on it right away; otherwise propose the next undrafted section in canonical order (`01_intro.tex` -> `02_lit.tex` -> `03_method.tex` -> `04_results.tex` -> `05_conclusion.tex` -> `main.tex` abstract) and draft **one section per turn** unless asked otherwise.
4. **Drafting Canonical Economics Prose** (in `language` from `STATE.md`: `en-US` or `pt-BR`):
   - **Introduction (`01_intro.tex`):** sharp research question -> economic/empirical motivation -> design & data -> headline magnitudes -> marginal contribution vs. 3–5 core papers -> roadmap.
   - **Related Literature (`02_lit.tex`):** thematic organization by mechanism/method (never chronological author-by-paragraph summaries), closing on the exact gap.
   - **Empirical Strategy & Data (`03_method.tex`):** seamless link between institutional setting, data (`04_data_lineage.md`), and identification (`03_rigor_audit.md`), preserving verified formal math blocks from Stage 3.
   - **Results (`04_results.tex`):** economic magnitude before statistical significance, exact cross-references (`Table~\ref{...}`, `Figure~\ref{...}`), mechanisms, and robustness (including null findings and limits).
   - **Conclusion (`05_conclusion.tex`):** tight synthesis of findings, policy/regulatory implications strictly bounded by `Permitted Inferential Scope`, and honest limitations.
5. **Immediate Anti-AI Density & Human-Voice Pass (on the drafted section):**
   - Run `python3 tools/check_ai_cliches.py paper/sections/<section>.tex` to locate banned EN-US and PT-BR LLM expressions.
   - Strip filler transitions (*"it is worth noting"*, *"delve into"*, *"pivotal"*, *"tapestry"*, *"plays a fundamental role"*, *"vale ressaltar que"*, *"nesse sentido"*), break artificial three-item adjective lists, and cut generic throat-clearing openings without touching numbers, `\cite*` keys, or calibrated verbs.
   - Insert standardized LaTeX comments (hard cap: max 10 per section) at high-authorship passages (central thesis, economic intuition of identification, mechanism interpretation, closing argument) without deleting the draft:
     `% [HUMAN REWRITE | reason: <specific diagnosis and guiding prompt>]`
   - Re-run `python3 tools/check_ai_cliches.py` until exit code `0`.
6. When `pdflatex` and `bibtex` are installed, verify `paper/main.tex` compiles cleanly without undefined citations or LaTeX errors.
7. Update `## Current Focus` in `STATE.md` (listing completed sections and remaining `[HUMAN REWRITE]` markers).
8. **Human Voice & Manuscript Check:** Once all sections are drafted, guide the researcher to rewrite and remove every `% [HUMAN REWRITE ...]` tag in their own voice, run `ceteris-check` (Manuscript Check -> `integrity.manuscript_check: "PASS"`), and ask in chat to confirm `stage_4_writing: "APPROVED"` before moving to `ceteris-review`.

## Rules and Constraints
- Never cite any BibTeX key absent from `paper/refs.bib` or any number absent from `code/outputs/` and `paper/tables/`.
- Never use causal verbs when `Permitted Inferential Scope` in `artifacts/03_rigor_audit.md` is not `CAUSAL`.
- Hard cap of at most 10 `% [HUMAN REWRITE | reason: ...]` markers per section.
- Never silently delete existing `[HUMAN REWRITE]` markers without explicit researcher edits.
- Never mark `stage_4_writing: "APPROVED"` without explicit researcher confirmation in chat.

## Output Format
- Target files: `paper/sections/<section>.tex` and `paper/main.tex` (abstract/title when requested).
- Chat reply: concise numbered checklist of `[HUMAN REWRITE]` markers (`file:line` + sharp guiding prompt) and exact next step.

## Completion Criteria
- All sections compile cleanly in `paper/main.tex`, `python3 tools/check_ai_cliches.py` exits `0`, all `[HUMAN REWRITE]` tags are resolved by the researcher, `integrity.manuscript_check == "PASS"` via `ceteris-check`, and the researcher confirms `stage_4_writing: "APPROVED"`.
