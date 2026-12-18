"""Adendo 2 (02_ADENDO_TROCAS_2011_2015.md): y1 e y3 por AP e mes, jan/2010-jan/2016, 5 trocas; M-J e M-ev."""
import os, sys, pandas as pd, numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H1 = os.path.join(os.path.dirname(B), "04. CNES Profissionais (H1)", "01. Scripts"); sys.path.insert(0, H1)
from comum import APOIO, mapa_recadastro, trocas
import est_fase5 as E5
M = os.path.join(B, "02. Microdados Rio (mensal)"); R = os.path.join(B, "03. Resultados")
painel = os.path.join(R, "painel_ap_mes_2010_2016.csv")
if not os.path.exists(painel):
    c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); c["tem_esf"] = c.tem_esf.astype(str).eq("True")
    REC = mapa_recadastro(); E = {}
    def meses():
        y, m = 2009, 12
        while (y, m) <= (2016, 2):
            yield y * 100 + m; m += 1
            if m > 12: y, m = y + 1, 1
    for ym in meses():
        a = max(ym // 100, 2010)
        cbo = {"223116": "medico", "2235C1": "enfermeiro", "225142": "medico", "223565": "enfermeiro"}  # os dois codigos em todos os meses (troca de codificacao 2010-2011)
        f = pd.read_csv(os.path.join(M, f"pf_rio_{ym}.csv.gz"), dtype=str, keep_default_na=False)
        e = f[f.CBO.isin(cbo) & ~f.VINCULAC.str[:2].eq("05")].merge(c[(c.ano == str(a)) & c.tem_esf][["CNES", "AP_fixa"]], on="CNES")
        e = e.assign(categoria=e.CBO.map(cbo), CNES_u=e.CNES.replace(REC), tipo=e.VINCULAC.str[:2]).drop_duplicates(["CPF_PROF", "CNES_u", "categoria"])
        E[ym] = e[["CPF_PROF", "CNES_u", "categoria", "AP_fixa", "tipo"]].rename(columns={"AP_fixa": "AP"})
    ks = sorted(E); rows = []; k = ["CPF_PROF", "CNES_u", "categoria"]
    for i in range(1, len(ks) - 1):
        a = E[ks[i - 1]]; s_t = set(map(tuple, E[ks[i]][k].values)); s_t1 = set(map(tuple, E[ks[i + 1]][k].values))
        key = list(map(tuple, a[k].values)); a = a.assign(sai=[x not in s_t and x not in s_t1 for x in key])
        fic = a.loc[[x in s_t for x in key]].merge(E[ks[i]][k + ["tipo"]].rename(columns={"tipo": "tipo_t"}), on=k)
        fic["muda"] = fic.tipo != fic.tipo_t
        g = a.groupby("AP").agg(estoque=("sai", "size"), y1=("sai", "mean")).join(fic.groupby("AP").muda.mean().rename("y3"))
        g[["y1", "y3"]] *= 100; g["ym"] = ks[i]; rows.append(g.reset_index())
    pd.concat(rows).to_csv(painel, index=False, encoding="utf-8-sig"); print("painel gravado")
d = pd.read_csv(painel, dtype={"AP": str}); d["ano"] = d.ym
d = d[d.estoque >= 10]  # APs com ESF ainda em implantacao em 2010: celulas com estoque < 10 ficam fora (regra operacional, declarada)
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0); ev = t[t.m0 <= 201512][["AP", "m0"]].values.tolist(); print("eventos:", ev)
def idx(ym): return (ym // 100) * 12 + ym % 100
for cc in ["J", "P3", "Bpre", "Bpost"] + [f"k{x:+d}" for x in range(-3, 4)]: d[cc] = 0.0
for ap, m0 in ev:
    kk = d.ym.map(idx) - idx(m0); s = d.AP == ap
    for cc, lo, hi in [("J", 0, 2), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 4, 12)]: d.loc[s & kk.between(lo, hi), cc] += 1
    for x in range(-3, 4): d.loc[s & (kk == x), f"k{x:+d}"] += 1
res = []
for y, xs, te, nome in [("y1", ["J", "P3", "Bpre", "Bpost"], ["J", "P3"], "M-J"), ("y3", ["J", "P3", "Bpre", "Bpost"], ["J"], "M-J"),
                        ("y1", [f"k{x:+d}" for x in range(-3, 4)] + ["Bpre", "Bpost"], [f"k{x:+d}" for x in range(-1, 3)], "M-ev")]:
    for r in E5.estimar(d.dropna(subset=[y]), y, xs, testar=te, B=9999):
        r.update(desfecho=y, especificacao=nome, dmd80=3.15 * r["ep"]); res.append(r)
        print(f"{nome} {y} {r['regressor']:4s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
pd.DataFrame(res).to_csv(os.path.join(R, "A2_resultados_2011_2015.csv"), index=False, encoding="utf-8-sig")
print("media y1 fora de +-12:", round(d[(d[["J", "P3", "Bpre", "Bpost"]].sum(axis=1) == 0)].y1.mean(), 2))
