---
description: Fase 7 — Verifica gate_b_manuscript_in == PASS; invoca audit-agent (RE) para parecer crítico e, após ajustes, writing-agent (SB) para pacote de submissão.
---

# Workflow `/phase-7-revisao`

1. Leia `STATE.md`:
   - Se `gate_human_voice != "COMPLETED"` ou `gate_b_manuscript_in != "PASS"`, recuse a execução imediatamente informando o gate pendente/vetado.
2. Atualize `current_phase: 7` em `STATE.md`.
3. **Etapa 7A — Parecer Hostil (`audit-agent`):** se `artifacts/05_referee_report.md` ainda estiver `PENDING` (ou se nova rodada for solicitada), invoque `audit-agent` com `.agent/rules/core.md`, `.agent/skills/re-referee-2/SKILL.md` e `active_domains` para gerar `artifacts/05_referee_report.md`.
4. **Etapa 7B — Submissão (`writing-agent`):** quando as objeções de `05_referee_report.md` estiverem endereçadas e `gate_b_manuscript_in == "PASS"`, invoque `writing-agent` com `.agent/skills/sb-submissao/SKILL.md` para consolidar `paper/submission/cover_letter.md`, `paper/submission/response_to_referees.md` e formatação final de `paper/main.tex`.
5. Solicite ao pesquisador a aprovação final em `gate_4_submission: "APPROVED"` em `STATE.md`.
