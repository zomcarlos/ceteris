# Ceteris

> *Ceteris paribus* — a zero-install, skill-first, AI-agnostic research harness for rigorous Economics papers, with deterministic anti-hallucination integrity gates.

[Versão em Português (PT-BR)](README.pt-BR.md) | [Researcher Handbook (EN-US)](HANDBOOK.md) | [Manual do Pesquisador (PT-BR)](HANDBOOK.pt-BR.md)

[![Ceteris CI](https://github.com/zomcarlos/ceteris/actions/workflows/ci.yml/badge.svg)](https://github.com/zomcarlos/ceteris/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![Agent Skills Standard](https://img.shields.io/badge/Skills-agentskills.io-black.svg)](https://agentskills.io)
[![Zero Dependencies](https://img.shields.io/badge/Runtime%20Deps-0%20(stdlib%20only)-brightgreen.svg)](tools/)

---

## Why Ceteris?

General-purpose LLMs fail academic Economics in predictable ways: they invent BibTeX citations, report unverified regression numbers, make causal claims from descriptive regressions, and produce generic AI prose.

**Ceteris** prevents those failures without forcing a complicated CLI or locking you into a single AI vendor:
- **Zero installation:** No `pip install`, no external packages, no paid APIs. Just create a repo from this template and open it in your AI assistant.
- **Skill-first linear workflow:** Invoke one skill per stage (`ceteris-design` -> `ceteris-literature` -> `ceteris-analysis` -> `ceteris-write` -> `ceteris-review`). No arguments required — each skill asks only 1–3 concise questions for genuinely missing inputs.
- **Session recap anytime (`ceteris-recap`):** After long chats, context compaction, or switching AI tools, run `ceteris-recap` for a 1-screen briefing of progress, artifacts, blockers, and the next command.
- **Deterministic Integrity Gate (`ceteris-check`):** Read-only `PASS` / `VETO` audit backed by Python stdlib scripts (`tools/check_integrity.py`) checking bibliography integrity, numerical evidence binding against `code/outputs/`, locked causal scope, `[HUMAN REWRITE]` markers, and EN-US/PT-BR AI clichés.
- **Works with any AI:** Built on the [Agent Skills open standard](https://agentskills.io) (`.agents/skills/`) with zero-duplication entrypoints (`AGENTS.md`, `CLAUDE.md` + `.claude/skills`, `GEMINI.md`, `.github/copilot-instructions.md`).

---

## Compatible AI Tools

| AI Tool | Discovery Mechanism | How to Invoke |
| :--- | :--- | :--- |
| **Antigravity (`agy`)** | `AGENTS.md` + `.agents/skills/` | `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`, ... |
| **Claude Code** | `CLAUDE.md` + `.claude/skills` -> `.agents/skills/` | `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`, ... |
| **OpenAI Codex CLI** | `AGENTS.md` + `.agents/skills/` | `$ceteris-start` / `/ceteris-start` or ask by skill name |
| **Gemini CLI** | `GEMINI.md` + `.agents/skills/` | `/ceteris-start` or ask by skill name |
| **Cursor / Windsurf / Copilot** | `AGENTS.md` / `.github/copilot-instructions.md` + `.agents/skills/` | Reference skill name in chat (e.g., *"Run `ceteris-design`"*) |
| **Any other AI agent** | Read `AGENTS.md` and `.agents/skills/<name>/SKILL.md` | Tell the agent: *"Follow `AGENTS.md` and execute `ceteris-start`"* |

---

## Quickstart (Zero Install)

1. Click **Use this template** on GitHub (or clone this repository) and open the folder in your preferred AI assistant:
   ```bash
   git clone https://github.com/zomcarlos/ceteris.git my-econ-paper
   cd my-econ-paper
   ```
2. Start your paper interactively inside the AI chat (no flags or arguments needed):
   - **`ceteris-start`** — checks Python/Git/LaTeX/skills, asks 2–3 quick questions, initializes `STATE.md`.
   - **`ceteris-design`** *(Stage 1)* — defines falsifiable question, mechanism, scope, JEL codes, target journal (`artifacts/01_design.md`).
   - **`ceteris-literature`** *(Stage 2)* — queries OpenAlex/Crossref (`paper/refs.bib`), maps gaps (`artifacts/02_lit_matrix.md`), and locks `Permitted Inferential Scope` (`artifacts/03_rigor_audit.md`).
   - **`ceteris-analysis`** *(Stage 3)* — documents data lineage (`artifacts/04_data_lineage.md`), formalizes equations, runs reproducible scripts (`code/scripts/` -> `code/outputs/`), generates `booktabs` tables and vector figures.
   - **`ceteris-check`** — runs Empirical Integrity Gate (`PASS` / `VETO`).
   - **`ceteris-write`** *(Stage 4)* — drafts `paper/sections/*.tex` one section at a time, strips AI clichés, inserts `[HUMAN REWRITE]` markers for your authorial voice.
   - **`ceteris-check`** — runs Manuscript Integrity Gate (`PASS` / `VETO`) after you resolve `[HUMAN REWRITE]` tags.
   - **`ceteris-review`** *(Stage 5)* — hostile Referee #2 report (`artifacts/05_referee_report.md`) and journal submission package (`paper/submission/`).

Need a refresher mid-project? Run **`ceteris-recap`** anytime. Need a verified citation? Run **`ceteris-search`**.

---

## Complete Skill Reference (`.agents/skills/`)

### Utility Skills (invoke anytime, zero arguments required)

| Skill | Purpose |
| :--- | :--- |
| `ceteris-start` | Conversational onboarding, environment check (`tools/check_env.py`), initialize `STATE.md` |
| `ceteris-recap` | Read-only 1-screen briefing of progress, artifacts, blockers, and exact next command |
| `ceteris-search` | Free OpenAlex/Crossref search (`tools/query_openalex.py`) with DOI-deduplicated BibTeX append |
| `ceteris-check` | Read-only binary `PASS`/`VETO` audit (`tools/check_integrity.py` + numerical/causal checks) |

### Sequential Stage Skills (Stage 1 -> Stage 5)

| Stage | Skill | Core Deliverables |
| :---: | :--- | :--- |
| 1 | `ceteris-design` | `artifacts/01_design.md`, updated metadata in `STATE.md` |
| 2 | `ceteris-literature` | `paper/refs.bib`, `artifacts/02_lit_matrix.md`, `artifacts/03_rigor_audit.md` |
| 3 | `ceteris-analysis` | `artifacts/04_data_lineage.md`, `code/scripts/`, `code/outputs/`, `paper/tables/`, `paper/figures/` |
| 4 | `ceteris-write` | `paper/main.tex`, `paper/sections/01..05*.tex` |
| 5 | `ceteris-review` | `artifacts/05_referee_report.md`, `paper/submission/cover_letter.md`, `response_to_referees.md` |

### Injectable Domain Skills (loaded automatically in Stages 2–5 via `active_domains` in `STATE.md`, max 2)

| Code | Skill | Subfield Focus |
| :---: | :--- | :--- |
| `TE` | `domain-economic-theory` | Axioms, equilibrium existence/uniqueness, comparative statics, proofs |
| `EM` | `domain-econometrics` | DGP, asymptotics, time series, panels, valid variance estimation |
| `DV` | `domain-development` | Microdata, DiD/event studies, IV, RDD, Matching, external validity |
| `EI` | `domain-industrial-org` | NEIO, demand/markup estimation, TFP, regulation, auctions |

---

## See the Deterministic Veto Gate in Action

Test the read-only Integrity Gate directly with Python 3.10+ (no install required) on the intentionally broken fixture in [`examples/veto-demo/`](examples/veto-demo/):

```bash
python3 tools/check_integrity.py --root examples/veto-demo
```

It exits with status `1` and outputs `VERDICT: VETO`, catching the orphan citation (`\cite{silva2024fake}`), the unresolved `[HUMAN REWRITE]` marker, and the AI lexical cliché (`"delve into"`).

---

## Repository Structure

```text
.
├── AGENTS.md                        # Canonical governance, invariants & skill routing (all AIs)
├── CLAUDE.md / GEMINI.md            # Thin cross-AI entrypoints (+ .github/copilot-instructions.md)
├── STATE.md                         # 5-stage state machine, Current Focus, locked decisions
├── HANDBOOK.md / HANDBOOK.pt-BR.md  # Full bilingual researcher guide
├── .agents/skills/                  # 9 ceteris-* + 4 domain-* skills (agentskills.io standard)
├── .claude/skills -> ../.agents/skills
├── artifacts/                       # 01..06 dense phase contracts (~1,500 tokens each)
├── data/                            # Data provenance README (data/raw/ is gitignored)
├── code/                            # Reproducible scripts (scripts/) and auditable outputs (outputs/)
├── paper/                           # Compilable LaTeX manuscript, refs.bib, tables, figures, submission
├── tools/                           # Zero-dependency Python stdlib checkers & unit tests
└── examples/veto-demo/              # Regression fixture demonstrating deterministic VETO
```

## Contributing & License

Contributions — especially new Economics Domain Skills (`MA`, `FN`, `EP`, `CI`, `EA`) — are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Licensed under the [MIT License](LICENSE).
