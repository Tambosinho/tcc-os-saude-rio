"""Painel AP x mes (jul/2018-mai/2023) com y1-y4 do pre-registro 00_PRE_REGISTRO_MENSAL.md."""
import os, sys, numpy as np, pandas as pd
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H1 = os.path.join(os.path.dirname(B), "04. CNES Profissionais (H1)", "01. Scripts"); sys.path.insert(0, H1)
from comum import APOIO, VINCULO, mapa_recadastro, st
M = os.path.join(B, "02. Microdados Rio (mensal)")
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str)
c["tem_esf"] = c.tem_esf.astype(str).eq("True")
SIH = os.path.expanduser("~/mnt/Downloads/TCC_dados_AP")
m8 = pd.read_csv(f"{SIH}/mapa_cep8_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
m5 = pd.read_csv(f"{SIH}/mapa_cep5_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
cep = c.COD_CEP.fillna("").str.zfill(8)
c["AP_u"] = c.AP_fixa.fillna(cep.map(m8)).fillna(cep.str[:5].map(m5))
REC = mapa_recadastro(); ESFCBO = {"225142": "medico", "223565": "enfermeiro"}
NAT = {a: st(a)[["CNES", "NAT_JUR"]].drop_duplicates("CNES").set_index("CNES").NAT_JUR for a in range(2018, 2024)}
def meses():
    y, m = 2018, 6
    while (y, m) <= (2023, 6):
        yield y * 100 + m; m += 1
        if m > 12: y, m = y + 1, 1
E, P, ESFP = {}, {}, {}
for ym in meses():
    a = ym // 100
    f = pd.read_csv(os.path.join(M, f"pf_rio_{ym}.csv.gz"), dtype=str, keep_default_na=False)
    u = c[c.ano == str(a)][["CNES", "AP_fixa", "AP_u", "tem_esf"]]
    f = f.merge(u, on="CNES", how="left"); f["tem_esf"] = f.tem_esf.fillna(False).astype(bool)
    res = f.VINCULAC.str[:2].eq("05")
    e = f[f.CBO.isin(ESFCBO) & f.tem_esf & f.AP_fixa.notna() & ~res].copy()
    e["categoria"] = e.CBO.map(ESFCBO); e["CNES_u"] = e.CNES.replace(REC); e["tipo"] = e.VINCULAC.str[:2]
    e = e.drop_duplicates(["CPF_PROF", "CNES_u", "categoria"])
    E[ym] = e[["CPF_PROF", "CNES_u", "categoria", "AP_fixa", "tipo"]].rename(columns={"AP_fixa": "AP"})
    ESFP[ym] = set(f[f.tem_esf].CPF_PROF)  # pessoas em qualquer unidade com eSF (inclui residentes e outros CBO)
    med = f.CBO.str[:4].isin(["2251", "2252", "2253"]); enf = f.CBO.str[:4].eq("2235")
    p = f[(med | enf) & ~f.CBO.isin(set(ESFCBO) | {"223116", "2235C1"}) & ~res & ~f.tem_esf & f.AP_u.notna()].copy()
    p = p[p.CNES.map(NAT[a]).fillna("").str[:1].eq("1")]
    P[ym] = p[["CPF_PROF", "CNES", "AP_u"]].drop_duplicates(["CPF_PROF", "CNES"]).rename(columns={"AP_u": "AP"})
    print(ym, len(E[ym]), len(P[ym]), flush=True)
ks = sorted(E)
rows = []
for i in range(1, len(ks) - 1):
    t0, t, t1 = ks[i - 1], ks[i], ks[i + 1]
    k = ["CPF_PROF", "CNES_u", "categoria"]
    a = E[t0]; s_t = set(map(tuple, E[t][k].values)); s_t1 = set(map(tuple, E[t1][k].values))
    key = list(map(tuple, a[k].values))
    a = a.assign(sai=[x not in s_t and x not in s_t1 for x in key], sai_so_t=[x not in s_t for x in key],
                 sai_esf=[p not in ESFP[t] and p not in ESFP[t1] for p in a.CPF_PROF])
    fic = a[[x in s_t for x in key]].merge(E[t][k + ["tipo"]].rename(columns={"tipo": "tipo_t"}), on=k)
    fic["muda"] = fic.tipo != fic.tipo_t
    pa = P[t0]; pt = set(zip(P[t].CPF_PROF, P[t].CNES)); pt1 = set(zip(P[t1].CPF_PROF, P[t1].CNES))
    pa = pa.assign(sai=[(x, y) not in pt and (x, y) not in pt1 for x, y in zip(pa.CPF_PROF, pa.CNES)])
    g = a.groupby("AP").agg(estoque=("sai", "size"), y1=("sai", "mean"), y1_so_t=("sai_so_t", "mean"), y2=("sai_esf", "mean"))
    g = g.join(fic.groupby("AP").muda.mean().rename("y3")).join(pa.groupby("AP").agg(estoque_placebo=("sai", "size"), y4=("sai", "mean")))
    for col in ["y1", "y1_so_t", "y2", "y3", "y4"]: g[col] = 100 * g[col]
    g["ym"] = t; rows.append(g.reset_index())
d = pd.concat(rows); d.to_csv(os.path.join(B, "03. Resultados", "painel_ap_mes.csv"), index=False, encoding="utf-8-sig")
print(d.groupby("AP")[["estoque", "y1", "y2", "y3", "estoque_placebo", "y4"]].mean().round(2).to_string())
