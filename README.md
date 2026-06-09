# 📊 Análises de Dados — Portfólio

> Repositório de projetos de análise de dados desenvolvidos com Python. Cada análise segue uma estrutura padronizada com exploração, tratamento, análise estatística e visualizações.

---

## 🗂️ Projetos

| Projeto | Fonte | Período | Status |
|---------|-------|---------|--------|
| [✈️ Voos ANAC](./voos%20anac/) | ANAC — VRA | 2022–2026 | ✅ Concluído |
| [🚗 Acidentes PRF](./acidentes%20nas%20rodovias%20federais%20%28prf%29/) | PRF | 2014–2024 | ✅ Concluído |
| [📝 ENEM 2024](./enem/) | INEP | 2024 | ✅ Concluído |

---

## ✈️ Voos ANAC (2022–2026)

**Objetivo:** avaliar o desempenho operacional das companhias aéreas que atuam no Brasil em termos de pontualidade, cancelamentos e participação de mercado.

**Destaques:**
- 81 companhias aéreas · 52 meses · testes Kruskal-Wallis e Spearman
- Score composto de performance · 14 visualizações

→ **[Ver análise completa](./voos%20anac/)**

---

## 🚗 Acidentes PRF (2014–2024)

**Objetivo:** identificar padrões de acidentes em rodovias federais, as causas mais frequentes e letais, e ranquear estados por periculosidade.

**Destaques:**
- ~947 mil acidentes · 10 anos · 27 estados
- Análise de causas, tipos, horários e condições externas
- Ranking de periculosidade por estado com score composto · 10 visualizações

→ **[Ver análise completa](./acidentes%20nas%20rodovias%20federais%20%28prf%29/)**

---

## 📝 ENEM 2024

**Objetivo:** explorar desigualdades educacionais no Brasil a partir dos microdados do ENEM 2024, com foco em escola pública vs. privada, desigualdade regional e perfil socioeconômico dos participantes.

**Destaques:**
- 3,48 milhões de participantes · processamento de 2 GB via chunking
- Pipeline bronze → gold layer · 9 visualizações · radar das competências

→ **[Ver análise completa](./enem/)**

---

## 🛠️ Stack Técnica

| Categoria | Tecnologias |
|-----------|-------------|
| Linguagem | Python 3.11 |
| Manipulação de dados | pandas, numpy |
| Visualização | matplotlib, seaborn |
| Estatística | scipy, statsmodels |
| Ambiente | JupyterLab |

---

## 📐 Padrão das Análises

Cada projeto segue a mesma estrutura de notebook:

1. **Contexto e objetivos** — perguntas de negócio a serem respondidas
2. **Setup e carregamento** — imports, configurações, leitura dos dados
3. **Qualidade dos dados** — nulos, outliers, tipos de variáveis
4. **Análise exploratória** — distribuições, volumes, visão geral
5. **Análise temática** — aprofundamento nos temas centrais
6. **Análise estatística** — testes de hipóteses, correlações
7. **Score / Ranking** — métrica composta quando aplicável
8. **Insights e conclusões** — achados, limitações, próximos passos

---

## 👤 Autor

**Jheysson Douglas**
- GitHub: [@jheyssondouglas](https://github.com/jheyssondouglas)
- Linkedin: [jheyssondouglas](https://www.linkedin.com/in/jheyssondouglas/)
- Email: jheyssonx@gmail.com

---

*Portfólio em constante evolução — novos projetos adicionados regularmente.*
