# Ceteris

[![CI](https://img.shields.io/github/actions/workflow/status/zomcarlos/ceteris/ci.yml?branch=main&label=CI)](.github/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Zero Paid APIs](https://img.shields.io/badge/APIs-Zero%20Paid%20APIs-2ea44f.svg)](#cli-reference)

> *Artifact-driven multi-agent framework for rigorous economic research — with deterministic integrity gates.*

[Leia em Português (PT-BR)](README.pt-BR.md)

## Why Ceteris Exists

Direct LLM workflows break down in academic Economics in four predictable ways: **fabricated citations**, **regression coefficients disconnected from actual code logs**, **unwarranted causal claims** where identification only supports conditional association, and **generic AI prose**. **Ceteris** is not an autonomous paper generator — it is a controlled (*ceteris paribus*) research environment governed by an explicit state machine (`STATE.md`), four context-isolated subagents, human-in-the-loop gates, and a deterministic **Integrity Gate (`IN`)** with veto power.

## Deterministic Integrity Gate (`IN`) in Action

Running `ceteris check` against `examples/veto-demo/` blocks phase progression with exit code `1`:

```text
$ ceteris check --root examples/veto-demo
Ceteris Integrity Gate (IN) — Scanned 2 .tex file(s)
----------------------------------------------------------------
[VETO] 1. Bibliography (refs.bib + DOI/URL)
       - paper/sections/01_intro.tex:4: orphan citation '\cite{silva2024fake}' missing from paper/refs.bib
[VETO] 2. Pending Markers ([REESCRITA HUMANA] / TBD)
       - paper/sections/03_method.tex:5: [REESCRITA_HUMANA] % [REESCRITA HUMANA | motivo: justify parallel trends assumption in the institutional credit rollout]
[VETO] 3. AI Lexical Clichés (PT-BR / EN-US)
       - paper/sections/01_intro.tex:6: [en-US] "delve into" -> It is worth noting that this study aims to delve into regional credit frictions across manufacturing firms.
       - paper/sections/01_intro.tex:6: [en-US] "it is worth noting" -> It is worth noting that this study aims to delve into regional credit frictions across manufacturing firms.
----------------------------------------------------------------
VERDICT: VETO (4 violation(s) blocking phase transition)
```

In full multi-agent mode (`/gate-integridade`), `audit-agent` additionally cross-checks every coefficient, standard error, $R^2$, and sample size $N$ in `paper/sections/*.tex` against `code/outputs/` (*Evidence Binding*) and enforces causal verb boundaries declared in `artifacts/03_rigor_audit.md`.

## Architecture: 7 Phases, 4 Isolated Subagents & Human Gates

```text
[Phase 1: research-agent (OR, RV)]  ──> artifacts/01_design.md
        │
        ▼  HUMAN GATE 1: Approve research question, JEL & active_domains in STATE.md
[Phase 3: research-agent (LT) + empirical-agent (RG + Domain)]  ──> refs.bib, 02_lit_matrix.md, 03_rigor_audit.md
        │
        ▼  HUMAN GATE 2: Approve bibliography & inferential scope
[Phases 4–5: empirical-agent (DD, MT, CD, VZ + Domain)]  ──> 04_data_lineage.md, code/outputs/, paper/tables/
        │
        ▼  AUTO GATE A (IN) + HUMAN GATE 3: Verify reproducibility & empirical outputs
[Phase 6: writing-agent (EC -> DN + Domain)]  ──> paper/sections/*.tex + [REESCRITA HUMANA] tags
        │
        ▼  HUMAN EDIT + AUTO GATE B (IN): Author rewrites core economic intuition; IN checks bib/numbers/causality
[Phase 7: audit-agent (RE) -> writing-agent (SB)]  ──> 05_referee_report.md, paper/submission/
        │
        ▼  HUMAN GATE FINAL: Submission approval
```

## Quickstart

### Option A — Start a New Paper (Recommended)
Click **"Use this template"** on GitHub to create a clean repository for your paper, then run:

```bash
pip install -e .
ceteris init
ceteris check
```

### Option B — Standalone CLI on Any Compatible LaTeX Project

```bash
git clone https://github.com/zomcarlos/ceteris.git
pip install -e ./ceteris
ceteris check --root /path/to/your-paper
```

## CLI Reference

| Command | Description |
| :--- | :--- |
| `ceteris init` | Interactively initialize `STATE.md` (title, language, journal, JEL, max 2 active domains) and verify directory tree. |
| `ceteris status` | Display current phase, active domains, and gate statuses (`PENDING`, `APPROVED`, `PASS`, `VETO`). |
| `ceteris check` | Run deterministic local checks (`refs.bib` + DOI/URL, `[REESCRITA HUMANA]`/`TBD` tags, PT/EN AI clichés). |
| `ceteris search "<query>"` | Query OpenAlex/Crossref for free (`--doi` supported) and optionally `--append <index>` to `paper/refs.bib`. |
| `ceteris skills list` | List installed Core Process Skills and Domain Skills (highlighting active domains from `STATE.md`). |
| `ceteris doctor` | Verify local environment (Python >= 3.10, Git, `pdflatex`/`latexmk`, OpenAlex reachability, skill YAML schemas). |

## Modular Skills: Core vs. Domain

- **Core Process & Veto Skills (13):** `OR` (Advisor), `RV` (Journals & JEL), `LT` (Literature), `RG` (Methodological Rigor), `DD` (Data Lineage), `MT` (Mathematical Formalization), `CD` (Econometric Code), `VZ` (Tables & Figures), `EC` (Scientific Writing), `DN` (Dense Anti-AI Prose), `RE` (Referee #2), `SB` (Submission), `IN` (Integrity Veto).
- **Domain Skills Included in v0.1 (4):** `TE` (Economic Theory), `EM` (Econometrics), `DV` (Development & Applied Micro), `EI` (Industrial Organization & Regulation).
- **Open Community Roadmap:** `MA` (Macroeconomics), `FN` (Finance), `EP` (Public Economics), `CI` (International Trade), `EA` (Environmental Economics).

## Contributing New Domain Skills

Researchers are invited to contribute subfield-specific methodological checklists as modular Domain Skills (`phase: domain`) without altering the core pipeline. Every pull request is automatically validated by GitHub Actions (`ceteris skills validate` + regression suite). See [CONTRIBUTING.md](CONTRIBUTING.md) and the [New Domain Skill Issue Template](.github/ISSUE_TEMPLATE/new_domain_skill.md).

## License

Released under the [MIT License](LICENSE).
