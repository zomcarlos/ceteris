# AGENTS.md — Multi-Agent Governance and Routing (Ceteris)

This repository implements an **Artifact-Driven Multi-Agent Pipeline** for rigorous economic research and academic writing. Mandatory runtime invariants live in `.agent/rules/core.md`.

## 1. Global Invariants
1. **State-First:** every agent or subagent must read `STATE.md` before executing any task and refuse execution if the prerequisite gate is not `APPROVED` (or `PASS` for automated gates). No agent may set a human gate to `APPROVED` or `COMPLETED` — those transitions belong exclusively to the researcher.
2. **No Fabrication:** strictly forbidden to invent BibTeX keys, DOIs, URLs, descriptive statistics, regression coefficients, standard errors, $p$-values, sample sizes, or unverified mathematical proofs.
3. **Minimal Handoffs:** artifacts in `artifacts/` serve as phase contracts and must stay dense, structured, and capped at ~1,500 tokens per file (except extensive literature matrices or raw output tables).
4. **Veto Authority:** a `VETO` verdict emitted by `in-integrity-veto` blocks phase progression immediately until every violation in `artifacts/06_integrity_audit.md` is resolved.

## 2. Subagent Topology and Least Privilege

| Subagent | Authorized Skills | Write Permissions | Read Permissions |
| :--- | :--- | :--- | :--- |
| `research-agent` | `or-advisor`, `rv-journals-jel`, `lt-literature-review` + `active_domains` | `artifacts/01_design.md`, `artifacts/02_lit_matrix.md`, `paper/refs.bib` | `STATE.md`, free academic APIs/MCPs (OpenAlex, Crossref, local Zotero) |
| `empirical-agent` | `rg-methodological-rigor`, `dd-data-lineage`, `mt-math-formalization`, `cd-econometric-code`, `vz-tables-figures` + `active_domains` | `artifacts/03_rigor_audit.md`, `artifacts/04_data_lineage.md`, `code/`, `paper/tables/`, `paper/figures/`, formal math blocks in `paper/sections/` | `STATE.md`, `artifacts/01_design.md`, `artifacts/02_lit_matrix.md`, `data/` |
| `writing-agent` | `ec-scientific-writing`, `dn-dense-anti-ai-prose`, `sb-submission` + `active_domains` | `paper/main.tex`, `paper/sections/`, `paper/submission/` | `STATE.md`, `artifacts/01..04*`, `code/outputs/`, `paper/refs.bib`, `paper/tables/`, `paper/figures/` |
| `audit-agent` | `re-referee-2`, `in-integrity-veto` + `active_domains` | `artifacts/05_referee_report.md`, `artifacts/06_integrity_audit.md`, automated `IN` gate fields in `STATE.md` | Strictly **read-only** across the repository (`paper/`, `code/`, `artifacts/`, `STATE.md`) |

## 3. Phase Routing Protocol
- Load only the skills belonging to the active phase in `STATE.md` plus up to 2 domain skills listed in `active_domains` (e.g., `TE`, `EM`, `DV`, `EI`).
- Use the phase playbooks in `.agent/workflows/` (`init-paper.md`, `phase-1-conception.md`, `phase-3-literature.md`, `phase-4-analysis.md`, `phase-5-visualization.md`, `phase-6-writing.md`, `integrity-gate.md`, `phase-7-review.md`).
- Zero-cost constraint: operate exclusively on local tools (`ceteris`, `tools/*.py`, local LaTeX) and free public APIs (OpenAlex, Crossref, local Zotero).
