# Econ Paper Framework (RFC-001)

Repositório template orientado a artefatos para pesquisa e redação acadêmica em Economia no Antigravity CLI, operando com 17 skills modulares, 4 subagentes isolados, máquina de estado explícita (`STATE.md`) e auditoria determinística com poder de veto (`IN`).

## Requisitos Locais (Custo Zero)
- Python 3.10+ (apenas biblioteca padrão para `tools/*.py`)
- Distribuição LaTeX (`pdflatex` + `bibtex` ou `latexmk`)
- Git

## Como Iniciar um Novo Artigo

1. Clone este repositório template para o diretório do novo artigo e reinicie o histórico Git se desejado:
   ```bash
   git clone <url-deste-template> meu-novo-artigo
   cd meu-novo-artigo
   ```
2. Abra o diretório no Antigravity CLI e execute o workflow inicial:
   ```text
   /init-paper
   ```
   Informe o identificador do artigo (`paper_id`), título provisório, idioma (`pt-BR` ou `en-US`), periódico-alvo inicial e até 2 domínios econômicos (`TE`, `EM`, `DV`, `EI`).

## Fluxo de Fases e Gates

1. **`/phase-1-concepcao`** (`OR` + `RV`) -> gera `artifacts/01_design.md`.
   - *Human Gate 1:* revise `artifacts/01_design.md` e marque `gate_1_design: "APPROVED"` em `STATE.md`.
2. **`/phase-3-literatura`** (`LT` + `RG` + domínio ativo) -> gera `artifacts/02_lit_matrix.md`, `paper/refs.bib` e `artifacts/03_rigor_audit.md`.
   - *Human Gate 2:* aprove em `STATE.md` (`gate_2_lit_rigor: "APPROVED"`).
3. **`/phase-4-analise`** (`DD`, `MT`, `CD`) e **`/phase-5-visualizacao`** (`VZ`) -> gera `artifacts/04_data_lineage.md`, `code/scripts/`, `code/outputs/`, `paper/tables/` e `paper/figures/`.
   - *Auto Gate A:* execute `/gate-integridade` (`gate_a_empirical_in: "PASS"`).
   - *Human Gate 3:* aprove resultados em `STATE.md` (`gate_3_results: "APPROVED"`).
4. **`/phase-6-redacao`** (`EC` -> `DN`, uma seção por vez) -> redige `paper/sections/*.tex` e marca pontos `[REESCRITA HUMANA]`.
   - *Human Edit:* reescreva os trechos marcados e defina `gate_human_voice: "COMPLETED"` em `STATE.md`.
   - *Auto Gate B:* execute `/gate-integridade` (`gate_b_manuscript_in: "PASS"`).
5. **`/phase-7-revisao`** (`RE` -> `SB`) -> gera parecer hostil em `artifacts/05_referee_report.md` e pacote final em `paper/submission/`.
   - *Human Gate Final:* `gate_4_submission: "APPROVED"`.

## Ferramentas Locais (`tools/`)

```bash
# Validar citacoes .tex contra paper/refs.bib e presenca de DOI/URL
python3 tools/check_bib.py

# Consultar OpenAlex / Crossref gratuitamente e gerar BibTeX
python3 tools/query_openalex.py --query "difference in differences staggered" --limit 3
python3 tools/query_openalex.py --doi "10.1016/j.jeconom.2020.12.001"

# Detectar cliches lexicais de IA (PT-BR e EN-US) nos arquivos .tex
python3 tools/check_ai_cliches.py

# Executar suite de testes unitarios
python3 -m unittest discover -s tools/tests -v
```
