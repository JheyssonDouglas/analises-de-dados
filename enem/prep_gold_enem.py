"""
Pré-processador ENEM 2024 — gera gold layers a partir dos microdados brutos.
Lê os arquivos grandes em chunks para economizar memória e salva CSVs pequenos.
Execute uma única vez antes de rodar o notebook.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from collections import defaultdict

BASE = Path(__file__).parent / "microdados_enem_2024" / "DADOS"
OUT  = Path(__file__).parent
CHUNK = 200_000

# ── mapeamentos de domínio ────────────────────────────────────────────────
SEXO_MAP = {"M": "Masculino", "F": "Feminino"}
RACA_MAP = {0: "Não declarado", 1: "Branca", 2: "Preta",
            3: "Parda", 4: "Amarela", 5: "Indígena"}

# Q007 = Renda mensal da família (2024)
RENDA_MAP = {
    "A": "Nenhuma renda",    "B": "Até R$1.320",      "C": "R$1.320–R$1.980",
    "D": "R$1.980–R$2.640", "E": "R$2.640–R$3.300",   "F": "R$3.300–R$3.960",
    "G": "R$3.960–R$5.280", "H": "R$5.280–R$6.600",   "I": "R$6.600–R$7.920",
    "J": "R$7.920–R$9.240", "K": "R$9.240–R$10.560",  "L": "R$10.560–R$13.200",
    "M": "R$13.200–R$15.840","N": "R$15.840–R$19.800","O": "R$19.800–R$26.400",
    "P": "R$26.400–R$39.600","Q": "Acima de R$39.600",
}
RENDA_ORDER = list(RENDA_MAP.values())

# Q001 = Escolaridade do pai, Q002 = Escolaridade da mãe
ESCOL_PAI_MAP = {
    "A": "Nunca estudou",      "B": "Até 5º ano EF",
    "C": "6º ao 9º ano EF",   "D": "EF completo",
    "E": "EM incompleto",      "F": "EM completo",
    "G": "ES incompleto",      "H": "ES completo",
}

ESCOLA_MAP = {1.0: "Federal", 2.0: "Estadual", 3.0: "Municipal", 4.0: "Privada"}
FAIXA_MAP  = {
    1: "< 17 anos", 2: "17 anos", 3: "18 anos", 4: "19 anos",
    5: "20 anos",   6: "21 anos", 7: "22 anos", 8: "23 anos",
    9: "24 anos",  10: "25 anos",11: "26–30 anos",12: "31–35 anos",
   13: "36–40 anos",14: "41–45 anos",15: "46–50 anos",16: "51–55 anos",
   17: "56–60 anos",18: "61–65 anos",19: "66–70 anos",20: "> 70 anos",
}

SCORE_COLS = ["NU_NOTA_CN","NU_NOTA_CH","NU_NOTA_LC","NU_NOTA_MT","NU_NOTA_REDACAO"]
COMP_COLS  = ["NU_NOTA_COMP1","NU_NOTA_COMP2","NU_NOTA_COMP3","NU_NOTA_COMP4","NU_NOTA_COMP5"]


def accumulate(acc_sum, acc_cnt, key, series):
    valid = series.dropna()
    acc_sum[key] += valid.sum()
    acc_cnt[key] += len(valid)


# ── RESULTADOS ────────────────────────────────────────────────────────────
print("Processando RESULTADOS_2024.csv...")
uf_sum   = defaultdict(lambda: defaultdict(float))
uf_cnt   = defaultdict(lambda: defaultdict(int))
esc_sum  = defaultdict(lambda: defaultdict(float))
esc_cnt  = defaultdict(lambda: defaultdict(int))
comp_sum = defaultdict(float)
comp_cnt = 0

for i, chunk in enumerate(pd.read_csv(
        BASE / "RESULTADOS_2024.csv", encoding="latin1", sep=";",
        usecols=["SG_UF_PROVA","TP_DEPENDENCIA_ADM_ESC",
                 "TP_PRESENCA_CN","TP_PRESENCA_CH","TP_PRESENCA_LC","TP_PRESENCA_MT"]
                + SCORE_COLS + COMP_COLS,
        chunksize=CHUNK, low_memory=False)):

    pres = ((chunk["TP_PRESENCA_CN"]==1) & (chunk["TP_PRESENCA_CH"]==1) &
            (chunk["TP_PRESENCA_LC"]==1) & (chunk["TP_PRESENCA_MT"]==1))
    ch = chunk[pres].copy()
    ch["nota_geral"] = ch[SCORE_COLS].mean(axis=1)
    all_cols = SCORE_COLS + ["nota_geral"]

    for uf, grp in ch.groupby("SG_UF_PROVA"):
        for col in all_cols:
            v = grp[col].dropna()
            uf_sum[uf][col] += v.sum(); uf_cnt[uf][col] += len(v)

    ch["escola_label"] = ch["TP_DEPENDENCIA_ADM_ESC"].map(ESCOLA_MAP)
    for esc, grp in ch.groupby("escola_label"):
        for col in all_cols:
            v = grp[col].dropna()
            esc_sum[esc][col] += v.sum(); esc_cnt[esc][col] += len(v)

    ch_red = ch[ch["NU_NOTA_REDACAO"] > 0]
    for col in COMP_COLS:
        comp_sum[col] += ch_red[col].sum()
    comp_cnt += len(ch_red)

    print(f"  chunk {i+1:02d}")


def build_df(sum_dict, cnt_dict, key_col, all_cols):
    rows = []
    for key in sum_dict:
        row = {key_col: key}
        row["n_participantes"] = cnt_dict[key].get("nota_geral", 0)
        for col in all_cols:
            c = cnt_dict[key][col]
            label = col.replace("NU_NOTA_", "nota_").lower()
            row[label] = round(sum_dict[key][col] / c, 2) if c else None
        rows.append(row)
    return pd.DataFrame(rows)


all_cols = SCORE_COLS + ["nota_geral"]
df_uf     = build_df(uf_sum,  uf_cnt,  "uf",          all_cols).sort_values("nota_geral", ascending=False)
df_escola = build_df(esc_sum, esc_cnt, "escola_tipo",  all_cols)

df_comp = pd.DataFrame([{
    "competencia": label,
    "media": round(comp_sum[col] / comp_cnt, 2),
} for col, label in zip(COMP_COLS, [
    "C1 — Domínio da Norma Culta",
    "C2 — Compreensão do Tema",
    "C3 — Argumentação e Seleção de Informações",
    "C4 — Conhecimento dos Mecanismos Linguísticos",
    "C5 — Proposta de Intervenção Social",
])])

# ── PARTICIPANTES ─────────────────────────────────────────────────────────
print("\nProcessando PARTICIPANTES_2024.csv...")
sexo_cnt  = defaultdict(int)
raca_cnt  = defaultdict(int)
renda_cnt = defaultdict(int)
faixa_cnt = defaultdict(int)
escol_pai_cnt = defaultdict(int)
escol_mae_cnt = defaultdict(int)
total_part = 0

for i, chunk in enumerate(pd.read_csv(
        BASE / "PARTICIPANTES_2024.csv", encoding="latin1", sep=";",
        usecols=["TP_SEXO","TP_COR_RACA","Q007","Q001","Q002",
                 "TP_FAIXA_ETARIA","IN_TREINEIRO"],
        chunksize=CHUNK, low_memory=False)):

    ch = chunk[chunk["IN_TREINEIRO"] == 0]
    total_part += len(ch)

    for val, cnt in ch["TP_SEXO"].map(SEXO_MAP).value_counts().items():
        sexo_cnt[val] += cnt
    for val, cnt in ch["TP_COR_RACA"].map(RACA_MAP).value_counts().items():
        raca_cnt[val] += cnt
    for val, cnt in ch["Q007"].map(RENDA_MAP).value_counts().items():
        renda_cnt[val] += cnt
    for val, cnt in ch["TP_FAIXA_ETARIA"].map(FAIXA_MAP).value_counts().items():
        faixa_cnt[val] += cnt
    for val, cnt in ch["Q001"].map(ESCOL_PAI_MAP).value_counts().items():
        escol_pai_cnt[val] += cnt
    for val, cnt in ch["Q002"].map(ESCOL_PAI_MAP).value_counts().items():
        escol_mae_cnt[val] += cnt

    print(f"  chunk {i+1:02d}")


def make_df(cnt_dict):
    total = sum(cnt_dict.values())
    rows = [{"grupo": k, "count": v, "pct": round(v / total * 100, 2)}
            for k, v in cnt_dict.items()]
    return pd.DataFrame(rows).sort_values("count", ascending=False)


df_sexo      = make_df(sexo_cnt)
df_raca      = make_df(raca_cnt)
df_renda     = make_df(renda_cnt)
df_faixa     = make_df(faixa_cnt)
df_escol_pai = make_df(escol_pai_cnt).rename(columns={"grupo":"escolaridade"})
df_escol_mae = make_df(escol_mae_cnt).rename(columns={"grupo":"escolaridade"})

# ── salva ─────────────────────────────────────────────────────────────────
outputs = {
    "gold_enem_por_uf.csv":              df_uf,
    "gold_enem_por_escola.csv":          df_escola,
    "gold_enem_redacao_componentes.csv": df_comp,
    "gold_enem_por_sexo.csv":            df_sexo,
    "gold_enem_por_raca.csv":            df_raca,
    "gold_enem_por_renda.csv":           df_renda,
    "gold_enem_por_faixa_etaria.csv":    df_faixa,
    "gold_enem_escolaridade_pai.csv":    df_escol_pai,
    "gold_enem_escolaridade_mae.csv":    df_escol_mae,
}
for fname, df in outputs.items():
    df.to_csv(OUT / fname, index=False)
    print(f"  Salvo: {fname} ({len(df)} linhas)")

print(f"\nTotal participantes (excl. treineiros): {total_part:,}")
print("Concluído!")
