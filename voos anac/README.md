# ✈️ Análise de Desempenho das Companhias Aéreas — ANAC (2022–2026)

> Análise exploratória e estatística do desempenho operacional das companhias aéreas que atuam no Brasil, com foco em pontualidade, cancelamentos e tendências de mercado.

---

## 📌 Contexto

A Agência Nacional de Aviação Civil (ANAC) publica mensalmente dados de pontualidade e regularidade de voos (programa VRA). Esta análise utiliza um **dataset gold** — pré-agregado no nível mensal por companhia — cobrindo **52 meses** entre janeiro/2022 e março/2026.

---

## 🎯 Perguntas de Negócio Respondidas

| # | Pergunta |
|---|----------|
| 1 | Qual a concentração de mercado entre as companhias aéreas? |
| 2 | Como evoluiu o volume de voos ao longo dos anos? |
| 3 | Qual companhia doméstica cancela mais? E com qual sazonalidade? |
| 4 | Há diferença estatisticamente significativa nos atrasos entre Azul, Gol e LATAM? |
| 5 | Atraso de partida e chegada são correlacionados? |
| 6 | Qual é o ranking de performance composto das companhias? |
| 7 | Como o mercado internacional se comporta vs. o doméstico? |

---

## 📂 Estrutura de Arquivos

```
voos anac/
├── analise_voos_anac.ipynb          # Notebook principal (34 células)
├── agg_airline_performance-2026-06-09.csv   # Dataset gold (camada de análise)
├── fig_01_market_overview.png       # Top 20 companhias + participação de mercado
├── fig_02_market_evolution.png      # Evolução mensal do mercado
├── fig_03_market_share_domestic.png # Market share doméstico (área empilhada)
├── fig_04_volume_domestic.png       # Volume mensal — Azul, Gol, LATAM
├── fig_05_cancellation_rate.png     # Boxplot + barras de cancelamento
├── fig_06_cancellation_heatmap.png  # Heatmap mês × companhia
├── fig_07_delay_annual.png          # Atraso anual — 3 indicadores
├── fig_08_scatter_cancel_delay.png  # Dispersão cancelamento × atraso
├── fig_09_seasonality.png           # Sazonalidade mensal
├── fig_10_yoy_growth.png            # Crescimento YoY (%)
├── fig_11_spearman_corr.png         # Matriz de correlação de Spearman
├── fig_12_radar_performance.png     # Radar chart — 4 dimensões
├── fig_13_ranking_score.png         # Ranking final por score composto
└── fig_14_international.png        # Destaque companhias internacionais
```

---

## 📊 Dataset

| Campo | Descrição |
|-------|-----------|
| `airline_icao` | Código ICAO da companhia (ex.: AZU, GLO, TAM) |
| `year` / `month` | Período de referência |
| `total_flights` | Voos programados no mês |
| `completed_flights` | Voos realizados |
| `cancelled_flights` | Voos cancelados |
| `cancellation_rate_pct` | Taxa de cancelamento (%) |
| `avg_departure_delay_min` | Atraso médio de partida (minutos) |
| `avg_arrival_delay_min` | Atraso médio de chegada (minutos) |
| `flights_delayed_gt15min` | Voos com atraso > 15 min |
| `delay_rate_pct` | Taxa de voos atrasados >15 min (%) |

**Volume:** 452 registros · 81 companhias únicas · 2022–2026

---

## 🔬 Metodologia

### Exploração e Limpeza
- Identificação e tratamento de outliers (atrasos > P99)
- Análise de nulos por coluna
- Construção de variável de participação de mercado mensal

### Análise Descritiva
- Séries temporais de volume, cancelamento e atraso
- Análise de sazonalidade por mês do ano
- Crescimento ano a ano (YoY) por companhia

### Análise Estatística
- **Kruskal-Wallis** — teste não paramétrico para comparar distribuições entre companhias
- **Correlação de Spearman** — relação entre indicadores de pontualidade
- Normalização **min-max** para construção do score composto

### Score Composto de Performance

| KPI | Peso |
|-----|------|
| Taxa de cancelamento | 35% |
| Atraso médio de partida | 25% |
| Atraso médio de chegada | 20% |
| Taxa de voos atrasados >15 min | 20% |

Score varia de 0 (pior) a 100 (melhor). Aplicado apenas a companhias com ≥ 100 voos no período.

---

## 💡 Principais Insights

- **Concentração de mercado:** as 3 grandes domésticas (Azul, Gol, LATAM) dominam o mercado nacional
- **Sazonalidade:** janeiro, julho e dezembro concentram os piores indicadores de pontualidade
- **Correlação forte:** atraso de partida e chegada têm ρ de Spearman ≈ 0.95 — pontualidade na saída determina a chegada
- **Diferenças significativas:** o teste Kruskal-Wallis confirmou que as diferenças entre companhias **não são ruído** (p < 0.05)
- **Cancelamento ≠ atraso:** algumas companhias com alta taxa de cancelamento têm baixo atraso médio — operações distintas

---

## 🛠️ Como Reproduzir

```bash
# 1. instale as dependências
pip install pandas numpy matplotlib seaborn scipy scikit-learn statsmodels

# 2. execute o notebook
jupyter lab analise_voos_anac.ipynb
```

**Python:** 3.11+ | **Dependências principais:** pandas 2.x, matplotlib 3.x, seaborn 0.13, scipy 1.17, statsmodels 0.14

---

## 🔮 Próximos Passos

- [ ] Análise de **rotas específicas** (ex.: GRU-GIG) com dados de voo individual (camada bronze/silver)
- [ ] **Dashboard interativo** com Streamlit para atualização mensal
- [ ] **Modelo preditivo** de cancelamento com features de sazonalidade e volume
- [ ] Cruzamento com dados de **passageiros transportados (RPK)** para análise de receita

---

## 📚 Fonte dos Dados

- [ANAC — Dados de Pontualidade e Regularidade (VRA)](https://www.anac.gov.br/assuntos/dados-e-estatisticas/dados-estatisticos/dados-estatisticos)
- Dados públicos, atualizados mensalmente pela ANAC

---

*Análise desenvolvida por **Jheysson Douglas** — Junho/2026*
