# Contributing to Ceteris

Contributions that strengthen methodological rigor, deterministic checks, and economic subfield coverage are welcome.

## Core Principles

1. **Zero Paid Dependencies:** CLI tools (`ceteris/` and `tools/`) must run on the Python 3.10+ standard library and free academic APIs (OpenAlex, Crossref, local Zotero/LaTeX).
2. **Core vs. Domain Separation:**
   - **Core Skills (`OR`, `RV`, `LT`, `RG`, `DD`, `MT`, `CD`, `VZ`, `EC`, `DN`, `RE`, `SB`, `IN`)** govern the artifact pipeline and integrity invariants. Changes to Core Skills require strong justification and regression tests.
   - **Domain Skills (`phase: domain`)** inject subfield-specific methodological checklists across Phases 3–7 (`TE`, `EM`, `DV`, `EI`, and community extensions such as `MA`, `FN`, `EP`, `CI`, `EA`).

## How to Add a New Domain Skill

1. Choose a two-letter prefix and hyphenated slug (e.g., `ma-macroeconomia` or `fn-financas`).
2. Create `.agent/skills/<prefix>-<slug>/SKILL.md` strictly following the RFC-001 contract:
   ```markdown
   ---
   name: <prefix>-<slug>
   description: <single-line objective trigger rule when active_domains includes <PREFIX>>
   phase: domain
   subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
   ---

   # <PREFIX> — <Subfield Name>

   ## Objetivo
   ...
   ## Entradas Obrigatórias
   ...
   ## Procedimento
   ...
   ## Regras e Restrições
   ...
   ## Formato de Saída
   ...
   ## Critério de Conclusão
   ...
   ```
3. Ensure `## Procedimento` and `## Regras e Restrições` specify concrete econometric/theoretical checks for that subfield (identification assumptions, canonical estimators, standard diagnostic tests, data pitfalls) with zero generic filler.
4. Run the local validation suite before opening a Pull Request:
   ```bash
   pip install -e .
   ceteris skills validate
   python -m unittest discover -s tools/tests -v
   ceteris check --root examples/veto-demo  # must exit with code 1 (VETO)
   ```

## Commit Style

Follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat(skills): add ma-macroeconomia domain skill`, `fix(bib): handle multiline doi field`).
