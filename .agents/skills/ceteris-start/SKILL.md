---
name: ceteris-start
description: Start or reset a Ceteris economics paper project interactively. Checks environment (Python, Git, LaTeX, skills) and initializes STATE.md with minimal questions.
kind: utility
---

# Ceteris Start — Onboarding & Environment Check

## Objective
Initialize or reset a paper workspace conversationally, verify local tooling with `tools/check_env.py`, ensure required folders exist, and populate `STATE.md` without requiring upfront CLI flags.

## Required Inputs
- None required upfront (works when invoked bare as `/ceteris-start` or with an initial research idea).
- Existing `STATE.md` (if present) and local environment checked via `python3 tools/check_env.py`.

## Procedure
1. Run `python3 tools/check_env.py` (or `--skip-network` if offline) silently to verify Python >= 3.10, Git, optional LaTeX (`pdflatex`/`latexmk`), and `.agents/skills/` integrity. Report only warnings or failures concisely.
2. Read `STATE.md` if it already exists. If it already holds an active non-template paper (`title != "TBD"`), ask whether to resume (suggest `ceteris-recap`) or reset for a new paper before overwriting anything.
3. **Interactive-First Intake:** Absorb any details the researcher already supplied inline. For genuinely missing items, ask **at most 3 brief questions in one short turn**:
   - Provisional topic or working title of the paper?
   - Manuscript language (`en-US` or `pt-BR`, default `en-US`)?
   - Optional: target journal or subfield (`TE` Theory, `EM` Econometrics, `DV` Development/Applied Micro, `EI` Industrial Organization) — can be left for `ceteris-design`.
4. Automatically infer mechanical fields:
   - Generate a clean lowercase ASCII `paper_id` slug (e.g., `rural-credit-2026`).
   - Suggest up to 2 `active_domains` when the topic clearly maps to installed domain skills; otherwise leave `[]` for `ceteris-design`.
5. Ensure the required repository directories exist (`artifacts/`, `data/raw/`, `code/scripts/`, `code/outputs/`, `paper/sections/`, `paper/tables/`, `paper/figures/`, `paper/submission/`).
6. Write the initialized `STATE.md` with `current_stage: 1`, all `stages.*` set to `"PENDING"`, `integrity.*` set to `"PENDING"`, and `## Current Focus` pointing to `ceteris-design`.
7. Confirm setup in a concise summary and invite the researcher to run `ceteris-design` whenever ready.

## Rules and Constraints
- Never demand upfront flags or force a long multi-field questionnaire.
- Never overwrite an active paper's `STATE.md` or existing `artifacts/` without explicit researcher confirmation.
- Never assign more than 2 codes in `active_domains` or invent domain codes not installed in `.agents/skills/domain-*`.

## Output Format
- Target file: `STATE.md` (plus missing project directories created if needed).
- Chat summary: environment check verdict, initialized metadata (`paper_id`, `language`, `active_domains`), and direct prompt to invoke `ceteris-design`.

## Completion Criteria
- `python3 tools/check_env.py --skip-network` passes (`DOCTOR RESULT: HEALTHY`), `STATE.md` reflects the researcher's paper metadata, and `## Current Focus` points to `ceteris-design`.
