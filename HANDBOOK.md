# Ceteris Researcher Handbook (EN-US)

[Versão em Português (PT-BR)](HANDBOOK.pt-BR.md) | [Repository README](README.md)

This handbook explains how to take an Economics research paper from raw idea to journal-ready submission using **Ceteris** inside **any AI coding/research agent** (Antigravity `agy`, Claude Code, OpenAI Codex, Gemini CLI, Cursor, Windsurf, GitHub Copilot, or any chat agent with file access).

---

## 1. Mental Model: Zero Install, Skill-First, Any AI

Ceteris has **no CLI to install** and **no paid APIs**. Everything lives in the repository:
- **`AGENTS.md`** (mirrored via `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`): mandatory anti-hallucination and methodological invariants.
- **`.agents/skills/`** (symlinked at `.claude/skills`): 9 user-invocable `ceteris-*` skills + 4 injectable `domain-*` skills (`TE`, `EM`, `DV`, `EI`), following the [Agent Skills open standard](https://agentskills.io).
- **`STATE.md`**: lightweight state machine tracking your current stage (`1`–`5`), active domain modules, approvals, integrity checks, and `## Current Focus`.
- **`tools/`**: standalone Python 3.10+ standard-library scripts invoked automatically by the skills for deterministic checks (`check_env.py`, `query_openalex.py`, `check_integrity.py`, `check_bib.py`, `check_ai_cliches.py`).

### How Skills Interact With You (Interactive-First Intake)
You **never** need to pass flags or fill out long upfront forms:
- Invoke any skill bare (e.g., `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`) or attach free-form notes inline.
- The AI reads `STATE.md` and existing artifacts first, automatically infers mechanical fields (`paper_id`, JEL codes, recommended domains), and asks **at most 1–3 brief questions** for genuinely missing decisions.
- At the end of each stage, the AI summarizes the deliverable and asks in chat whether to approve and advance — updating `STATE.md` only after your explicit confirmation.
- Anytime a chat gets long, after `/compact`, or when switching to a different AI tool, invoke **`ceteris-recap`** for an immediate one-screen briefing.

---

## 2. How to Invoke Skills Across AI Tools

| AI Tool | Invocation Syntax |
| :--- | :--- |
| **Antigravity (`agy`)** | `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`, ... |
| **Claude Code** | `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`, ... |
| **OpenAI Codex CLI** | `$ceteris-start` / `/ceteris-start` or ask *"Run `ceteris-start`"* |
| **Gemini CLI** | `/ceteris-start` or ask *"Run `ceteris-start`"* |
| **Cursor / Windsurf / Copilot / Other** | Write in chat: *"Run `ceteris-design` following `AGENTS.md`"* |

---

## 3. End-to-End 5-Stage Paper Workflow

```text
ceteris-start
   │
   ▼
Stage 1: ceteris-design      ──► artifacts/01_design.md               ──► Chat approval
   │
   ▼
Stage 2: ceteris-literature  ──► paper/refs.bib, 02_lit_matrix.md,    ──► Chat approval
   │                             artifacts/03_rigor_audit.md (locked scope)
   ▼
Stage 3: ceteris-analysis    ──► 04_data_lineage.md, code/,           ──► ceteris-check (Empirical)
   │                             paper/tables/, paper/figures/            + Chat approval
   ▼
Stage 4: ceteris-write       ──► paper/sections/01..05*.tex           ──► Resolve [HUMAN REWRITE]
   │                             (cliché-free + voice markers)            + ceteris-check (Manuscript)
   ▼
Stage 5: ceteris-review      ──► 05_referee_report.md,                ──► Final ceteris-check (if edited)
                                 paper/submission/*                       + Chat approval
```

*(Invoke `ceteris-recap` anytime to recover context, or `ceteris-search` anytime to add verified references to `paper/refs.bib`.)*

---

## 4. Detailed Stage & Skill Guide

### Setup: `ceteris-start`
- **When to run:** Once at the start of a new paper (or to reset the template).
- **What it does:** Runs `python3 tools/check_env.py` to check Python, Git, optional LaTeX, and skills; asks 2–3 quick questions (working idea, language `en-US`/`pt-BR`, optional journal/subfield); generates `paper_id`, creates any missing folders, and writes `STATE.md`.
- **Next step:** `ceteris-design`.

### Anytime Utility: `ceteris-recap`
- **When to run:** After a break, after `/compact`, mid-stage when lost, or when opening the repo in another AI tool.
- **What it does:** Strictly read-only. Reads `STATE.md`, scans `artifacts/`, `code/outputs/`, `paper/`, and `git status`, then prints a 1-screen briefing: progress (`[X/5]`), completed artifacts, active vetoes or `[HUMAN REWRITE]` markers, and the exact next skill to run.

### Anytime Utility: `ceteris-search`
- **When to run:** Whenever you need verified literature or want to add a known DOI to `paper/refs.bib`.
- **What it does:** Runs `python3 tools/query_openalex.py` (OpenAlex with Crossref fallback) and appends deduplicated BibTeX entries (`--append INDEX --bib paper/refs.bib`) with verifiable `doi`/`url`.

### Anytime Utility: `ceteris-check` (Integrity Gate)
- **When to run:** Required at two checkpoints — after Stage 3 (**Empirical Check**) and after Stage 4 / human rewrite (**Manuscript Check**), plus after any substantive Stage 5 revision.
- **What it does:** Strictly **read-only** over `paper/` and `code/`. Runs `python3 tools/check_integrity.py` plus semantic verification of:
  1. **Bibliography:** zero orphan `\cite*` keys, every cited entry has `doi` or `url`.
  2. **Numerical Evidence Binding:** every reported number in `.tex` and `paper/tables/` matches `code/outputs/` verbatim.
  3. **Inferential Scope:** verb strength matches `Permitted Inferential Scope` locked in `artifacts/03_rigor_audit.md`.
  4. **Pending Markers & Clichés:** zero `[HUMAN REWRITE]`, `[REESCRITA HUMANA]`, `TBD`, or flagged EN-US/PT-BR AI clichés.
- **Outcome:** Writes `artifacts/06_integrity_audit.md` and sets `integrity.empirical_check` or `integrity.manuscript_check` in `STATE.md` to `"PASS"` or `"VETO"`. Any single violation triggers `VETO` with exact `file:line` pointers.

---

### Stage 1: `ceteris-design`
- **Purpose:** Lock a falsifiable research question, economic mechanism, rival explanation, 3-line marginal contribution, explicit out-of-scope bounds, 2–4 official AEA JEL codes, primary + fallback target journals, and up to 2 `active_domains` (`TE`, `EM`, `DV`, `EI`).
- **Output:** `artifacts/01_design.md` + metadata in `STATE.md`.
- **Exit condition:** Confirm approval in chat -> `stage_1_design: "APPROVED"`.

### Stage 2: `ceteris-literature`
- **Purpose:** Curate a verified bibliography and audit your methodology *before* writing code.
- **Active domains loaded:** Up to 2 domain modules from `active_domains` (`TE`, `EM`, `DV`, `EI`).
- **Outputs:**
  - `paper/refs.bib` (100% verified via OpenAlex/Crossref or local Zotero).
  - `artifacts/02_lit_matrix.md` (comparative matrix by strand + Gap Synthesis).
  - `artifacts/03_rigor_audit.md` (baseline equation/model, validity threats, SE clustering, robustness plan, and binding **`Permitted Inferential Scope`**: `CAUSAL`, `CONDITIONAL_ASSOCIATION`, `DESCRIPTIVE_PREDICTIVE`, or `THEORETICAL_DEDUCTIVE`).
- **Exit condition:** Confirm approval in chat -> `stage_2_literature: "APPROVED"`.

### Stage 3: `ceteris-analysis`
- **Purpose:** Execute data documentation, formal mathematical derivations (when applicable), reproducible econometric scripts, and publication tables/figures iteratively inside one flexible stage.
- **Outputs:**
  - `artifacts/04_data_lineage.md` (sources, filters, deflators, variable dictionary).
  - Verified formal math blocks in `paper/sections/03_method.tex` (when applicable).
  - Numbered reproducible scripts in `code/scripts/` exporting auditable `.csv`/`.json`/`.log` outputs to `code/outputs/`.
  - Programmatically generated `booktabs` tables in `paper/tables/` and vector figures in `paper/figures/`.
- **Exit condition:** Run `ceteris-check` (`integrity.empirical_check: "PASS"`) and confirm approval in chat -> `stage_3_analysis: "APPROVED"`.

### Stage 4: `ceteris-write`
- **Purpose:** Draft the manuscript in `paper/sections/01_intro.tex` through `05_conclusion.tex` (plus `paper/main.tex` abstract) one section per turn, in `en-US` or `pt-BR`.
- **Built-in anti-AI pass:** Immediately after drafting each section, the skill runs `python3 tools/check_ai_cliches.py`, strips filler transitions, checks inferential verb strength against `03_rigor_audit.md`, and inserts up to 10 surgical `% [HUMAN REWRITE | reason: ...]` comments marking high-authorship passages for you to rewrite in your own voice.
- **Researcher action:** Rewrite each marked passage in your own voice and delete the `% [HUMAN REWRITE ...]` comment lines.
- **Exit condition:** Clean `pdflatex`+`bibtex` compile (if installed), run `ceteris-check` (`integrity.manuscript_check: "PASS"`), and confirm approval in chat -> `stage_4_writing: "APPROVED"`.

### Stage 5: `ceteris-review`
- **Hard prerequisite:** `integrity.manuscript_check == "PASS"`.
- **Step A (Referee #2):** Read-only hostile peer review written to `artifacts/05_referee_report.md` with Major (`M1..Mk`) and Minor (`m1..mj`) objections and concrete mitigations. If you edit the paper to address objections, re-run `ceteris-check` before Step B.
- **Step B (Submission Package):** Journal formatting & blind-copy checklist, point-by-point `paper/submission/response_to_referees.md`, and concise 1-page `paper/submission/cover_letter.md`.
- **Exit condition:** Confirm approval in chat -> `stage_5_submission: "APPROVED"`.

---

## 5. Domain Modules (`active_domains` in `STATE.md`)

Select up to **2** domain codes in `STATE.md` (e.g., `active_domains: ["DV", "EM"]`) to inject subfield checklists across Stages 2–5:
- **`TE` (`domain-economic-theory`):** Primitives, assumptions, equilibrium existence/uniqueness, proofs, comparative statics.
- **`EM` (`domain-econometrics`):** DGP, moment conditions, asymptotics, time series/panel diagnostics, clustering/wild bootstrap.
- **`DV` (`domain-development`):** Staggered DiD (Callaway-Sant'Anna/Sun-Abraham), IV relevance/exclusion, RDD manipulation/bandwidths, survey weights.
- **`EI` (`domain-industrial-org`):** Market definition, rejecting naive SCP regressions, demand/BLP endogeneity, TFPQ vs. TFPR, regulation & auctions.

Want to add a new subfield (e.g., Macroeconomics `MA`, Finance `FN`, Public Economics `EP`)? Follow [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 6. Troubleshooting & Tips

- **Lost track after a long session?** Run `ceteris-recap` — never rely on chat scrollback alone.
- **`ceteris-check` returned `VETO`?** Open `artifacts/06_integrity_audit.md` for exact `file:line` violations. Fix the underlying `.tex`, `refs.bib`, or script (using `ceteris-search`, `ceteris-analysis`, or `ceteris-write`), then run `ceteris-check` again.
- **LaTeX compilation check:** Run from `paper/`:
  ```bash
  pdflatex -interaction=nonstopmode main.tex && bibtex main && pdflatex -interaction=nonstopmode main.tex
  ```
- **Manual script execution (optional / CI):**
  - `python3 tools/check_env.py --skip-network`
  - `python3 tools/check_integrity.py`
  - `python3 tools/query_openalex.py --query "staggered difference in differences" --limit 5`
