"""00_PROTOCOLO_FASE2_item25.md: series mensais D11, D21 e T30 (2019-2023) e regra R2.5 (2023)."""
import os, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados"); OUT = f"{D}/18. Revisao 5.0 - Fase 2/02. Resultados"
def col(df, pref): return next(c for c in df.columns if c.startswith(pref))
def carrega(ano):
    if ano <= 2022:
        r = pd.read_csv(f"{D}/14. Rio - frentes de valor/08. Custo em reais/00. Dados RAIS/rais{ano}_rio_cbo_saude.csv.gz", sep=";", encoding="latin-1", dtype=str)
    else:
        r = pd.read_csv(f"{D}/18. Revisao 5.0 - Fase 2/05. RAIS/rais{ano}_rio_cbo_saude.csv.gz", sep=";", dtype=str)
    r.columns = [c.strip() for c in r.columns]
    g = lambda p: r[col(r, p)].astype(str).str.strip()
    return pd.DataFrame(dict(ano=ano, mes=pd.to_numeric(g("Mês Desl") if any(c.startswith("Mês Desl") for c in r.columns) else g("Mês Desl"), errors="coerce"),
                             motivo=g("Motivo Desl").str.extract(r"(\d+)")[0], cbo=g("CBO"), nat=g("Natureza Jur").str.extract(r"(\d+)")[0]))
L = []
for a in range(2019, 2024):
    try: L.append(carrega(a))
    except Exception as e: print("falha", a, e)
R = pd.concat(L, ignore_index=True)
rows = []
for a in sorted(R.ano.unique()):
    for m in range(1, 13):
        x = R[(R.ano == a) & (R.mes == m)]
        rows.append(dict(ano=a, mes=m, D11=int((x.motivo.eq("11") & x.nat.isin(["3999", "3069"]) & x.cbo.isin(["225142", "223565"])).sum()),
                         D21=int((x.motivo.eq("21") & x.nat.isin(["3999", "3069"]) & x.cbo.isin(["225142", "223565"])).sum()),
                         T30=int((x.motivo.isin(["30", "31"]) & x.nat.isin(["3999", "3069"]) & x.cbo.isin(["225142", "223565", "322245", "515105"])).sum())))
S = pd.DataFrame(rows)
PRO = {2023: [3, 4, 5, 7, 8, 9]}; TRO = {2019: [7, 8, 11], 2020: [1, 2, 3, 7, 8, 10], 2021: [3, 4, 5, 7, 8, 9], 2022: [5, 6]}
S["evento"] = [("prorrogacao" if m in PRO.get(a, []) else ("troca" if m in TRO.get(a, []) else "")) for a, m in zip(S.ano, S.mes)]
S.to_csv(f"{OUT}/F2_25_rais_series.csv", index=False, encoding="utf-8-sig")
print(S.pivot(index="mes", columns="ano", values="D11").to_string())
x = S[S.ano == 2023].set_index("mes")
viol = [m for m in range(1, 13) if x.D11[m] >= 5 * x.D11.drop(m).mean() and x.D11[m] >= 30]
print("2023: D11 por mes", x.D11.to_dict(), "| D21", x.D21.to_dict())
print("R2.5:", "SUPORTADA (nenhum mes de demissao em massa)" if not viol else f"NAO SUPORTADA, meses {viol}")
print("T30 por ano:", S.groupby("ano").T30.sum().to_dict())
pd.DataFrame([dict(ano=2023, meses_violando=str(viol), veredito="SUPORTADA" if not viol else "NAO SUPORTADA", D11_total=int(x.D11.sum()), D11_max=int(x.D11.max()))]).to_csv(f"{OUT}/F2_25_regra.csv", index=False, encoding="utf-8-sig")
