# 📝 Análise do ENEM 2024 — Desempenho, Desigualdades e Perfil dos Participantes

> Análise completa do ENEM 2024 com 3,48 milhões de participantes, explorando desigualdades regionais, socioeconômicas e por tipo de escola, com processamento eficiente de 2 GB de dados via chunking.

---

## 📌 Contexto

O ENEM é o maior exame do Brasil e uma janela única para medir desigualdades educacionais. Os microdados do INEP incluem dois arquivos de 441 MB e 1,6 GB. Esta análise implementa uma **pipeline de pré-processamento** que gera gold layers compactos para análise eficiente.

---

## 🎯 Perguntas Respondidas

| # | Pergunta |
|---|----------|
| 1 | Quem são os participantes? (gênero, raça, renda, faixa etária) |
| 2 | Qual área do conhecimento tem a maior e menor média nacional? |
| 3 | Qual a diferença real de notas entre escola pública e privada? |
| 4 | Quais estados têm melhor e pior desempenho — e qual o gap? |
| 5 | Como a renda familiar se distribui entre os participantes? |
| 6 | Qual o nível de escolaridade dos pais dos participantes? |
| 7 | Qual competência da redação é mais fraca? |

---

## 📂 Estrutura de Arquivos

```
enem/
├── analise_enem_2024.ipynb              # Notebook principal (23 células)
├── prep_gold_enem.py                    # Script de pré-processamento
├── gold_enem_por_uf.csv                 # Notas médias por estado
├── gold_enem_por_escola.csv             # Notas por tipo de escola
├── gold_enem_redacao_componentes.csv    # Médias das 5 competências
├── gold_enem_por_sexo.csv               # Distribuição por gênero
├── gold_enem_por_raca.csv               # Distribuição por raça
├── gold_enem_por_renda.csv              # Distribuição por renda (Q007)
├── gold_enem_por_faixa_etaria.csv       # Distribuição por idade
├── gold_enem_escolaridade_pai.csv       # Escolaridade do pai (Q001)
├── gold_enem_escolaridade_mae.csv       # Escolaridade da mãe (Q002)
├── fig_01_perfil_participantes.png      # Perfil: gênero, raça, idade, renda
├── fig_02_medias_gerais.png             # Médias nacionais e por estado
├── fig_03_escola_tipo.png               # Público vs. privado + gap
├── fig_04_heatmap_uf_areas.png          # Heatmap nota × estado × área
├── fig_05_gap_regional.png              # Distância melhor/pior estado
├── fig_06_renda_participantes.png       # Distribuição de renda
├── fig_07_escolaridade_pais.png         # Escolaridade dos pais
├── fig_08_redacao_competencias.png      # Competências da redação
└── fig_09_ranking_estados.png           # Ranking final dos estados
```

> Os arquivos brutos (PARTICIPANTES_2024.csv ~441 MB e RESULTADOS_2024.csv ~1,6 GB) não estão versionados. Disponíveis no [portal do INEP](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem).

---

## ⚙️ Pipeline de Dados

```
Dados Brutos (2 GB)
      │
      ▼
prep_gold_enem.py         ← leitura em chunks de 200k linhas
      │
      ├── gold_enem_por_uf.csv
      ├── gold_enem_por_escola.csv
      ├── gold_enem_redacao_componentes.csv
      ├── gold_enem_por_sexo/raca/renda/faixa_etaria.csv
      └── gold_enem_escolaridade_pai/mae.csv
                                          │
                                          ▼
                              analise_enem_2024.ipynb   ← análise rápida
```

---

## 📊 Dataset (Gold Layers)

| Arquivo | Linhas | Conteúdo |
|---------|--------|----------|
| `gold_enem_por_uf.csv` | 27 | Nota média por estado e área |
| `gold_enem_por_escola.csv` | 4 | Federal / Estadual / Municipal / Privada |
| `gold_enem_redacao_componentes.csv` | 5 | C1 a C5 |
| `gold_enem_por_sexo.csv` | 2 | M / F |
| `gold_enem_por_raca.csv` | 6 | Branca / Parda / Preta / Amarela / Indígena / ND |
| `gold_enem_por_renda.csv` | 17 | Faixas A-Q de renda familiar |
| `gold_enem_por_faixa_etaria.csv` | 20 | < 17 anos a > 70 anos |

---

## 🔬 Metodologia

### Pré-processamento (prep_gold_enem.py)
- Leitura dos arquivos brutos em **chunks de 200k linhas** (economiza memória)
- Filtragem de participantes com **presença em todas as 4 provas**
- Exclusão de **treineiros** (IN_TREINEIRO = 1)
- Acumulação de somas e contagens para **médias ponderadas** corretas

### Análises no Notebook
- Perfil sociodemográfico dos participantes
- Comparação de médias por tipo de escola, estado e área
- Score composto de desempenho por estado (normalização min-max)
- Análise das 5 competências da redação (radar chart)

---

## 💡 Principais Insights

- **60%+ dos participantes** têm renda familiar abaixo de R$ 3.300 (2,5 salários mínimos)
- A diferença de notas entre **escola privada e estadual** pode superar **100 pontos por área**
- **Escolas federais** (IFs) superam as privadas em várias áreas — escola pública de qualidade funciona
- O **gap regional** (melhor vs. pior estado) é maior em **Matemática**
- **SP, SC e DF** lideram o ranking; **AM, PA e MA** ocupam as últimas posições
- A maioria dos pais dos participantes **não concluiu o Ensino Médio**

---

## 🛠️ Como Reproduzir

```bash
# 1. Baixe os microdados em inep.gov.br e coloque em:
#    enem/microdados_enem_2024/DADOS/PARTICIPANTES_2024.csv
#    enem/microdados_enem_2024/DADOS/RESULTADOS_2024.csv

# 2. Instale as dependências
pip install pandas numpy matplotlib seaborn

# 3. Gere os gold layers (execute uma vez)
cd enem/
python3 prep_gold_enem.py

# 4. Execute o notebook
jupyter lab analise_enem_2024.ipynb
```

**Tempo estimado do pré-processamento:** ~10 minutos (leitura de 6 GB de CSV)

---

## 📚 Fonte dos Dados

- [INEP — Microdados ENEM 2024](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem)

---

*Análise desenvolvida por **Jheysson Douglas** — Junho/2026*
