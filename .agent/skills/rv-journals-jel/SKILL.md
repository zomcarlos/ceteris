---
name: rv-journals-jel
description: Use in Phase 1 to assign official AEA JEL codes, select primary and fallback target journals, and document formal submission limits.
phase: 1
subagent: research-agent
---

# RV — Journals & JEL Classification

## Objective
Assign accurate official AEA JEL codes and map a primary and fallback target journal aligned with the paper's language, methodological rigor, and scope.

## Required Inputs
- `STATE.md`
- Sections 1 and 2 of `artifacts/01_design.md` (produced by `or-advisor`).

## Procedure
1. Read `STATE.md` and verify `current_phase == 1`.
2. Assign 2 to 4 official AEA JEL codes in letter + two-digit format (e.g., `C22`, `D43`, `O13`, `Q41`), avoiding generic `00` placeholders.
3. Select 1 primary target journal and 1 fallback journal matched to `language` in `STATE.md`, thematic fit, and identification strength.
4. Record formal guidelines of the primary journal: word/page ceiling, abstract length limit, citation style (`natbib`/APA/Chicago/ABNT), and replication package requirements.
5. Complete Section 3 of `artifacts/01_design.md` and update `jel_codes` and `target_journal` in `STATE.md` (keeping `gate_1_design: "PENDING"`).

## Rules and Constraints
- Never invent non-existent JEL codes outside the official AEA taxonomy.
- Never change `gate_1_design` to `APPROVED` in `STATE.md`.

## Output Format
- Target files: `artifacts/01_design.md` (Section 3) and `jel_codes`/`target_journal` fields in `STATE.md`.
- Required structure in Section 3: JEL codes with official descriptions, primary journal + fit rationale, fallback journal, and formatting/size constraints.

## Completion Criteria
- All 3 sections of `artifacts/01_design.md` are complete without `TBD` entries and ready for human review at `gate_1_design`.
