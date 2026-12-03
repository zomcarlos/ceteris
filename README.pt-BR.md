# Ceteris (PT-BR)

> *Framework multiagente orientado a artefatos para pesquisa rigorosa em Economia — com gates determinísticos de integridade.*

[Read in English](README.md) | [Handbook Completo (PT-BR)](HANDBOOK.pt-BR.md) | [Handbook (EN-US)](HANDBOOK.md)

## Por que o Ceteris existe?

O uso direto de LLMs em artigos de Economia falha de quatro formas recorrentes: **citações inventadas**, **coeficientes no texto divergentes dos logs reais**, **afirmações causais sem estratégia de identificação** e **prosa artificial padronizada**. O **Ceteris** opera sob uma máquina de estado explícita (`STATE.md`), 17 skills modulares em inglês sob demanda, 4 subagentes isolados e um **Gate Determinístico de Integridade (`IN`)** com poder de veto, utilizando apenas ferramentas locais e APIs acadêmicas gratuitas (OpenAlex / Crossref).

## Início Rápido (3 Comandos)

1. Crie um repositório limpo a partir do template (`gh repo create meu-artigo --template zomcarlos/ceteris --clone` ou botão **"Use this template"** no GitHub):
   ```bash
   pip install -e .
   ceteris init
   ceteris check
   ```
2. Abra a pasta do artigo no Antigravity CLI (`agy`) e conduza as fases referenciando os playbooks em `.agent/workflows/` (`phase-1-conception.md` → `phase-3-literature.md` → `phase-4-analysis.md` → `phase-5-visualization.md` → `integrity-gate.md` → `phase-6-writing.md` → `integrity-gate.md` → `phase-7-review.md`). Consulte o guia detalhado em [HANDBOOK.pt-BR.md](HANDBOOK.pt-BR.md).

## Comandos do Wrapper `ceteris`

| Comando | Descrição |
| :--- | :--- |
| `ceteris init` | Preenche `STATE.md` (ID, título, idioma `en-US`/`pt-BR`, periódico, JEL e até 2 domínios ativos) e valida pastas. |
| `ceteris status` | Exibe fase atual, domínios ativos e estado de cada gate (`PENDING`, `APPROVED`, `PASS`, `VETO`). |
| `ceteris check` | Executa localmente o Gate `IN` (`check_bib.py`, tags `[HUMAN REWRITE]`/`TBD` e `check_ai_cliches.py`). |
| `ceteris search "<termo>"` | Consulta OpenAlex/Crossref gratuitamente (`--doi` suportado) e permite anexar BibTeX em `paper/refs.bib` (`--append 1`). |
| `ceteris skills list` | Lista as 13 *Core Skills* e as *Domain Skills* instaladas (`TE`, `EM`, `DV`, `EI`, etc.). |
| `ceteris doctor` | Verifica Python >= 3.10, Git, `pdflatex`/`latexmk`, acesso ao OpenAlex e integridade dos contratos YAML das skills. |

## Como Contribuir

Contribuições de novas *Domain Skills* em inglês (ex.: `ma-macroeconomics`, `fn-finance`, `ep-public-economics`, `ci-international-trade`, `ea-environmental-economics`) são bem-vindas. Consulte [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

Distribuído sob a licença [MIT](LICENSE).
