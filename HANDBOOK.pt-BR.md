# Handbook do Pesquisador — Ceteris (PT-BR)

[Read this Handbook in English (EN-US)](HANDBOOK.md)

Este manual descreve a função exata de cada fase do **Ceteris** e apresenta o passo a passo prático para conduzir um artigo acadêmico em Economia da concepção à submissão utilizando o **CLI `ceteris`** e o **Antigravity CLI (`agy`)**.

> **Convenção de idioma:** todos os nomes canônicos de skills, workflows, cabeçalhos de contrato e comandos do CLI são padronizados em inglês (idioma primário do projeto). O manuscrito em si pode ser redigido tanto em `en-US` quanto em `pt-BR` (definido em `STATE.md`).

---

## 1. Como o Ceteris Funciona: Duas Camadas Complementares

O Ceteris separa validação determinística de raciocínio via LLM em duas camadas:

1. **CLI local (`ceteris` no seu terminal comum):** executa verificações determinísticas de custo zero (`ceteris init`, `ceteris status`, `ceteris check`, `ceteris search`, `ceteris skills list`, `ceteris doctor`) sem gastar tokens do modelo.
2. **Antigravity CLI (`agy` aberto na pasta do artigo):** lê automaticamente `AGENTS.md`, `.agent/rules/core.md` e as 17 skills em `.agent/skills/*/SKILL.md`, orquestrando 4 subagentes com isolamento de contexto (`research-agent`, `empirical-agent`, `writing-agent`, `audit-agent`) governados por `STATE.md`.

### Invariantes Globais (Inegociáveis)
- **State-First:** todo subagente lê `STATE.md` antes de agir e recusa execução se o gate pré-requisito não estiver `APPROVED` (gate humano) ou `PASS` (gate automático `IN`). Nenhum agente pode aprovar um gate humano.
- **No Fabrication:** proibição absoluta de inventar chaves BibTeX, DOIs, URLs, coeficientes, erros-padrão, tamanhos amostrais ou demonstrações não verificadas.
- **Minimal Handoffs:** contratos entre fases ficam em `artifacts/01..06*.md` (teto de ~1.500 tokens), evitando contexto degradado entre agentes.
- **Veto Authority:** qualquer `VETO` emitido por `in-integrity-veto` trava o avanço de fase até que todas as violações listadas em `artifacts/06_integrity_audit.md` sejam corrigidas.

---

## 2. Função de Cada Fase e Gate

| Fase / Gate | Subagente | Skills Carregadas | Workflow | Artefato / Saída | Função Principal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Inicialização** | Pesquisador / CLI | — | `init-paper.md` | `STATE.md`, árvore de pastas | Configurar metadados (`paper_id`, `title`, `language`, `active_domains`) e zerar todos os gates para `PENDING`. |
| **Fase 1 — Concepção** | `research-agent` | `or-advisor`, `rv-journals-jel` | `phase-1-conception.md` | `artifacts/01_design.md` | Transformar um tema amplo em pergunta falsificável, mecanismo econômico, contribuição marginal, recorte fora de escopo, códigos JEL oficiais da AEA e normas do periódico-alvo. |
| **Human Gate 1** | Pesquisador | — | Edição manual | `STATE.md` | Aprovar o desenho da pesquisa e travar até 2 domínios ativos (`gate_1_design: "APPROVED"`). |
| **Fase 2 — Injeção de Domínio** | Todos os 4 subagentes | Até 2 em `active_domains`: `te-economic-theory`, `em-econometrics`, `dv-development-economics`, `ei-industrial-organization` | Injetada automaticamente (Fases 3–7) | Restrições metodológicas ativas | Não é uma etapa isolada na sequência: as *Domain Skills* ativas injetam checklists específicos da subárea (identificação, teoria, estimação e inferência) ao longo das Fases 3 a 7. |
| **Fase 3 — Literatura & Rigor** | `research-agent` → `empirical-agent` | `lt-literature-review`, `rg-methodological-rigor` + domínios ativos | `phase-3-literature.md` | `paper/refs.bib`, `artifacts/02_lit_matrix.md`, `artifacts/03_rigor_audit.md` | Buscar referências reais com DOI/URL via OpenAlex/Crossref/Zotero, mapear lacunas da literatura, auditar endogeneidade ex-ante e travar `Permitted Inferential Scope` (`CAUSAL`, `CONDITIONAL_ASSOCIATION`, `DESCRIPTIVE_PREDICTIVE` ou `THEORETICAL_DEDUCTIVE`). |
| **Human Gate 2** | Pesquisador | — | Edição manual | `STATE.md` | Aprovar matriz bibliográfica e escopo inferencial (`gate_2_lit_rigor: "APPROVED"`). |
| **Fase 4 — Dados, Formalização & Código** | `empirical-agent` | `dd-data-lineage`, `mt-math-formalization`, `cd-econometric-code` + domínios ativos | `phase-4-analysis.md` | `artifacts/04_data_lineage.md`, equações em `paper/sections/03_method.tex`, `code/scripts/`, `code/outputs/` | Documentar linhagem completa dos dados, verificar derivações (CPO/CSO) e notação unificada, e rodar scripts reprodutíveis gravando resultados legíveis por máquina em `code/outputs/`. |
| **Fase 5 — Visualização & Tabelas** | `empirical-agent` | `vz-tables-figures` + domínios ativos | `phase-5-visualization.md` | `paper/tables/*.tex`, `paper/figures/*` | Converter `code/outputs/` programaticamente em tabelas LaTeX (`booktabs`) e gráficos vetoriais publicáveis com intervalos de confiança. |
| **Auto Gate A** | `audit-agent` (read-only) | `in-integrity-veto` + domínios ativos | `integrity-gate.md` | `artifacts/06_integrity_audit.md`, `STATE.md` | Verificar reprodutibilidade de `code/outputs/` e correspondência numérica exata com `paper/tables/` (`gate_a_empirical_in: "PASS"` ou `"VETO"`). |
| **Human Gate 3** | Pesquisador | — | Edição manual | `STATE.md` | Validar economicamente tabelas/figuras e liberar a redação (`gate_3_results: "APPROVED"`). |
| **Fase 6 — Redação & Voz Autoral** | `writing-agent` | `ec-scientific-writing` → `dn-dense-anti-ai-prose` + domínios ativos | `phase-6-writing.md` | `paper/sections/*.tex` | Redigir **uma seção por invocação** ancorada nos artefatos, `code/outputs/` e `paper/refs.bib`; remover clichês de IA via `check_ai_cliches.py`; marcar trechos centrais com `% [HUMAN REWRITE | reason: ...]`. |
| **Edição Humana de Voz** | Pesquisador | — | Edição manual | `paper/sections/*.tex`, `STATE.md` | Reescrever cada trecho marcado com `[HUMAN REWRITE]` na sua própria voz autoral, remover os comentários de marcação e definir `gate_human_voice: "COMPLETED"`. |
| **Auto Gate B** | `audit-agent` (read-only) | `in-integrity-veto` + domínios ativos | `integrity-gate.md` + `ceteris check` | `artifacts/06_integrity_audit.md`, `STATE.md` | Executar as 4 checagens vinculantes (BibTeX + DOI/URL, Evidence Binding vs. `code/outputs/`, Escopo Causal vs. `03_rigor_audit.md`, zero `[HUMAN REWRITE]`/`TBD`/clichês) emitindo `gate_b_manuscript_in: "PASS"` ou `"VETO"`. |
| **Fase 7 — Parecer Hostil & Submissão** | `audit-agent` → `writing-agent` | `re-referee-2` → `sb-submission` | `phase-7-review.md` | `artifacts/05_referee_report.md`, `paper/submission/*`, `paper/main.tex` | Gerar parecer crítico padrão periódico top (`M1..Mk`, `m1..mj`), revisar o manuscrito (reexecutando o Gate B se houver mudança substantiva) e consolidar `cover_letter.md` + `response_to_referees.md`. |
| **Human Gate Final** | Pesquisador | — | Edição manual | `STATE.md` | Aprovação final de envio (`gate_4_submission: "APPROVED"`). |

---

## 3. Passo a Passo: Como Criar um Artigo do Zero

Nunca escreva seu artigo dentro da pasta do template `ceteris`. Crie sempre um repositório novo para cada artigo.

### Passo 0 — Criar o Repositório do Artigo e Validar Ambiente (Terminal)
```bash
gh repo create meu-artigo-econ --template zomcarlos/ceteris --private --clone
cd meu-artigo-econ
pip install -e .
ceteris init
ceteris doctor
```
No `ceteris init`, informe `paper_id`, `title` provisório, `language` (`en-US` ou `pt-BR`), `target_journal`, `jel_codes` e até 2 `active_domains` (ex.: `EM` para Econometria ou `DV, EM` para Microeconometria Aplicada).

Depois, abra o Antigravity dentro dessa pasta:
```bash
agy
```

### Passo 1 — Executar a Fase 1 no `agy` e Aprovar o Gate 1
Digite diretamente no chat do `agy` mencionando o workflow com `@`:
```text
Siga @.agent/workflows/phase-1-conception.md para o tema: transmissão dinâmica de choques monetários para o crédito corporativo via Local Projections.
```
Revise `artifacts/01_design.md`. Quando estiver satisfeito, edite `STATE.md` manualmente:
```yaml
active_domains: ["EM"]
gates:
  gate_1_design: "APPROVED"
```

### Passo 2 — Executar a Fase 3 (Literatura + Rigor) e Aprovar o Gate 2
No chat do `agy`:
```text
Siga @.agent/workflows/phase-3-literature.md
```
A qualquer momento, você também pode buscar e anexar entradas BibTeX validadas direto no terminal:
```bash
ceteris search "Estimation and Inference of Impulse Responses by Local Projections" --limit 3 --append 1
ceteris search --doi "10.3982/ECTA17813" --append 1
```
Revise `artifacts/02_lit_matrix.md`, `paper/refs.bib` e especialmente o `Permitted Inferential Scope` em `artifacts/03_rigor_audit.md`. Depois marque manualmente em `STATE.md`:
```yaml
  gate_2_lit_rigor: "APPROVED"
```

### Passo 3 — Inserir Dados, Rodar Fases 4–5 e Passar no Gate A + Gate 3
1. Coloque os dados brutos em `data/raw/` (ignorados pelo Git) e documente links públicos e passos de download em `data/README.md`.
2. No `agy`, execute análise e visualização em sequência:
   ```text
   Siga @.agent/workflows/phase-4-analysis.md
   ```
   ```text
   Siga @.agent/workflows/phase-5-visualization.md
   ```
3. Execute o Auto Gate A no `agy`:
   ```text
   Siga @.agent/workflows/integrity-gate.md
   ```
4. Após `gate_a_empirical_in: "PASS"`, revise `paper/tables/` e `paper/figures/` e marque em `STATE.md`:
   ```yaml
     gate_3_results: "APPROVED"
   ```

### Passo 4 — Redigir Seção por Seção (Fase 6), Reescrever com Voz Autoral e Passar no Gate B
No `agy`, rode a Fase 6 **uma seção de cada vez**:
```text
Siga @.agent/workflows/phase-6-writing.md para paper/sections/01_intro.tex
```
Repita para `02_lit.tex`, `03_method.tex`, `04_results.tex` e `05_conclusion.tex`.

Ao final de cada seção, a skill `dn-dense-anti-ai-prose` retorna uma lista numerada dos pontos `% [HUMAN REWRITE | reason: ...]`:
1. Reescreva esses trechos diretamente no `.tex` com sua intuição econômica autoral e remova os comentários `% [HUMAN REWRITE ...]`.
2. Quando todas as seções estiverem revisadas, marque `gate_human_voice: "COMPLETED"` em `STATE.md`.
3. Rode a checagem local determinística no terminal:
   ```bash
   ceteris check
   ```
4. Com `VERDICT: PASS`, rode o Auto Gate B no `agy` para validar lastro numérico (*Evidence Binding*) e escopo causal:
   ```text
   Siga @.agent/workflows/integrity-gate.md
   ```
   Se retornar `VETO`, corrija cada `arquivo:linha` apontado em `artifacts/06_integrity_audit.md` e reexecute até obter `gate_b_manuscript_in: "PASS"`.

### Passo 5 — Parecer Hostil, Pacote de Submissão e Compilação PDF (Fase 7)
1. No `agy`, rode a Fase 7:
   ```text
   Siga @.agent/workflows/phase-7-review.md
   ```
   Primeiro `re-referee-2` gera `artifacts/05_referee_report.md`. Enderece as objeções maiores (rodando `integrity-gate.md` novamente se houver edição substantiva) e, em seguida, `sb-submission` gera `paper/submission/cover_letter.md` e `paper/submission/response_to_referees.md`.
2. Compile o PDF final no terminal:
   ```bash
   cd paper && pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
   ```
3. Marque `gate_4_submission: "APPROVED"` em `STATE.md` e suba ao GitHub (`git push`).

---

## 4. Invocação Direta de Skills e Cola Rápida

Todas as 17 skills em `.agent/skills/` também funcionam como slash commands nativos no `agy` (ex.: `/or-advisor`, `/rg-methodological-rigor`, `/dn-dense-anti-ai-prose`, `/in-integrity-veto`).

| Ação | Onde | Comando / Prompt |
| :--- | :--- | :--- |
| Ver fase e status dos gates | Terminal | `ceteris status` |
| Listar skills instaladas/ativas | Terminal | `ceteris skills list` |
| Buscar e anexar BibTeX validado | Terminal | `ceteris search "<termo>" --append 1` |
| Rodar gate determinístico local | Terminal | `ceteris check` |
| Executar uma fase do pipeline | Chat do `agy` | `Siga @.agent/workflows/<workflow>.md` |
| Aprovar um gate humano | Editor | Editar `STATE.md` (`"PENDING"` → `"APPROVED"` / `"COMPLETED"`) |
