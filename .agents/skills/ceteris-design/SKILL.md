---
name: ceteris-design
description: Stage 1 of 5 — Turn a raw research idea into a falsifiable economics research question, mechanism, marginal contribution, scope bounds, JEL codes, and target journal strategy in artifacts/01_design.md.
kind: stage
stage: 1
---

# Stage 1: Ceteris Design — Question, Scope, JEL & Target Journal

## Objective
Transform an initial economics topic into a falsifiable research question, explicit economic mechanism, clear marginal contribution, bounded scope, official AEA JEL codes, primary/fallback target journals, and recommended `active_domains` in `artifacts/01_design.md`.

## Required Inputs
- `STATE.md`
- Researcher's topic idea, setting, or notes (collected interactively if not yet provided).

## Procedure
1. Read `STATE.md` and inspect `artifacts/01_design.md`. Set `current_stage: 1` and `stages.stage_1_design: "IN_PROGRESS"` when starting substantive work.
2. **Interactive-First Intake:** Absorb any idea/notes already in `STATE.md` or the user's message. If essential details are missing (phenomenon, unit of analysis, institutional setting/time window, or outcome variable), ask **1–3 concise, focused questions** before drafting.
3. **Research Question & Mechanism:**
   - Formulate a testable empirical relation or deducible theoretical proposition, removing vague or purely normative wording.
   - State the primary economic mechanism (agents, incentives, constraints, expected comparative statics) alongside at least one plausible rival explanation.
   - Define the exact 3-line marginal contribution relative to anchor literature strands (new data, identification strategy, theoretical mechanism, or reconciling conflicting findings).
   - List explicit out-of-scope boundaries to prevent downstream scope creep.
4. **Journals, JEL & Domain Selection:**
   - Assign 2 to 4 official AEA JEL codes (`letter + two digits`, e.g., `C22`, `D43`, `O13`, `Q41`; avoid generic `00` placeholders).
   - Select 1 primary target journal and 1 fallback journal matched to `language`, thematic fit, and expected identification strength, recording formal limits (word/page ceiling, abstract length, citation style, replication package rules).
   - Recommend up to 2 installed domain skills for `active_domains` (`TE`, `EM`, `DV`, `EI`, or any installed `domain-*` skill).
5. Write `artifacts/01_design.md` (all 3 sections complete, zero `TBD` placeholders, ~1,500 tokens max) and update `title`, `jel_codes`, `target_journal`, suggested `active_domains`, and `## Current Focus` in `STATE.md`.
6. **Conversational Approval:** Present a concise executive summary of `artifacts/01_design.md` and ask the researcher in chat whether to adjust anything or approve Stage 1 (`stage_1_design: "APPROVED"`) and move to `ceteris-literature`. Only mark `"APPROVED"` after explicit confirmation.

## Rules and Constraints
- Do not finalize empirical questions lacking a unit of analysis, institutional setting/time window, or outcome variable.
- Do not fabricate citations or BibTeX keys in Stage 1 (reference broad literature strands only; verified bibliography happens in Stage 2).
- Never invent non-existent JEL codes outside the official AEA taxonomy.
- Never set `stages.stage_1_design: "APPROVED"` without explicit researcher confirmation in chat.

## Output Format
- Target files: `artifacts/01_design.md` and metadata fields in `STATE.md`.
- Required structure in `artifacts/01_design.md`:
  - `## 1. Research Question and Hypotheses` (central question, $H_1$, rival hypothesis, economic mechanism)
  - `## 2. Marginal Contribution and Scope` (anchor literature, 3-line marginal contribution, out-of-scope bounds, recommended `active_domains`)
  - `## 3. Target Journal and JEL Classification` (official JEL codes, primary + fallback journals, formatting/replication constraints)

## Completion Criteria
- `artifacts/01_design.md` contains zero `TBD` placeholders within ~1,500 tokens, `STATE.md` metadata is synced, and the researcher has confirmed approval of `stage_1_design` to proceed to `ceteris-literature`.
