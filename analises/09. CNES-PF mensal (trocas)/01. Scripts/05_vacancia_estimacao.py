"""Adendo 1: M-J com J (k 0..+2), J2 (k +3..+6), P3 (k -3..-1), bins [-12,-4] e [+7,+12]; EF AP e mes; WCR Webb 9.999."""
import os, sys, pandas as pd
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H1 = os.path.join(os.path.dirname(B), "04. CNES Profissionais (H1)", "01. Scripts"); sys.path.insert(0, H1)
import est_fase5 as E5
from comum import trocas
R = os.path.join(B, "03. Resultados")
d = pd.read_csv(os.path.join(R, "painel_vacancia_ap_mes.csv"), dtype={"AP": str}); d = d[d.ym.between(201807, 202305)].copy(); d["ano"] = d.ym
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0); base = t[(t.m0 >= 201907) & (t.m0 <= 202206)][["AP", "m0"]].values.tolist()
def idx(ym): return (ym // 100) * 12 + ym % 100
for cc in ["J", "J2", "P3", "Bpre", "Bpost"]: d[cc] = 0.0
for ap, m0 in base:
    k = d.ym.map(idx) - idx(m0); s = d.AP == ap
    for cc, lo, hi in [("J", 0, 2), ("J2", 3, 6), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 7, 12)]:
        d.loc[s & k.between(lo, hi), cc] += 1
res = []
for y in ["y5", "y6", "y7"]:
    for r in E5.estimar(d, y, ["J", "J2", "P3", "Bpre", "Bpost"], testar=["J", "J2", "P3"], B=9999):
        r.update(desfecho=y); res.append(r)
        print(f"{y} {r['regressor']:4s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
pd.DataFrame(res).to_csv(os.path.join(R, "V_resultados_vacancia.csv"), index=False, encoding="utf-8-sig")
