# Ceteris Researcher's Handbook (EN-US)

[Leia este Handbook em Português (PT-BR)](HANDBOOK.pt-BR.md)

This handbook explains the exact function of every phase in **Ceteris** and provides a concrete, step-by-step operational manual for taking an academic Economics paper from an initial research idea to a journal-ready submission using the **Ceteris CLI** and **Antigravity CLI (`agy`)**.

---

## 1. How Ceteris Works: Two Complementary Layers

Ceteris separates deterministic verification from LLM reasoning across two layers:

1. **Local CLI (`ceteris` in your regular shell):** runs zero-cost deterministic checks (`ceteris init`, `ceteris status`, `ceteris check`, `ceteris search`, `ceteris skills list`, `ceteris doctor`) without spending model tokens.
2. **Antigravity CLI (`agy` opened inside your paper directory):** discovers `AGENTS.md`, `.agent/rules/core.md`, and the 17 skills in `.agent/skills/*/SKILL.md`, spawning four context-isolated subagents (`research-agent`, `empirical-agent`, `writing-agent`, `audit-agent`) governed by `STATE.md`.

### Core Invariants (Non-Negotiable)
- **State-First:** every subagent reads `STATE.md` first and refuses execution if the prerequisite gate is not `APPROVED` (human gate) or `PASS` (automated `IN` gate). Agents cannot approve human gates.
- **No Fabrication:** no invented BibTeX keys, DOIs, URLs, regression numbers, sample sizes, or unverified proofs.
- **Minimal Handoffs:** phase contracts live in `artifacts/01..06*.md` (~1,500-token ceiling) instead of noisy cross-agent chat threads.
- **Veto Authority:** any `VETO` from `in-integrity-veto` blocks phase progression until all line-level violations in `artifacts/06_integrity_audit.md` are resolved.

---

## 2. Role of Every Phase and Gate

| Phase / Gate | Subagent | Skills Loaded | Workflow Playbook | Artifact / Output | Core Function |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Init** | User / CLI | — | `init-paper.md` | `STATE.md`, folder tree | Configure metadata (`paper_id`, `title`, `language`, `active_domains`) and reset all gates to `PENDING`. |
| **Phase 1 — Conception** | `research-agent` | `or-advisor`, `rv-journals-jel` | `phase-1-conception.md` | `artifacts/01_design.md` | Turn a broad topic into a falsifiable question, explicit economic mechanism, marginal contribution, out-of-scope bounds, official AEA JEL codes, and target journal limits. |
| **Human Gate 1** | Researcher | — | Manual edit | `STATE.md` | Approve research design and lock up to 2 domain skills (`gate_1_design: "APPROVED"`). |
| **Phase 2 — Domain Injection** | All 4 subagents | Up to 2 from `active_domains`: `te-economic-theory`, `em-econometrics`, `dv-development-economics`, `ei-industrial-organization` | Injected automatically (Phases 3–7) | Active methodological constraints | Not a standalone sequential stage: active domain skills inject subfield-specific identification, formal modeling, estimation, and inference checklists into Phases 3–7. |
| **Phase 3 — Literature & Rigor** | `research-agent` → `empirical-agent` | `lt-literature-review`, `rg-methodological-rigor` + active domains | `phase-3-literature.md` | `paper/refs.bib`, `artifacts/02_lit_matrix.md`, `artifacts/03_rigor_audit.md` | Retrieve real DOI/URL-verified references via OpenAlex/Crossref/Zotero, synthesize literature gaps, audit endogeneity ex-ante, and lock the binding `Permitted Inferential Scope` (`CAUSAL`, `CONDITIONAL_ASSOCIATION`, `DESCRIPTIVE_PREDICTIVE`, or `THEORETICAL_DEDUCTIVE`). |
| **Human Gate 2** | Researcher | — | Manual edit | `STATE.md` | Approve bibliography and inferential scope (`gate_2_lit_rigor: "APPROVED"`). |
| **Phase 4 — Data, Theory & Code** | `empirical-agent` | `dd-data-lineage`, `mt-math-formalization`, `cd-econometric-code` + active domains | `phase-4-analysis.md` | `artifacts/04_data_lineage.md`, formal math in `paper/sections/03_method.tex`, `code/scripts/`, `code/outputs/` | Document raw-to-analytical data lineage, verify FOC/SOC derivations and unified notation, and run deterministic econometric scripts exporting machine-readable estimates to `code/outputs/`. |
| **Phase 5 — Visualization & Tables** | `empirical-agent` | `vz-tables-figures` + active domains | `phase-5-visualization.md` | `paper/tables/*.tex`, `paper/figures/*` | Programmatically convert `code/outputs/` into `booktabs` LaTeX tables and colorblind-safe vector figures with confidence intervals. |
| **Auto Gate A** | `audit-agent` (read-only) | `in-integrity-veto` + active domains | `integrity-gate.md` | `artifacts/06_integrity_audit.md`, `STATE.md` | Verify `code/outputs/` reproducibility and literal numerical match with `paper/tables/` (`gate_a_empirical_in: "PASS"` or `"VETO"`). |
| **Human Gate 3** | Researcher | — | Manual edit | `STATE.md` | Inspect empirical/theoretical results and approve entry to drafting (`gate_3_results: "APPROVED"`). |
| **Phase 6 — Writing & Anti-AI Voice** | `writing-agent` | `ec-scientific-writing` → `dn-dense-anti-ai-prose` + active domains | `phase-6-writing.md` | `paper/sections/*.tex` | Draft **one section per invocation** strictly grounded in `artifacts/`, `code/outputs/`, and `paper/refs.bib`; strip LLM clichés via `check_ai_cliches.py`; mark core arguments with `% [HUMAN REWRITE | reason: ...]`. |
| **Human Voice Edit** | Researcher | — | Manual edit | `paper/sections/*.tex`, `STATE.md` | Rewrite every `% [HUMAN REWRITE]` passage in your own academic voice, remove the comment tags, and set `gate_human_voice: "COMPLETED"`. |
| **Auto Gate B** | `audit-agent` (read-only) | `in-integrity-veto` + active domains | `integrity-gate.md` + `ceteris check` | `artifacts/06_integrity_audit.md`, `STATE.md` | Run all 4 binding checks (BibTeX + DOI/URL, Evidence Binding vs. `code/outputs/`, Causal Scope vs. `03_rigor_audit.md`, zero `[HUMAN REWRITE]`/`TBD`/clichés) to emit `gate_b_manuscript_in: "PASS"` or `"VETO"`. |
| **Phase 7 — Hostile Review & Submission** | `audit-agent` → `writing-agent` | `re-referee-2` → `sb-submission` | `phase-7-review.md` | `artifacts/05_referee_report.md`, `paper/submission/*`, `paper/main.tex` | Generate an uncompromising top-journal Referee #2 report (`M1..Mk`, `m1..mj`), revise the manuscript (re-running Gate B if substantive changes occur), and build `cover_letter.md` + `response_to_referees.md`. |
| **Human Gate Final** | Researcher | — | Manual edit | `STATE.md` | Final submission sign-off (`gate_4_submission: "APPROVED"`). |

---

## 3. Step-by-Step Guide: Creating a Paper from Scratch

Never write your paper inside the `ceteris` template clone itself. Create a dedicated repository per paper.

### Step 0 — Create the Paper Repository and Validate Environment (Terminal)
```bash
gh repo create my-econ-paper --template zomcarlos/ceteris --private --clone
cd my-econ-paper
pip install -e .
ceteris init
ceteris doctor
```
During `ceteris init`, set your `paper_id`, provisional `title`, `language` (`en-US` or `pt-BR`), `target_journal`, `jel_codes`, and up to 2 `active_domains` (for example, `EM` for Econometrics or `DV, EM` for applied microeconometrics).

Launch Antigravity inside this new folder:
```bash
agy
```

### Step 1 — Run Phase 1 in `agy` and Approve Gate 1
Type directly into the `agy` chat prompt (referencing the workflow with `@`):
```text
Follow @.agent/workflows/phase-1-conception.md for the topic: dynamic transmission of monetary policy shocks to corporate credit using Local Projections.
```
Review `artifacts/01_design.md`. When satisfied, open `STATE.md` and manually change:
```yaml
active_domains: ["EM"]
gates:
  gate_1_design: "APPROVED"
```

### Step 2 — Run Phase 3 (Literature + Methodological Rigor) and Approve Gate 2
In `agy`:
```text
Follow @.agent/workflows/phase-3-literature.md
```
You can also fetch and append validated BibTeX entries directly from your shell at any time:
```bash
ceteris search "Estimation and Inference of Impulse Responses by Local Projections" --limit 3 --append 1
ceteris search --doi "10.3982/ECTA17813" --append 1
```
Review `artifacts/02_lit_matrix.md`, `paper/refs.bib`, and especially `Permitted Inferential Scope` in `artifacts/03_rigor_audit.md`. Then manually set in `STATE.md`:
```yaml
  gate_2_lit_rigor: "APPROVED"
```

### Step 3 — Place Data, Run Phases 4–5, and Pass Gate A + Gate 3
1. Place raw datasets inside `data/raw/` (gitignored) and document public URLs/download steps in `data/README.md`.
2. In `agy`, run analysis and visualization sequentially:
   ```text
   Follow @.agent/workflows/phase-4-analysis.md
   ```
   ```text
   Follow @.agent/workflows/phase-5-visualization.md
   ```
3. Run Auto Gate A in `agy`:
   ```text
   Follow @.agent/workflows/integrity-gate.md
   ```
4. Once `gate_a_empirical_in` is `"PASS"`, inspect `paper/tables/` and `paper/figures/` and manually set in `STATE.md`:
   ```yaml
     gate_3_results: "APPROVED"
   ```

### Step 4 — Draft Section by Section (Phase 6), Rewrite in Your Voice, and Pass Gate B
In `agy`, invoke Phase 6 **one section at a time**:
```text
Follow @.agent/workflows/phase-6-writing.md for paper/sections/01_intro.tex
```
Repeat for `02_lit.tex`, `03_method.tex`, `04_results.tex`, and `05_conclusion.tex`.

After each section, `dn-dense-anti-ai-prose` outputs a short numbered checklist of `% [HUMAN REWRITE | reason: ...]` locations:
1. Edit those passages directly in LaTeX with your own economic intuition and remove the `% [HUMAN REWRITE ...]` comments.
2. When all sections are revised, set `gate_human_voice: "COMPLETED"` in `STATE.md`.
3. Run the deterministic CLI check in your shell:
   ```bash
   ceteris check
   ```
4. Once `ceteris check` prints `VERDICT: PASS`, run Auto Gate B in `agy` to verify numerical Evidence Binding and causal scope:
   ```text
   Follow @.agent/workflows/integrity-gate.md
   ```
   If `IN` returns `VETO`, inspect `artifacts/06_integrity_audit.md`, fix every listed `file:line`, and re-run until `gate_b_manuscript_in: "PASS"`.

### Step 5 — Hostile Referee Review, Submission Package, and PDF Build (Phase 7)
1. In `agy`, run Phase 7:
   ```text
   Follow @.agent/workflows/phase-7-review.md
   ```
   First `re-referee-2` writes `artifacts/05_referee_report.md`. Address major objections in code/manuscript (re-running `integrity-gate.md` if prose or numbers changed), then let `sb-submission` generate `paper/submission/cover_letter.md` and `paper/submission/response_to_referees.md`.
2. Compile the final PDF locally:
   ```bash
   cd paper && pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
   ```
3. Set `gate_4_submission: "APPROVED"` in `STATE.md` and push to GitHub.

---

## 4. Direct Skill Invocation & Quick Reference

Every skill in `.agent/skills/` is also directly callable as a native slash command inside `agy` (for example, `/or-advisor`, `/rg-methodological-rigor`, `/dn-dense-anti-ai-prose`, `/in-integrity-veto`).

| Task | Where | Command / Prompt |
| :--- | :--- | :--- |
| Check project status & gates | Terminal | `ceteris status` |
| List active/inactive skills | Terminal | `ceteris skills list` |
| Search & append verified BibTeX | Terminal | `ceteris search "<query>" --append 1` |
| Run local deterministic gate | Terminal | `ceteris check` |
| Advance a pipeline phase | `agy` chat | `Follow @.agent/workflows/<workflow>.md` |
| Approve a human gate | Editor | Edit `STATE.md` (`"PENDING"` → `"APPROVED"` / `"COMPLETED"`) |
