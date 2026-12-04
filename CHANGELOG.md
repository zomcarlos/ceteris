# Changelog

All notable changes to **Ceteris** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-12-04

### Added
- **Agent Skills Open Standard & Multi-AI Entrypoints:** Migrated canonical skills to `.agents/skills/` with zero-duplication entrypoints for Antigravity (`AGENTS.md`), Claude Code (`CLAUDE.md` + `.claude/skills` symlink), Gemini CLI (`GEMINI.md`), and GitHub Copilot (`.github/copilot-instructions.md`).
- **Session Recovery Skill (`ceteris-recap`):** Read-only one-screen briefing over `STATE.md`, artifacts, outputs, and git status to recover context after long chats, compaction, or AI tool switches.
- **Interactive-First Intake & Conversational Approvals:** Every `ceteris-*` skill accepts zero upfront arguments, asks at most 1–3 focused questions for missing inputs, infers mechanical metadata automatically, and confirms stage transitions in chat.
- **Zero-Install Standalone Scripts:** Added `tools/check_integrity.py` and `tools/check_env.py`, plus `--append INDEX --bib PATH` with DOI deduplication in `tools/query_openalex.py`.

### Changed
- Consolidated 17 micro-skills, 8 legacy workflows, and 6 CLI subcommands into 9 linear/utility skills (`ceteris-start`, `ceteris-recap`, `ceteris-search`, `ceteris-check`, `ceteris-design`, `ceteris-literature`, `ceteris-analysis`, `ceteris-write`, `ceteris-review`) and 4 injectable domain skills (`domain-economic-theory`, `domain-econometrics`, `domain-development`, `domain-industrial-org`).
- Simplified `STATE.md` to a contiguous 5-stage schema (`current_stage: 1..5`, `stages:`, `integrity:`, `## Current Focus`).

### Removed
- Removed the hybrid Python CLI wrapper (`ceteris/` package and `pyproject.toml`) and legacy Antigravity-only `.agent/` directory; no `pip install` step is required.

## [0.2.0] - 2026-12-03

### Added
- Bilingual researcher handbooks (`HANDBOOK.md` in EN-US and `HANDBOOK.pt-BR.md` in PT-BR) detailing every phase, gate, and step-by-step Antigravity CLI (`agy`) usage.

### Changed
- Standardized all 17 skill directory slugs, YAML frontmatter, 6 required contract headings (`Objective`, `Required Inputs`, `Procedure`, `Rules and Constraints`, `Output Format`, `Completion Criteria`), 8 workflow filenames, governance files, artifact templates, CLI outputs, and contribution templates to English as the primary canonical language (retaining `pt-BR` manuscript and `[REESCRITA HUMANA]` backward-compatible support).

## [0.1.0] - 2026-12-01

### Added
- **Artifact-Driven Pipeline (RFC-001):** `AGENTS.md`, `.agent/rules/core.md`, explicit state machine `STATE.md`, six phase handoff contracts in `artifacts/01..06*.md`, compilable Economics LaTeX base (`paper/main.tex`), and 8 Antigravity workflows (`.agent/workflows/`).
- **13 Core Process & Veto Skills:** `OR`, `RV`, `LT`, `RG`, `DD`, `MT`, `CD`, `VZ`, `EC`, `DN`, `RE`, `SB`, and `IN` (deterministic binary PASS/VETO integrity gate).
- **4 Domain Skills:** `TE` (Economic Theory), `EM` (Econometrics), `DV` (Development & Applied Microeconometrics), and `EI` (Industrial Organization & Regulation).
- **Zero-Cost Deterministic Tools (`tools/`):** `check_bib.py`, `query_openalex.py` (OpenAlex + Crossref fallback), and `check_ai_cliches.py` (PT-BR & EN-US).
- **Ceteris CLI Wrapper (RFC-002):** stdlib-only `ceteris` package (`init`, `status`, `check`, `search`, `skills list|validate`, `doctor`) installable via `pip install -e .`.
- **Open-Source Infrastructure & CI:** `examples/veto-demo/` regression fixture, GitHub Actions workflow (`.github/workflows/ci.yml`), bilingual READMEs, MIT license, and contribution templates for community Domain Skills.
