# Ceteris (PT-BR)

> *Framework multiagente orientado a artefatos para pesquisa rigorosa em Economia — com gates determinísticos de integridade.*

[Read in English](README.md)

## Por que o Ceteris existe?

O uso direto de LLMs em artigos de Economia falha de quatro formas recorrentes: **citações inventadas**, **coeficientes no texto divergentes dos logs reais**, **afirmações causais sem estratégia de identificação** e **prosa artificial padronizada**. O **Ceteris** opera sob uma máquina de estado explícita (`STATE.md`), 17 skills modulares sob demanda, 4 subagentes isolados e um **Gate Determinístico de Integridade (`IN`)** com poder de veto, utilizando apenas ferramentas locais e APIs acadêmicas gratuitas (OpenAlex / Crossref).

## Início Rápido (3 Comandos)

1. Clique em **"Use this template"** no GitHub (ou clone este repositório) para iniciar um novo artigo:
   ```bash
   pip install -e .
   ceteris init
   ceteris check
   ```
2. No Antigravity CLI, conduza cada etapa via workflows em `.agent/workflows/`:
   `/init-paper` → `/phase-1-concepcao` → `/phase-3-literatura` → `/phase-4-analise` → `/phase-5-visualizacao` → `/gate-integridade` → `/phase-6-redacao` → `/gate-integridade` → `/phase-7-revisao`.

## Comandos do Wrapper `ceteris`

| Comando | Descrição |
| :--- | :--- |
| `ceteris init` | Preenche `STATE.md` (ID, título, idioma `pt-BR`/`en-US`, periódico, JEL e até 2 domínios ativos) e valida pastas. |
| `ceteris status` | Exibe fase atual, domínios ativos e estado de cada gate (`PENDING`, `APPROVED`, `PASS`, `VETO`). |
| `ceteris check` | Executa localmente o Gate `IN` (`check_bib.py`, tags `[REESCRITA HUMANA]`/`TBD` e `check_ai_cliches.py`). |
| `ceteris search "<termo>"` | Consulta OpenAlex/Crossref gratuitamente (`--doi` suportado) e permite anexar BibTeX em `paper/refs.bib` (`--append 1`). |
| `ceteris skills list` | Lista as 13 *Core Skills* e as *Domain Skills* instaladas (`TE`, `EM`, `DV`, `EI`, etc.). |
| `ceteris doctor` | Verifica Python >= 3.10, Git, `pdflatex`/`latexmk`, acesso ao OpenAlex e integridade dos contratos YAML das skills. |

## Como Contribuir

Contribuições de novas *Domain Skills* (ex.: `MA` Macroeconomia, `FN` Finanças, `EP` Economia Pública, `CI` Comércio Internacional, `EA` Economia Ambiental) são bem-vindas. Consulte [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

Distribuído sob a licença [MIT](LICENSE).
