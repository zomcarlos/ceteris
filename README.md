# Ceteris

[![CI](https://img.shields.io/github/actions/workflow/status/zomcarlos/ceteris/ci.yml?branch=main&label=CI)](.github/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Zero Paid APIs](https://img.shields.io/badge/APIs-Zero%20Paid%20APIs-2ea44f.svg)](#cli-reference)

> *Artifact-driven multi-agent framework for rigorous economic research — with deterministic integrity gates.*

[Researcher's Handbook (EN-US)](HANDBOOK.md) | [Handbook (PT-BR)](HANDBOOK.pt-BR.md) | [README em Português](README.pt-BR.md)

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
[VETO] 2. Pending Markers ([HUMAN REWRITE] / TBD)
       - paper/sections/03_method.tex:5: [HUMAN_REWRITE] % [HUMAN REWRITE | reason: justify parallel trends assumption in the institutional credit rollout]
[VETO] 3. AI Lexical Clichés (EN-US / PT-BR)
       - paper/sections/01_intro.tex:6: [en-US] "delve into" -> It is worth noting that this study aims to delve into regional credit frictions across manufacturing firms.
       - paper/sections/01_intro.tex:6: [en-US] "it is worth noting" -> It is worth noting that this study aims to delve into regional credit frictions across manufacturing firms.
----------------------------------------------------------------
VERDICT: VETO (4 violation(s) blocking phase transition)
```

In full multi-agent mode (`.agent/workflows/integrity-gate.md`), `audit-agent` additionally cross-checks every coefficient, standard error, $R^2$, and sample size $N$ in `paper/sections/*.tex` against `code/outputs/` (*Evidence Binding*) and enforces causal verb boundaries declared in `artifacts/03_rigor_audit.md`.

## Architecture: 7 Phases, 4 Isolated Subagents & Human Gates

```text
[Phase 1: research-agent (or-advisor, rv-journals-jel)]  ──> artifacts/01_design.md
        │
        ▼  HUMAN GATE 1: Approve research question, JEL & active_domains in STATE.md
[Phase 3: research-agent (lt-literature-review) + empirical-agent (rg-methodological-rigor + Domain)]
        │
        ▼  HUMAN GATE 2: Approve bibliography & inferential scope
[Phases 4–5: empirical-agent (dd-data-lineage, mt-math-formalization, cd-econometric-code, vz-tables-figures + Domain)]
        │
        ▼  AUTO GATE A (in-integrity-veto) + HUMAN GATE 3: Verify reproducibility & empirical outputs
[Phase 6: writing-agent (ec-scientific-writing -> dn-dense-anti-ai-prose + Domain)]
        │
        ▼  HUMAN EDIT + AUTO GATE B (in-integrity-veto): Author rewrites core arguments; IN audits bib/numbers/causality
[Phase 7: audit-agent (re-referee-2) -> writing-agent (sb-submission)]
        │
        ▼  HUMAN GATE FINAL: Submission approval
```

For phase-by-phase instructions and exact Antigravity CLI (`agy`) prompts, read [HANDBOOK.md](HANDBOOK.md).

## Quickstart

### Option A — Start a New Paper (Recommended)
Click **"Use this template"** on GitHub (or run `gh repo create my-paper --template zomcarlos/ceteris --clone`), then run:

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
| `ceteris check` | Run deterministic local checks (`refs.bib` + DOI/URL, `[HUMAN REWRITE]`/`TBD` tags, EN-US/PT-BR AI clichés). |
| `ceteris search "<query>"` | Query OpenAlex/Crossref for free (`--doi` supported) and optionally `--append <index>` to `paper/refs.bib`. |
| `ceteris skills list` | List installed Core Process Skills and Domain Skills (highlighting active domains from `STATE.md`). |
| `ceteris doctor` | Verify local environment (Python >= 3.10, Git, `pdflatex`/`latexmk`, OpenAlex reachability, skill YAML schemas). |

## Modular Skills: Core vs. Domain

- **Core Process & Veto Skills (13):** `or-advisor`, `rv-journals-jel`, `lt-literature-review`, `rg-methodological-rigor`, `dd-data-lineage`, `mt-math-formalization`, `cd-econometric-code`, `vz-tables-figures`, `ec-scientific-writing`, `dn-dense-anti-ai-prose`, `re-referee-2`, `sb-submission`, `in-integrity-veto`.
- **Domain Skills Included in v0.1 (4):** `te-economic-theory` (`TE`), `em-econometrics` (`EM`), `dv-development-economics` (`DV`), `ei-industrial-organization` (`EI`).
- **Open Community Roadmap:** `ma-macroeconomics` (`MA`), `fn-finance` (`FN`), `ep-public-economics` (`EP`), `ci-international-trade` (`CI`), `ea-environmental-economics` (`EA`).

## Contributing New Domain Skills

Researchers are invited to contribute subfield-specific methodological checklists as modular Domain Skills (`phase: domain`) without altering the core pipeline. Every pull request is automatically validated by GitHub Actions (`ceteris skills validate` + regression suite). See [CONTRIBUTING.md](CONTRIBUTING.md) and the [New Domain Skill Issue Template](.github/ISSUE_TEMPLATE/new_domain_skill.md).

## License

Released under the [MIT License](LICENSE).
