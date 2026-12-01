---
name: em-econometria
description: Injete nas Fases 3 a 7 quando active_domains contiver EM para validar especificação, propriedades assintóticas, séries temporais, painéis e inferência.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# EM — Econometria

## Objetivo
Assegurar rigor na especificação econométrica, condições de regularidade/identificação, propriedades em amostras finitas e assintóticas, diagnósticos de séries temporais/painel e inferência válida.

## Entradas Obrigatórias
- `STATE.md` (`"EM"` presente em `active_domains`)
- Artefatos ativos da fase corrente (`artifacts/01..04*`, `code/`, `paper/`)

## Procedimento
1. explicitar o processo gerador de dados (DGP) assumido, condições de momento ($\mathbb{E}[u_i \mid X_i] = 0$ vs. $\mathbb{E}[Z_i' u_i] = 0$), exogeneidade estrita vs. sequencial em painéis e dimensão assintótica relevante ($N \to \infty$, $T \to \infty$ ou $(N,T) \to \infty$).
2. **Em Séries Temporais / Macroeconometria:** exigir testes de raiz unitária/estacionariedade (ADF, PP, KPSS), ordem de integração, cointegração (Johansen/Engle-Granger) quando aplicável, seleção parcimoniosa de defasagens (BIC/AIC), estabilidade dinâmica (raízes no círculo unitário), ausência de autocorrelação residual e correção HAC/Newey-West. Em exercícios de previsão, exigir janela *out-of-sample* estrita sem *data leakage* e teste de perda preditiva (ex.: Diebold-Mariano).
3. **Em Painéis e Dados Seccionais:** verificar viés de Nickell em painéis dinâmicos ($T$ curto com efeito fixo), adequação de GMM (Arellano-Bond/Blundell-Bond: teste AR(2) e proliferação de instrumentos no Hansen/Sargan), modelos não-lineares (efeitos marginais médios vs. na média e problema de parâmetros incidentais).
4. **Inferência:** justificar formalmente o estimador de variância (heterocedasticidade HC1/HC3, *cluster* no nível da atribuição/correlação espacial-temporal, *wild cluster bootstrap* quando número de *clusters* $< 40$).

## Regras e Restrições
- Proibido interpretar ausência de significância estatística ($p > 0{,}05$) como prova de efeito nulo sem reportar intervalo de confiança ou poder/MDE.
- Proibido comparar $R^2$ entre especificações com variáveis dependentes transformadas de modo distinto (ex.: $y$ vs. $\ln y$).
- Proibido selecionar especificações por *p-hacking* ou omissão seletiva de testes diagnósticos desfavoráveis.

## Formato de Saída
- Arquivo alvo: integrado ao artefato (`03_rigor_audit.md`, `04_data_lineage.md`), scripts (`code/`) ou seções (`paper/`) da fase corrente.
- Estrutura obrigatória em tabelas/resultados: ponto estimado, erro-padrão entre parênteses, especificação exata de efeitos fixos/defasagens, $N$ efetivo, número de *clusters* (se aplicável) e estatísticas diagnósticas pertinentes.

## Critério de Conclusão
- Estimador, hipóteses de consistência, testes diagnósticos e erros-padrão estão tecnicamente alinhados à estrutura de dependência dos dados.
