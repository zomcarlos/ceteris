---
name: ceteris-recap
description: Recap exact paper progress, completed artifacts, open blockers or vetoes, and the next recommended Ceteris skill after long chats, context compaction, or switching AI tools.
kind: utility
---

# Ceteris Recap — Session Recovery & Next-Step Briefing

## Objective
Give the researcher an instant, accurate one-screen snapshot of where the paper stands, what has been completed, what remains pending or vetoed, and the exact next skill to invoke.

## Required Inputs
- `STATE.md`
- Current workspace files (`artifacts/01..06*.md`, `code/scripts/`, `code/outputs/`, `paper/refs.bib`, `paper/tables/`, `paper/figures/`, `paper/sections/*.tex`, `paper/submission/`)
- Optional: `git status --short` and `git log -n 5 --oneline`

## Procedure
1. Read `STATE.md` completely (frontmatter, `## Current Focus`, `## Locked Decisions`, and `## Integrity / Veto Log`).
2. Inspect the workspace non-destructively to verify real artifact progress:
   - Check which files in `artifacts/01_design.md` through `06_integrity_audit.md` are populated vs. still containing `TBD` placeholders.
   - Count BibTeX entries in `paper/refs.bib`, scripts in `code/scripts/`, outputs in `code/outputs/`, tables in `paper/tables/`, figures in `paper/figures/`, and drafted sections in `paper/sections/*.tex`.
   - Scan `paper/main.tex` and `paper/sections/*.tex` for remaining `% [HUMAN REWRITE ...]` / `% [REESCRITA HUMANA ...]` markers if in Stage 4 or 5.
   - Run `git status --short` and `git log -n 5 --oneline` when inside a Git repository to surface uncommitted work and recent milestones.
3. Cross-check `STATE.md` against observed files and flag any mismatch concisely (e.g., `artifacts/01_design.md` populated while `stage_1_design` is still `PENDING`).
4. Deliver a compact one-screen briefing in the researcher's chat language with:
   - Paper identity (`paper_id`, `title`, `language`, `target_journal`, `active_domains`).
   - 5-stage progress map (`1. design`, `2. literature`, `3. analysis`, `4. write`, `5. review`) + `empirical_check` and `manuscript_check` statuses.
   - Completed deliverables & key locked decisions.
   - Open blockers, active `VETO` items, or pending `[HUMAN REWRITE]` markers.
   - Single concrete **Next Step** naming the exact skill to run (e.g., `ceteris-analysis`, `ceteris-check`, or `ceteris-write`).

## Rules and Constraints
- Strictly **read-only**: never modify `STATE.md`, `artifacts/`, `code/`, or `paper/` during a recap.
- Keep the briefing concise and scannable (one screen); do not dump entire artifacts into chat.
- Always work when invoked bare (`/ceteris-recap`) with zero arguments.

## Output Format
- Chat output only (no file edits): structured summary containing Header, Stage Progress (`1/5`..`5/5`), Completed Deliverables, Open Blockers/Pending Items, and Recommended Next Action.

## Completion Criteria
- The researcher knows immediately what stage is active, what is done vs. pending, and the exact next skill or action to take.
