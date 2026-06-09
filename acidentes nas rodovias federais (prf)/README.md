# 🚗 Análise de Acidentes nas Rodovias Federais Brasileiras (2014–2024)

> Análise exploratória de quase 1 milhão de acidentes registrados pela Polícia Rodoviária Federal ao longo de 10 anos, com foco em causas, gravidade, padrões temporais e ranking de periculosidade por estado.

---

## 📌 Contexto

A PRF disponibiliza publicamente os boletins de ocorrência de acidentes em todas as rodovias federais do Brasil. Esta análise consolida **10 anos de dados (2014–2024)** em um único dataset com quase 1 milhão de registros, revelando padrões sobre o que causa mais mortes nas estradas brasileiras.

---

## 🎯 Perguntas Respondidas

| # | Pergunta |
|---|----------|
| 1 | O Brasil está ficando mais ou menos seguro nas estradas? |
| 2 | Quais são as causas mais frequentes — e quais matam mais? |
| 3 | Quando acontecem mais acidentes? (hora, dia, mês) |
| 4 | Colisão frontal é realmente o acidente mais letal? |
| 5 | Chuva e neblina causam mais mortes? |
| 6 | Quais estados e rodovias concentram mais riscos? |
| 7 | Qual é o ranking de periculosidade por estado? |

---

## 📂 Estrutura de Arquivos

```
acidentes nas rodovias federais (prf)/
├── analise_acidentes_prf.ipynb     # Notebook principal (28 células)
├── fig_01_evolucao_anual.png       # Acidentes e mortes por ano
├── fig_02_causas.png               # Causas: frequência vs letalidade
├── fig_03_temporal.png             # Hora, dia da semana e mês
├── fig_04_gravidade.png            # Proporção de acidentes fatais
├── fig_05_tipos_acidente.png       # Tipos: volume vs letalidade
├── fig_06_condicoes.png            # Clima e fase do dia
├── fig_07_por_estado.png           # Volume, mortes e mortalidade por UF
├── fig_08_rodovias.png             # Rodovias mais perigosas
├── fig_09_heatmap_uf_hora.png      # Mapa de calor estado × hora
└── fig_10_ranking_periculosidade.png  # Ranking final por estado
```

> O arquivo bruto `datatran20142024.csv` (210 MB) não está versionado. Disponível em [dados.gov.br](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf).

---

## 📊 Dataset

| Campo | Descrição |
|-------|-----------|
| `data_inversa` | Data do acidente |
| `dia_semana` | Dia da semana |
| `horario` | Hora do acidente |
| `uf` | Estado (UF) |
| `br` | Número da rodovia federal |
| `causa_acidente` | Causa principal |
| `tipo_acidente` | Tipo (colisão frontal, atropelamento, etc.) |
| `classificacao_acidente` | Com vítimas fatais / feridas / sem vítimas |
| `fase_dia` | Período (dia, noite, amanhecer, anoitecer) |
| `condicao_metereologica` | Tempo no momento do acidente |
| `mortos` | Número de mortos |
| `feridos` | Total de feridos |

**Volume:** ~947 mil registros · 27 estados · 2014–2024

---

## 🔬 Metodologia

### Limpeza e Preparação
- Remoção de registros com classificação `(null)`
- Padronização de categorias com diferenças de capitalização
- Extração de componentes temporais (ano, mês, hora, dia da semana)

### Análises Realizadas
- Séries temporais de volume e mortalidade (2014–2024)
- Análise de frequência vs. letalidade por causa e tipo de acidente
- Padrões temporais por hora, dia da semana e mês
- Análise de condições externas (meteorologia e fase do dia)
- Ranking de estados por múltiplos indicadores

### Score de Periculosidade por Estado

| KPI | Peso |
|-----|------|
| Taxa de mortalidade (mortos / 100 acidentes) | 40% |
| Proporção de acidentes fatais | 35% |
| Volume total de mortos (normalizado) | 25% |

---

## 💡 Principais Insights

- **Falta de atenção** é a causa mais frequente — mas causas como ultrapassagem indevida e álcool são muito mais letais por ocorrência
- **Plena noite** tem menos acidentes que o dia, mas **maior mortalidade** — álcool, sonolência e falta de visibilidade combinados
- **Colisão frontal** é sistematicamente o tipo de acidente mais letal
- A **pandemia de 2020** gerou queda visível no volume de acidentes por menor circulação de veículos
- Estados do **Norte e Nordeste** frequentemente lideram em taxa de mortalidade relativa

---

## 🛠️ Como Reproduzir

```bash
# 1. Baixe o dataset em dados.gov.br e coloque em:
#    acidentes nas rodovias federais (prf)/datatran20142024.csv

# 2. Instale as dependências
pip install pandas numpy matplotlib seaborn scipy

# 3. Execute o notebook
jupyter lab analise_acidentes_prf.ipynb
```

---

## 📚 Fonte dos Dados

- [PRF — Dados Abertos](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf)

---

*Análise desenvolvida por **Jheysson Douglas** — Junho/2026*
