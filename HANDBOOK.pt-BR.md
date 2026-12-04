# Manual do Pesquisador Ceteris (PT-BR)

[English Version (EN-US)](HANDBOOK.md) | [README em Português](README.pt-BR.md)

Este manual explica como conduzir um artigo científico em Economia da ideia inicial até a submissão usando o **Ceteris** em **qualquer agente de IA** (Antigravity `agy`, Claude Code, OpenAI Codex, Gemini CLI, Cursor, Windsurf, GitHub Copilot ou qualquer chat com acesso a arquivos).

---

## 1. Modelo Mental: Zero Instalação, Skill-First, Qualquer IA

O Ceteris **não exige instalar nenhuma CLI** nem pagar por APIs. Tudo fica no próprio repositório:
- **`AGENTS.md`** (espelhado via `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`): regras obrigatórias anti-alucinação e de rigor metodológico.
- **`.agents/skills/`** (com symlink em `.claude/skills`): 9 skills `ceteris-*` acionáveis pelo pesquisador + 4 módulos de domínio `domain-*` (`TE`, `EM`, `DV`, `EI`), no padrão aberto [Agent Skills](https://agentskills.io).
- **`STATE.md`**: máquina de estados enxuta guardando a etapa atual (`1`–`5`), domínios ativos, aprovações, verificações de integridade e `## Current Focus`.
- **`tools/`**: scripts Python 3.10+ da biblioteca padrão acionados automaticamente pelas skills para checagens determinísticas (`check_env.py`, `query_openalex.py`, `check_integrity.py`, `check_bib.py`, `check_ai_cliches.py`).

### Como as Skills Conversam Com Você (*Interactive-First Intake*)
Você **nunca** precisa decorar flags ou preencher formulários antecipados:
- Chame qualquer skill sem argumentos (ex.: `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`) ou envie suas anotações livres junto com o comando.
- A IA lê `STATE.md` e os artefatos existentes primeiro, infere metadados mecânicos automaticamente (`paper_id`, códigos JEL, domínios sugeridos) e faz **no máximo 1 a 3 perguntas curtas** apenas sobre o que realmente faltar.
- Ao final de cada etapa, a IA resume o entregável e pergunta no chat se pode aprovar e avançar — atualizando `STATE.md` somente após o seu "sim" explícito.
- Sempre que o chat ficar longo, após `/compact`, ou ao trocar de ferramenta de IA, acione **`ceteris-recap`** para receber um resumo imediato de 1 tela.

---

## 2. Como Acionar as Skills em Diferentes IAs

| Ferramenta de IA | Como Invocar |
| :--- | :--- |
| **Antigravity (`agy`)** | `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`, ... |
| **Claude Code** | `/ceteris-start`, `/ceteris-design`, `/ceteris-recap`, ... |
| **OpenAI Codex CLI** | `$ceteris-start` / `/ceteris-start` ou peça *"Execute `ceteris-start`"* |
| **Gemini CLI** | `/ceteris-start` ou peça *"Execute `ceteris-start`"* |
| **Cursor / Windsurf / Copilot / Outros** | Escreva no chat: *"Execute `ceteris-design` seguindo `AGENTS.md`"* |

---

## 3. Fluxo Completo em 5 Etapas

```text
ceteris-start
   │
   ▼
Etapa 1: ceteris-design      ──► artifacts/01_design.md               ──► Aprovação no chat
   │
   ▼
Etapa 2: ceteris-literature  ──► paper/refs.bib, 02_lit_matrix.md,    ──► Aprovação no chat
   │                             artifacts/03_rigor_audit.md (escopo)
   ▼
Etapa 3: ceteris-analysis    ──► 04_data_lineage.md, code/,           ──► ceteris-check (Empírico)
   │                             paper/tables/, paper/figures/            + Aprovação no chat
   ▼
Etapa 4: ceteris-write       ──► paper/sections/01..05*.tex           ──► Resolver [HUMAN REWRITE]
   │                             (sem clichês + voz autoral)              + ceteris-check (Manuscrito)
   ▼
Etapa 5: ceteris-review      ──► 05_referee_report.md,                ──► ceteris-check final (se editou)
                                 paper/submission/*                       + Aprovação no chat
```

*(Chame `ceteris-recap` a qualquer momento para se situar, ou `ceteris-search` para buscar e adicionar referências verificadas ao `paper/refs.bib`.)*

---

## 4. Guia Detalhado de Cada Skill e Etapa

### Início: `ceteris-start`
- **Quando usar:** Uma vez ao iniciar um artigo novo (ou resetar o template).
- **O que faz:** Executa `python3 tools/check_env.py` para checar Python, Git, LaTeX opcional e skills; faz 2–3 perguntas curtas (ideia/título provisório, idioma `en-US`/`pt-BR`, journal/subárea opcional); gera o `paper_id`, cria pastas faltantes e inicializa `STATE.md`.
- **Próximo passo:** `ceteris-design`.

### Utilitário a Qualquer Momento: `ceteris-recap`
- **Quando usar:** Após pausas, depois de `/compact`, no meio de uma etapa longa ou ao abrir o projeto em outra IA.
- **O que faz:** Estritamente somente-leitura. Lê `STATE.md`, inspeciona `artifacts/`, `code/outputs/`, `paper/` e `git status`, e entrega um resumo de 1 tela: barra de progresso (`[X/5]`), entregáveis prontos, vetos ou marcadores `[HUMAN REWRITE]` pendentes e o próximo comando exato.

### Utilitário a Qualquer Momento: `ceteris-search`
- **Quando usar:** Sempre que precisar buscar literatura real ou adicionar um DOI conhecido ao `paper/refs.bib`.
- **O que faz:** Aciona `python3 tools/query_openalex.py` (OpenAlex com fallback Crossref) e anexa entradas BibTeX deduplicadas por DOI (`--append INDEX --bib paper/refs.bib`) com `doi`/`url` verificáveis.

### Utilitário a Qualquer Momento: `ceteris-check` (Portão de Integridade)
- **Quando usar:** Em dois pontos obrigatórios — após a Etapa 3 (**Empirical Check**) e após a Etapa 4 / reescrita humana (**Manuscript Check**), além de após qualquer revisão substantiva na Etapa 5.
- **O que faz:** Estritamente **somente-leitura** sobre `paper/` e `code/`. Executa `python3 tools/check_integrity.py` + auditoria semântica de:
  1. **Bibliografia:** zero citações `\cite*` órfãs, toda entrada citada com `doi` ou `url`.
  2. **Rastreabilidade Numérica:** cada número no `.tex` e em `paper/tables/` bate literalmente com `code/outputs/`.
  3. **Escopo Inferencial:** força dos verbos respeita `Permitted Inferential Scope` travado em `artifacts/03_rigor_audit.md`.
  4. **Marcadores e Clichês:** zero `[HUMAN REWRITE]`, `[REESCRITA HUMANA]`, `TBD` ou clichês de IA em `en-US`/`pt-BR`.
- **Resultado:** Escreve `artifacts/06_integrity_audit.md` e atualiza `integrity.empirical_check` ou `integrity.manuscript_check` no `STATE.md` para `"PASS"` ou `"VETO"`. Qualquer falha dispara `VETO` com `arquivo:linha`.

---

### Etapa 1: `ceteris-design`
- **Função:** Transformar a ideia em pergunta falsificável, mecanismo econômico, hipótese rival, contribuição marginal em 3 linhas, fronteiras fora de escopo, 2–4 códigos JEL oficiais da AEA, periódico-alvo + plano B e até 2 `active_domains` (`TE`, `EM`, `DV`, `EI`).
- **Entregável:** `artifacts/01_design.md` + metadados no `STATE.md`.
- **Saída:** Confirme no chat -> `stage_1_design: "APPROVED"`.

### Etapa 2: `ceteris-literature`
- **Função:** Curar bibliografia 100% verificada e auditar a estratégia metodológica *antes* de escrever código.
- **Domínios carregados:** Até 2 módulos definidos em `active_domains` (`TE`, `EM`, `DV`, `EI`).
- **Entregáveis:**
  - `paper/refs.bib` (100% verificado via OpenAlex/Crossref ou Zotero local).
  - `artifacts/02_lit_matrix.md` (matriz comparativa por vertente + síntese da lacuna).
  - `artifacts/03_rigor_audit.md` (equação/modelo base, ameaças à validade, clusterização de erros-padrão, bateria de robustez e **`Permitted Inferential Scope`** travado: `CAUSAL`, `CONDITIONAL_ASSOCIATION`, `DESCRIPTIVE_PREDICTIVE` ou `THEORETICAL_DEDUCTIVE`).
- **Saída:** Confirme no chat -> `stage_2_literature: "APPROVED"`.

### Etapa 3: `ceteris-analysis`
- **Função:** Executar de forma iterativa e sem travas artificiais a linhagem de dados, formalização matemática (quando aplicável), scripts econométricos reprodutíveis e tabelas/figuras publicáveis.
- **Entregáveis:**
  - `artifacts/04_data_lineage.md` (fontes, filtros, deflatores, dicionário de variáveis).
  - Blocos matemáticos verificados em `paper/sections/03_method.tex` (quando aplicável).
  - Scripts numerados em `code/scripts/` exportando saídas auditáveis (`.csv`/`.json`/`.log`) em `code/outputs/`.
  - Tabelas `booktabs` geradas programaticamente em `paper/tables/` e figuras vetoriais em `paper/figures/`.
- **Saída:** Rode `ceteris-check` (`integrity.empirical_check: "PASS"`) e confirme no chat -> `stage_3_analysis: "APPROVED"`.

### Etapa 4: `ceteris-write`
- **Função:** Redigir `paper/sections/01_intro.tex` a `05_conclusion.tex` (e resumo em `paper/main.tex`) uma seção por vez, no idioma definido em `STATE.md` (`en-US` ou `pt-BR`).
- **Passe anti-IA automático:** Logo após redigir cada seção, a skill executa `python3 tools/check_ai_cliches.py`, remove enchimento verbal, verifica aderência ao escopo inferencial e insere até 10 marcadores cirúrgicos `% [HUMAN REWRITE | reason: ...]` nos trechos autorais críticos.
- **Ação do pesquisador:** Reescreva os trechos marcados com sua própria voz e apague as linhas de comentário `% [HUMAN REWRITE ...]`.
- **Saída:** Compilação limpa em `pdflatex`+`bibtex` (se instalado), `ceteris-check` (`integrity.manuscript_check: "PASS"`) e confirmação no chat -> `stage_4_writing: "APPROVED"`.

### Etapa 5: `ceteris-review`
- **Pré-requisito rígido:** `integrity.manuscript_check == "PASS"`.
- **Passo A (Referee #2):** Parecer hostil somente-leitura em `artifacts/05_referee_report.md` com objeções Maiores (`M1..Mk`) e Menores (`m1..mj`) e mitigações concretas. Se você editar o manuscrito para responder objeções, rode `ceteris-check` novamente antes do Passo B.
- **Passo B (Pacote de Submissão):** Checklist formal do periódico e anonimização, matriz ponto a ponto em `paper/submission/response_to_referees.md` e `paper/submission/cover_letter.md` (máximo 1 página).
- **Saída:** Confirme no chat -> `stage_5_submission: "APPROVED"`.

---

## 5. Módulos de Domínio (`active_domains` no `STATE.md`)

Escolha até **2** códigos no `STATE.md` (ex.: `active_domains: ["DV", "EM"]`) para injetar checklists de subárea nas Etapas 2–5:
- **`TE` (`domain-economic-theory`):** Primitivos, hipóteses, existência/unicidade de equilíbrio, provas, estática comparativa.
- **`EM` (`domain-econometrics`):** DGP, condições de momento, assintótica, séries temporais/painéis, clusterização/wild bootstrap.
- **`DV` (`domain-development`):** DiD escalonado (Callaway-Sant'Anna/Sun-Abraham), relevância/exclusão em IV, manipulação/janelas em RDD, pesos amostrais.
- **`EI` (`domain-industrial-org`):** Definição de mercado, rejeição de regressões SCP ingênuas, endogeneidade em demanda/BLP, TFPQ vs. TFPR, regulação e leilões.

Para contribuir com novos domínios (`MA` Macro, `FN` Finanças, `EP` Economia Pública), veja [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 6. Solução de Problemas e Dicas

- **Perdeu o fio da meada em uma conversa longa?** Rode `ceteris-recap` — não dependa do histórico do chat.
- **`ceteris-check` retornou `VETO`?** Abra `artifacts/06_integrity_audit.md` para ver cada violação com `arquivo:linha`, corrija na origem (`.tex`, `refs.bib` ou script) e rode `ceteris-check` novamente.
- **Compilação LaTeX:** Execute dentro de `paper/`:
  ```bash
  pdflatex -interaction=nonstopmode main.tex && bibtex main && pdflatex -interaction=nonstopmode main.tex
  ```
- **Execução direta dos scripts (opcional / CI):**
  - `python3 tools/check_env.py --skip-network`
  - `python3 tools/check_integrity.py`
  - `python3 tools/query_openalex.py --query "staggered difference in differences" --limit 5`
