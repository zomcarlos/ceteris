---
description: Phase 7 — Verify gate_human_voice == COMPLETED and gate_b_manuscript_in == PASS; invoke audit-agent (re-referee-2) and, after revisions, writing-agent (sb-submission).
---

# Workflow `phase-7-review`

1. Read `STATE.md`:
   - If `gate_human_voice != "COMPLETED"` or `gate_b_manuscript_in != "PASS"`, refuse execution immediately and report the blocking gate.
2. Set `current_phase: 7` in `STATE.md`.
3. **Step 7A — Hostile Peer Review (`audit-agent`):** if `artifacts/05_referee_report.md` is still `PENDING` (or a new review round is requested), invoke `audit-agent` with `.agent/rules/core.md`, `.agent/skills/re-referee-2/SKILL.md`, and active domain skills to generate `artifacts/05_referee_report.md`.
4. **Step 7B — Submission Package (`writing-agent`):** once referee objections are resolved and `gate_b_manuscript_in == "PASS"`, invoke `writing-agent` with `.agent/skills/sb-submission/SKILL.md` to finalize `paper/submission/cover_letter.md`, `paper/submission/response_to_referees.md`, and `paper/main.tex` formatting.
5. Ask the researcher for final human sign-off (`gate_4_submission: "APPROVED"` in `STATE.md`).
