"""00_PROTOCOLO_FASE2_item21.md: painel AP x mes ampliado (jul/2018 a set/2026), mesmas regras de 09/01. Scripts/02_painel_mensal.py.
Unica diferenca declarada: para 2026, AP, presenca de eSF e natureza juridica vem das tabelas de 2025 (as tabelas terminam em 2025).
Cache por mes em ~/work/f2cache (fora da pasta do TCC), para caber no limite de tempo de cada execucao."""
import os, sys, time, pickle, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts")
from comum import APOIO, mapa_recadastro, st
M = f"{D}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
OUT = f"{D}/18. Revisao 5.0 - Fase 2/02. Resultados"
CA = os.path.expanduser("~/work/f2cache"); os.makedirs(CA, exist_ok=True)
lim = time.time() + 150
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str)
c["tem_esf"] = c.tem_esf.astype(str).eq("True")
SIH = os.path.expanduser("~/mnt/Downloads/TCC_dados_AP")
m8 = pd.read_csv(f"{SIH}/mapa_cep8_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
m5 = pd.read_csv(f"{SIH}/mapa_cep5_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
cep = c.COD_CEP.fillna("").str.zfill(8)
c["AP_u"] = c.AP_fixa.fillna(cep.map(m8)).fillna(cep.str[:5].map(m5))
REC = mapa_recadastro(); ESFCBO = {"225142": "medico", "223565": "enfermeiro"}
NAT = {}
def nat(a):
    if a not in NAT: NAT[a] = st(a)[["CNES", "NAT_JUR"]].drop_duplicates("CNES").set_index("CNES").NAT_JUR
    return NAT[a]
def meses():
    y, m = 2018, 6
    while (y, m) <= (2026, 10):
        yield y * 100 + m; m += 1
        if m > 12: y, m = y + 1, 1
for ym in meses():
    cf = f"{CA}/m_{ym}.pkl"
    if os.path.exists(cf): continue
    if time.time() > lim: print("pausa antes de", ym); sys.exit(0)
    a = min(ym // 100, 2025)
    f = pd.read_csv(os.path.join(M, f"pf_rio_{ym}.csv.gz"), dtype=str, keep_default_na=False)
    u = c[c.ano == str(a)][["CNES", "AP_fixa", "AP_u", "tem_esf"]]
    f = f.merge(u, on="CNES", how="left"); f["tem_esf"] = f.tem_esf.fillna(False).astype(bool)
    res = f.VINCULAC.str[:2].eq("05")
    e = f[f.CBO.isin(ESFCBO) & f.tem_esf & f.AP_fixa.notna() & ~res].copy()
    e["categoria"] = e.CBO.map(ESFCBO); e["CNES_u"] = e.CNES.replace(REC); e["tipo"] = e.VINCULAC.str[:2]
    e = e.drop_duplicates(["CPF_PROF", "CNES_u", "categoria"])
    E = e[["CPF_PROF", "CNES_u", "categoria", "AP_fixa", "tipo"]].rename(columns={"AP_fixa": "AP"})
    ESFP = set(f[f.tem_esf].CPF_PROF)
    med = f.CBO.str[:4].isin(["2251", "2252", "2253"]); enf = f.CBO.str[:4].eq("2235")
    p = f[(med | enf) & ~f.CBO.isin(set(ESFCBO) | {"223116", "2235C1"}) & ~res & ~f.tem_esf & f.AP_u.notna()].copy()
    p = p[p.CNES.map(nat(a)).fillna("").str[:1].eq("1")]
    P = p[["CPF_PROF", "CNES", "AP_u"]].drop_duplicates(["CPF_PROF", "CNES"]).rename(columns={"AP_u": "AP"})
    pickle.dump((E, P, ESFP), open(cf, "wb"))
    print(ym, len(E), len(P), flush=True)
ks = list(meses()); L = {ym: pickle.load(open(f"{CA}/m_{ym}.pkl", "rb")) for ym in ks}
rows = []; k = ["CPF_PROF", "CNES_u", "categoria"]
for i in range(1, len(ks) - 1):
    t0, t, t1 = ks[i - 1], ks[i], ks[i + 1]
    (a, pa, _), (Et, Pt, Ft), (Et1, Pt1, Ft1) = L[t0], L[t], L[t1]
    s_t = set(map(tuple, Et[k].values)); s_t1 = set(map(tuple, Et1[k].values)); key = list(map(tuple, a[k].values))
    a = a.assign(sai=[x not in s_t and x not in s_t1 for x in key], sai_so_t=[x not in s_t for x in key],
                 sai_esf=[q not in Ft and q not in Ft1 for q in a.CPF_PROF])
    fic = a[[x in s_t for x in key]].merge(Et[k + ["tipo"]].rename(columns={"tipo": "tipo_t"}), on=k)
    fic["muda"] = fic.tipo != fic.tipo_t
    pt = set(zip(Pt.CPF_PROF, Pt.CNES)); pt1 = set(zip(Pt1.CPF_PROF, Pt1.CNES))
    pa = pa.assign(sai=[(x, y) not in pt and (x, y) not in pt1 for x, y in zip(pa.CPF_PROF, pa.CNES)])
    g = a.groupby("AP").agg(estoque=("sai", "size"), y1=("sai", "mean"), y1_so_t=("sai_so_t", "mean"), y2=("sai_esf", "mean"))
    g = g.join(fic.groupby("AP").muda.mean().rename("y3")).join(pa.groupby("AP").agg(estoque_placebo=("sai", "size"), y4=("sai", "mean")))
    for col in ["y1", "y1_so_t", "y2", "y3", "y4"]: g[col] = 100 * g[col]
    g["ym"] = t; rows.append(g.reset_index())
d = pd.concat(rows); d.to_csv(f"{OUT}/painel_ap_mes_2018_2026.csv", index=False, encoding="utf-8-sig")
# checagem: reproduz o painel original nos meses comuns
o = pd.read_csv(f"{D}/09. CNES-PF mensal (trocas)/03. Resultados/painel_ap_mes.csv", dtype={"AP": str})
m = o.merge(d, on=["AP", "ym"], suffixes=("_o", "_n"))
print("meses comuns", len(m), "max |dif| y1", round((m.y1_o - m.y1_n).abs().max(), 6), "estoque", (m.estoque_o - m.estoque_n).abs().max())
print(d.groupby(d.ym // 100)[["estoque", "y1", "y2", "y3"]].mean().round(2).to_string())
