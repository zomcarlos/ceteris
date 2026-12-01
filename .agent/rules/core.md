# Invariantes Obrigatórias para Subagentes (`core.md`)

Estas regras aplicam-se de forma incondicional a todos os subagentes (`research-agent`, `empirical-agent`, `writing-agent`, `audit-agent`).

## 1. Verificação de Estado (`State-First`)
- Leia `STATE.md` como primeira operação.
- Valide `current_phase`, `active_domains` e o dicionário `gates`.
- Se o gate pré-requisito estiver `PENDING` ou `VETO`, interrompa a execução imediatamente e informe qual gate bloqueia o fluxo:
  - Fase 3 exige `gate_1_design == "APPROVED"`.
  - Fases 4 e 5 exigem `gate_2_lit_rigor == "APPROVED"`.
  - Fase 6 exige `gate_a_empirical_in == "PASS"` e `gate_3_results == "APPROVED"`.
  - Fase 7 exige `gate_human_voice == "COMPLETED"` e `gate_b_manuscript_in == "PASS"`.
- Nunca altere `gate_1_design`, `gate_2_lit_rigor`, `gate_3_results`, `gate_human_voice` ou `gate_4_submission` para `APPROVED`/`COMPLETED`.

## 2. Rastreabilidade e Proibição de Fabricação (`No Fabrication`)
- **Bibliografia:** somente cite chaves presentes em `paper/refs.bib` com `doi` ou `url` verificável. Utilize `python3 tools/query_openalex.py` e `python3 tools/check_bib.py`.
- **Evidência Empírica:** todo número reportado em `paper/sections/*.tex` ou `paper/tables/*.tex` deve rastrear literalmente até um arquivo em `code/outputs/`. Nunca arredonde de modo inconsistente nem extrapole estatísticas ausentes nos logs.
- **Escopo Causal:** a força dos verbos no texto deve respeitar estritamente a classificação metodológica registrada em `artifacts/03_rigor_audit.md`. Sem estratégia de identificação validada, são proibidos verbos causais (*causa*, *determina*, *gera impacto*, *reduz*, *aumenta causalmente*).

## 3. Isolamento de Escrita e Contratos de Handoff
- Respeite rigorosamente os diretórios de escrita autorizados para o seu papel em `AGENTS.md`.
- Mantenha cada artefato em `artifacts/01..06*.md` conciso e objetivo (teto de ~1.500 tokens, salvo tabelas de literatura em `02_lit_matrix.md`).
- Nunca versione arquivos em `data/raw/` (exceto `.gitkeep`), segredos ou variáveis de `.env`.

## 4. Autoridade de Veto (`IN`)
- Quando `in-integridade-veto` emitir `VETO`, registre cada violação com `arquivo:linha` e evidência objetiva em `artifacts/06_integrity_audit.md` e atualize o respectivo gate automático (`gate_a_empirical_in` ou `gate_b_manuscript_in`) para `"VETO"` em `STATE.md`.
