# Changelog

All notable changes to **Ceteris** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
