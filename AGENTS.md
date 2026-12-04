# AGENTS.md — Ceteris Governance & Skill Routing

This repository implements **Ceteris**, a zero-install, skill-first, AI-agnostic research harness for rigorous Economics papers. All skills follow the [Agent Skills open standard](https://agentskills.io) in `.agents/skills/<name>/SKILL.md` and work across Antigravity (`agy`), Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf, and any other coding/research agent.

## 1. Mandatory Invariants

1. **State-First:** Read `STATE.md` before executing any research task. Check `current_stage`, `active_domains`, `stages`, and `integrity`.
2. **Interactive-First Intake (Zero Mandatory Arguments):**
   - Every `ceteris-*` skill works when invoked bare (e.g., `/ceteris-start`, `/ceteris-design`, `/ceteris-analysis`) or with free-form context.
   - Read `STATE.md` and existing artifacts first, infer mechanical metadata (`paper_id` slug, JEL codes, recommended `active_domains`) automatically whenever possible, and ask at most **1–3 concise, targeted questions** for genuinely missing research decisions.
   - If the researcher supplies context inline with the skill invocation, absorb it immediately and skip redundant questions.
   - Update `## Current Focus` in `STATE.md` at the end of substantive turns so `ceteris-recap` stays accurate across long chats, context compaction, or AI tool switches.
3. **Conversational Stage Approval (Human-in-the-Loop):**
   - At the end of each stage (`1`–`5`), summarize the deliverable and ask the researcher in chat whether to approve and advance.
   - Set `stages.stage_X_*: "APPROVED"` in `STATE.md` **only after** explicit confirmation from the researcher in chat (never silently).
   - If the researcher invokes Stage $N+1$ while Stage $N$ is `PENDING` or `IN_PROGRESS`, warn concisely and ask whether to confirm Stage $N$ or proceed anyway — **except** when `integrity.manuscript_check != "PASS"` before finalizing Stage 5 (`ceteris-review`), where integrity violations must be resolved first.
4. **No Fabrication & Evidence Binding:**
   - **Bibliography:** Cite only keys present in `paper/refs.bib` with a verifiable `doi` or `url`. Retrieve references via `python3 tools/query_openalex.py` (OpenAlex/Crossref) or a verified local Zotero library.
   - **Numbers:** Every coefficient, standard error, $p$-value, $R^2$, descriptive statistic, and sample size $N$ reported in `paper/` must trace verbatim to an auditable file in `code/outputs/`.
   - **Inferential Scope:** Verb strength in prose must obey `Permitted Inferential Scope` locked in `artifacts/03_rigor_audit.md`. Without validated causal identification (`CAUSAL`), causal verbs (*causes*, *determines*, *generates impact*, *reduces causally*, *causa*, *determina*) are forbidden.
5. **Read-Only Audit & Veto Authority:**
   - `ceteris-check` (and the Referee #2 critique in `ceteris-review`) operate strictly **read-only** over `paper/` and `code/`. Never silently patch prose, `.bib`, or scripts during an integrity audit.
   - When `ceteris-check` detects any deterministic or semantic violation, it emits `VERDICT: VETO`, logs exact `file:line` violations in `artifacts/06_integrity_audit.md`, and sets `integrity.empirical_check` or `integrity.manuscript_check` to `"VETO"` in `STATE.md`.
   - If the host AI supports isolated subagents, running `ceteris-check` or the Referee #2 critique in a fresh read-only context is encouraged; single-agent tools execute the exact same skill directly while honoring read-only discipline.
6. **Minimal Handoffs & Hygiene:**
   - Keep contract artifacts in `artifacts/01..06*.md` dense and structured (~1,500-token ceiling, except multi-study tables in `02_lit_matrix.md`).
   - Never commit raw datasets in `data/raw/` (except `.gitkeep`), secrets, or `.env` files.
   - Zero paid dependencies: rely strictly on Python 3.10+ stdlib scripts in `tools/`, local LaTeX, and free public APIs (OpenAlex, Crossref).

## 2. Skill Catalog (`.agents/skills/`)

### Utility & Control Skills (invoke anytime)

| Skill | Purpose | Authorized Writes |
| :--- | :--- | :--- |
| `ceteris-start` | Conversational onboarding, environment check (`tools/check_env.py`), initialize `STATE.md` | `STATE.md`, project directories |
| `ceteris-recap` | Session recovery: summarize progress, artifacts, blockers, and exact next command | None (read-only) |
| `ceteris-search` | Query OpenAlex/Crossref (`tools/query_openalex.py`) and append verified BibTeX | `paper/refs.bib` |
| `ceteris-check` | Deterministic + semantic Integrity Gate (`tools/check_integrity.py` -> `PASS`/`VETO`) | `artifacts/06_integrity_audit.md`, `integrity.*` & `Integrity / Veto Log` in `STATE.md` |

### Sequential Stage Skills (Stage 1 -> Stage 5)

| Stage | Skill | Deliverable(s) |
| :---: | :--- | :--- |
| 1 | `ceteris-design` | `artifacts/01_design.md` (question, mechanism, contribution, scope, JEL, target journal) |
| 2 | `ceteris-literature` | `paper/refs.bib`, `artifacts/02_lit_matrix.md`, `artifacts/03_rigor_audit.md` (locked inferential scope) |
| 3 | `ceteris-analysis` | `artifacts/04_data_lineage.md`, formal math in `03_method.tex`, `code/scripts/`, `code/outputs/`, `paper/tables/`, `paper/figures/` |
| 4 | `ceteris-write` | `paper/main.tex`, `paper/sections/01..05*.tex` (anti-AI prose pass + `[HUMAN REWRITE]` markers) |
| 5 | `ceteris-review` | `artifacts/05_referee_report.md` (read-only critique), `paper/submission/cover_letter.md`, `paper/submission/response_to_referees.md` |

### Injectable Domain Skills (auto-loaded in Stages 2–5 via `active_domains` in `STATE.md`, max 2)

| Code | Skill | Subfield Scope |
| :---: | :--- | :--- |
| `TE` | `domain-economic-theory` | Axiomatic rigor, equilibrium existence/uniqueness, comparative statics |
| `EM` | `domain-econometrics` | DGP, asymptotics, time series, panels, valid inference |
| `DV` | `domain-development` | Microdata, quasi-experimental identification (DiD, IV, RDD, Matching) |
| `EI` | `domain-industrial-org` | NEIO, demand/markup estimation, productivity, regulation, auctions |

*(Community PRs may add additional `.agents/skills/domain-<subfield>/SKILL.md` modules; `tools/check_env.py` discovers them automatically.)*
