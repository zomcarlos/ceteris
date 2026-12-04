# Ceteris

> *Ceteris paribus* — framework *zero-install*, baseado em skills e agnóstico de IA para pesquisa acadêmica rigorosa em Economia, com portões determinísticos anti-alucinação.

[English Version (EN-US)](README.md) | [Manual do Pesquisador (PT-BR)](HANDBOOK.pt-BR.md) | [Researcher Handbook (EN-US)](HANDBOOK.md)

[![Ceteris CI](https://github.com/zomcarlos/ceteris/actions/workflows/ci.yml/badge.svg)](https://github.com/zomcarlos/ceteris/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![Agent Skills Standard](https://img.shields.io/badge/Skills-agentskills.io-black.svg)](https://agentskills.io)

---

## O que é o Ceteris?

O **Ceteris** evita os erros clássicos de LLMs na escrita científica em Economia — citações inventadas, números sem origem empírica, saltos causais indevidos e prosa genérica de IA — sem exigir CLI externa nem prender você a uma única ferramenta de IA:

- **Zero instalação:** Sem `pip install`, sem pacotes externos e sem APIs pagas. Basta criar um repositório a partir do template e abrir a pasta no seu agente de IA.
- **Fluxo linear por etapas:** Acione uma skill por etapa (`ceteris-design` -> `ceteris-literature` -> `ceteris-analysis` -> `ceteris-write` -> `ceteris-review`). Você não precisa passar argumentos antecipados — a skill faz apenas 1 a 3 perguntas curtas sobre o que realmente faltar.
- **Recapitulação a qualquer momento (`ceteris-recap`):** Após conversas longas, compactação de contexto (`/compact`) ou troca de IA, chame `ceteris-recap` para receber um resumo de 1 tela com o estágio atual, artefatos prontos, pendências e próximo passo exato.
- **Portão de Integridade determinístico (`ceteris-check`):** Auditoria somente-leitura (`PASS` / `VETO`) apoiada por scripts Python da biblioteca padrão (`tools/check_integrity.py`) verificando bibliografia, rastreabilidade numérica com `code/outputs/`, escopo causal travado, marcadores `[HUMAN REWRITE]` / `[REESCRITA HUMANA]` e clichês de IA em `en-US` e `pt-BR`.
- **Funciona em qualquer IA:** Padrão aberto [Agent Skills](https://agentskills.io) em `.agents/skills/` com entrypoints sem duplicação para **Antigravity (`agy`)**, **Claude Code**, **OpenAI Codex**, **Gemini CLI**, **Cursor**, **Windsurf** e **GitHub Copilot**.

---

## Início Rápido (Zero Instalação)

1. Clique em **Use this template** no GitHub (ou clone o repositório) e abra a pasta no seu agente de IA favorito:
   ```bash
   git clone https://github.com/zomcarlos/ceteris.git meu-artigo-economia
   cd meu-artigo-economia
   ```
2. Trabalhe direto no chat da IA acionando as skills em sequência:
   - **`ceteris-start`** — valida o ambiente (`Python`, `Git`, `LaTeX`, skills) e inicializa o `STATE.md` em 2–3 perguntas curtas.
   - **`ceteris-design`** *(Etapa 1)* — pergunta falsificável, mecanismo, contribuição, escopo, JEL e periódico-alvo (`artifacts/01_design.md`).
   - **`ceteris-literature`** *(Etapa 2)* — busca verificada no OpenAlex/Crossref (`paper/refs.bib`), matriz de literatura (`artifacts/02_lit_matrix.md`) e escopo inferencial travado (`artifacts/03_rigor_audit.md`).
   - **`ceteris-analysis`** *(Etapa 3)* — linhagem de dados (`artifacts/04_data_lineage.md`), formalização matemática, scripts reprodutíveis (`code/scripts/` -> `code/outputs/`), tabelas `booktabs` e figuras vetoriais.
   - **`ceteris-check`** — Portão de Integridade Empírica (`PASS` / `VETO`).
   - **`ceteris-write`** *(Etapa 4)* — redação de `paper/sections/*.tex` seção por seção, remoção de clichês de IA e inserção de marcadores `[HUMAN REWRITE]` para sua voz autoral.
   - **`ceteris-check`** — Portão de Integridade do Manuscrito (`PASS` / `VETO`) após você reescrever os trechos marcados.
   - **`ceteris-review`** *(Etapa 5)* — parecer hostil estilo Referee #2 (`artifacts/05_referee_report.md`) e pacote de submissão (`paper/submission/`).

Use **`ceteris-recap`** sempre que quiser situar-se no projeto, e **`ceteris-search`** para buscar e adicionar referências verificadas ao `paper/refs.bib`.

---

## Teste o Portão de Veto Determinístico Localmente

Sem instalar nada, execute a verificação no exemplo propositalmente quebrado em [`examples/veto-demo/`](examples/veto-demo/):

```bash
python3 tools/check_integrity.py --root examples/veto-demo
```

O script retorna código de saída `1` com `VERDICT: VETO`, acusando a citação órfã (`\cite{silva2024fake}`), a tag `[HUMAN REWRITE]` pendente e o clichê de IA (`"delve into"`).

---

## Documentação e Contribuição

- Guia completo de operação passo a passo: [HANDBOOK.pt-BR.md](HANDBOOK.pt-BR.md) (e [HANDBOOK.md](HANDBOOK.md) em inglês).
- Como adicionar novas skills de domínio (`MA`, `FN`, `EP`, `CI`, `EA`): [CONTRIBUTING.md](CONTRIBUTING.md).
- Licença: [MIT](LICENSE).
