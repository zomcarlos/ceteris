# Contributing to Ceteris

Contributions that strengthen methodological rigor, deterministic integrity checks, cross-AI compatibility, and economic subfield coverage are welcome.

## Core Principles

1. **Zero Installation & Zero Paid Dependencies:** Helper scripts in `tools/` must run directly on Python 3.10+ standard library only (`python3 tools/...`) and free public APIs (OpenAlex, Crossref, local Zotero/LaTeX). Never introduce `pip` runtime dependencies or paid API keys.
2. **English-First Canonical Identifiers:** All skill slugs, YAML frontmatter, contract headers, tool outputs, and governance files must be written in English. Secondary languages (such as `pt-BR`) remain supported for manuscript drafting and localized guides.
3. **Agent Skills Open Standard (`.agents/skills/`):** Every skill lives in `.agents/skills/<slug>/SKILL.md` so it works across Antigravity (`agy`), Claude Code (`.claude/skills` symlink), OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot, and Windsurf.
4. **Core vs. Domain Separation:**
   - **Core Skills (`ceteris-start`, `ceteris-recap`, `ceteris-search`, `ceteris-check`, `ceteris-design`, `ceteris-literature`, `ceteris-analysis`, `ceteris-write`, `ceteris-review`)** govern the 5-stage pipeline and integrity invariants. Changes require strong justification and regression tests.
   - **Domain Skills (`domain-*`, `kind: domain`)** inject subfield-specific methodological checklists across Stages 2–5 (`TE`, `EM`, `DV`, `EI`, and community extensions such as `MA`, `FN`, `EP`, `CI`, `EA`).

## How to Add a New Domain Skill

1. Choose a unique two-letter uppercase code and lowercase English slug (e.g., `domain-macroeconomics` with `code: MA`, `domain-finance` with `code: FN`, `domain-public-economics` with `code: EP`, `domain-international-trade` with `code: CI`, `domain-environmental` with `code: EA`).
2. Create `.agents/skills/domain-<slug>/SKILL.md` following the Ceteris skill contract:
   ```markdown
   ---
   name: domain-<slug>
   description: Domain module (<CODE>) injected across Stages 2 to 5 when STATE.md active_domains includes <CODE> to enforce <subfield-specific scope>.
   kind: domain
   code: <CODE>
   ---

   # <CODE> — <Subfield Name> (Domain Module)

   ## Objective
   <1–2 sentences defining the single domain responsibility.>

   ## Required Inputs
   - `STATE.md` (`"<CODE>"` present in `active_domains`)
   - Active stage artifacts (`artifacts/01..04*`, `code/`, `paper/`)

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
3. Ensure `## Procedure` and `## Rules and Constraints` specify concrete econometric/theoretical checks for that subfield with zero generic filler.
4. Run the zero-install validation suite before opening a Pull Request:
   ```bash
   python3 tools/check_env.py --skip-network
   python3 -m unittest discover -s tools/tests -v
   python3 tools/check_integrity.py
   python3 tools/check_integrity.py --root examples/veto-demo  # must exit 1 (VETO)
   ```

## Commit Style

Follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat(skills): add domain-macroeconomics module`, `fix(bib): handle multiline doi field`).
