---
name: ei-economia-industrial
description: Injete nas Fases 3 a 7 quando active_domains contiver EI para estruturar análise de mercados, poder de mercado, regulação, demanda estrutural e leilões.
phase: domain
subagent: "research-agent | empirical-agent | writing-agent | audit-agent"
---

# EI — Economia Industrial & Regulação

## Objetivo
Assegurar rigor teórico e empírico em Organização Industrial Empírica (NEIO), concorrência, regulação econômica, estimação de demanda/produção e desenho de leilões/mercados.

## Entradas Obrigatórias
- `STATE.md` (`"EI"` presente em `active_domains`)
- Artefatos ativos da fase corrente (`artifacts/01..04*`, `code/`, `paper/`)

## Procedimento
1. **Definição de Mercado e Ambiente Institucional:** delimitar mercado relevante (produto e dimensão geográfica), regime regulatório/tarifário (ex.: *price cap*, taxa de retorno, leilões regulados, despacho centralizado), barreiras à entrada e estrutura vertical/horizontal.
2. **Evitar Paradigma SCP Ingênuo:** nunca regredir preço ou lucro diretamente contra índices de concentração (HHI, $CR_4$) afirmando efeito causal de poder de mercado, dado que estrutura e *markup* são co-determinados em equilíbrio.
3. **Estimação de Demanda e Markups (quando aplicável):**
   - Explicitar endogeneidade de preço ($\mathbb{E}[\xi_{jt} p_{jt}] \neq 0$) e validade dos instrumentos (choques de custo, Hausman, BLP/características de rivais ou Gandhi-Houde).
   - Em modelos Logit/Nested Logit/BLP, explicitar bem externo (*outside good*), elasticidades próprias e cruzadas implícitas e modelo de conduta da oferta para recuperação de custos marginais.
4. **Funções de Produção e Produtividade (TFP):** tratar simultaneidade de escolha de insumos e atrito de saída via métodos de função de controle (Olley-Pakes, Levinsohn-Petrin, Ackerberg-Cave-Frazer ou Gandhi-Navarro-Rivers), distinguindo produtividade física (TFPQ) de receita (TFPR) quando preços da firma não são observados.
5. **Regulação e Leilões:** formalizar assimetria de informação (seleção adversa / risco moral), formato de leilão (1º preço, 2º preço, uniforme, multi-unidade), regras de lance de reserva e incentivos estratégicos dos participantes.

## Regras e Restrições
- Proibido confundir margem contábil observada com *markup* econômico ($(P - MC)/P$) sem justificar a mensuração do custo marginal econômico (incluindo custo de oportunidade).
- Proibido avaliar bem-estar (*welfare*) sem explicitar variação de excedente do consumidor, lucro das firmas e custo fiscal/peso morto.

## Formato de Saída
- Arquivo alvo: integrado aos artefatos, scripts e seções da fase ativa.
- Estrutura obrigatória: caracterização institucional/regulatória do setor -> conduta e equilíbrio das firmas -> estratégia de identificação de demanda/custo/conduta -> implicações de eficiência e bem-estar.

## Critério de Conclusão
- Endogeneidade simultânea de preço/quantidade/concentração e regras institucionais do setor regulado estão formalmente tratadas sem atalhos SCP inválidos.
