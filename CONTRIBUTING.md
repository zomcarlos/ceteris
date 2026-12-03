# Contributing to Ceteris

Contributions that strengthen methodological rigor, deterministic integrity checks, and economic subfield coverage are welcome.

## Core Principles

1. **Zero Paid Dependencies:** CLI tools (`ceteris/` and `tools/`) must run on the Python 3.10+ standard library and free academic APIs (OpenAlex, Crossref, local Zotero/LaTeX).
2. **English-First Canonical Identifiers:** All skill slugs, YAML frontmatter, contract headers, workflows, and CLI messages must be written in English. Secondary languages (such as `pt-BR`) remain supported for manuscript drafting and localized guides.
3. **Core vs. Domain Separation:**
   - **Core Skills (`OR`, `RV`, `LT`, `RG`, `DD`, `MT`, `CD`, `VZ`, `EC`, `DN`, `RE`, `SB`, `IN`)** govern the artifact pipeline and integrity invariants. Changes to Core Skills require strong justification and regression tests.
   - **Domain Skills (`phase: domain`)** inject subfield-specific methodological checklists across Phases 3–7 (`TE`, `EM`, `DV`, `EI`, and community extensions such as `MA`, `FN`, `EP`, `CI`, `EA`).

## How to Add a New Domain Skill

1. Choose a two-letter prefix and lowercase English hyphenated slug (e.g., `ma-macroeconomics`, `fn-finance`, `ep-public-economics`, `ci-international-trade`, `ea-environmental-economics`).
2. Create `.agent/skills/<prefix>-<slug>/SKILL.md` strictly following the Ceteris skill contract:
   ```markdown
   ---
   name: <prefix>-<slug>
   description: Inject across Phases 3 to 7 when active_domains includes <PREFIX> to enforce <subfield-specific scope>.
   phase: domain
   subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
   ---

   # <PREFIX> — <Subfield Name>

   ## Objective
   <1–2 sentences defining the single domain responsibility.>

   ## Required Inputs
   - `STATE.md` (`"<PREFIX>"` present in `active_domains`)
   - Active phase artifacts (`artifacts/01..04*`, `code/`, `paper/`)

   ## Procedure
   1. <Concrete identification, estimation, diagnostic, or formal-modeling steps.>

   ## Rules and Constraints
   - <Explicitly forbidden methodological shortcuts or pitfalls.>

   ## Output Format
   - Target file: integrated into active artifacts, scripts, and `.tex` sections.
   - Required structure: <domain-specific reporting requirements>.

   ## Completion Criteria
   - <Verifiable methodological condition for marking the step complete.>
   ```
3. Ensure `## Procedure` and `## Rules and Constraints` specify concrete econometric/theoretical checks for that subfield (identification assumptions, canonical estimators, standard diagnostic tests, data pitfalls) with zero generic filler.
4. Run the local validation suite before opening a Pull Request:
   ```bash
   pip install -e .
   ceteris skills validate
   python -m unittest discover -s tools/tests -v
   ceteris check --root examples/veto-demo  # must exit with code 1 (VETO)
   ```

## Commit Style

Follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat(skills): add ma-macroeconomics domain skill`, `fix(bib): handle multiline doi field`).
