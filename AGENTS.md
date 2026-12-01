# AGENTS.md — Governança e Roteamento Multiagente (RFC-001)

Este repositório opera sob o padrão **Artifact-Driven Multi-Agent Pipeline** para pesquisa e redação acadêmica em Economia. As regras complementares de execução residem em `.agent/rules/core.md`.

## 1. Invariantes Globais
1. **State-First:** todo agente ou subagente deve ler `STATE.md` antes de iniciar qualquer tarefa e recusar execução se o gate exigido para a fase atual não estiver `APPROVED` (ou `PASS`, no caso de gates automáticos). Nenhum agente pode alterar um `human_gate` para `APPROVED` — essa transição é exclusiva do pesquisador.
2. **No Fabrication:** é estritamente proibido inventar chaves BibTeX, DOIs, URLs, estatísticas descritivas, coeficientes, erros-padrão, $p$-valores, tamanhos amostrais ou demonstrações matemáticas não verificadas.
3. **Minimal Handoffs:** artefatos em `artifacts/` atuam como contratos entre fases e devem ser densos, estruturados e limitados a ~1.500 tokens por arquivo (exceto matrizes bibliográficas extensas ou tabelas brutas).
4. **Veto Authority:** o status `VETO` emitido pela skill `in-integridade-veto` bloqueia imediatamente o avanço de fase até a resolução integral de todas as pendências em `artifacts/06_integrity_audit.md`.

## 2. Topologia de Subagentes e Menor Privilégio

| Subagente | Skills Autorizadas | Permissões de Escrita | Permissões de Leitura |
| :--- | :--- | :--- | :--- |
| `research-agent` | `OR`, `RV`, `LT` + `active_domains` | `artifacts/01_design.md`, `artifacts/02_lit_matrix.md`, `paper/refs.bib` | `STATE.md`, MCPs/APIs acadêmicas gratuitas |
| `empirical-agent` | `RG`, `DD`, `MT`, `CD`, `VZ` + `active_domains` | `artifacts/03_rigor_audit.md`, `artifacts/04_data_lineage.md`, `code/`, `paper/tables/`, `paper/figures/`, blocos formais em `paper/sections/` | `STATE.md`, `artifacts/01_design.md`, `artifacts/02_lit_matrix.md`, `data/` |
| `writing-agent` | `EC`, `DN`, `SB` + `active_domains` | `paper/main.tex`, `paper/sections/`, `paper/submission/` | `STATE.md`, `artifacts/01..04*`, `code/outputs/`, `paper/refs.bib`, `paper/tables/`, `paper/figures/` |
| `audit-agent` | `RE`, `IN` + `active_domains` | `artifacts/05_referee_report.md`, `artifacts/06_integrity_audit.md`, campo de gates `IN` em `STATE.md` | Read-only em todo o repositório (`paper/`, `code/`, `artifacts/`, `STATE.md`) |

## 3. Protocolo de Roteamento por Fase
- Carregue apenas as skills correspondentes à fase ativa em `STATE.md` e os domínios listados em `active_domains` (máximo de 2 entre `TE`, `EM`, `DV`, `EI`).
- Utilize os pontos de entrada em `.agent/workflows/` (`/init-paper`, `/phase-1-concepcao`, `/phase-3-literatura`, `/phase-4-analise`, `/phase-5-visualizacao`, `/phase-6-redacao`, `/gate-integridade`, `/phase-7-revisao`).
- Restrição de custo: opere exclusivamente com ferramentas locais (`tools/*.py`, compilador LaTeX local) e APIs gratuitas (OpenAlex, Crossref, Zotero local).
