"""3.4 Parte A (00_PROTOCOLO_FASE3_item34.md, 2026-11-24T14:55:56Z)."""
import os, sys, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados"); F2 = f"{D}/18. Revisao 5.0 - Fase 2/02. Resultados"; OUT = f"{D}/19. Revisao 5.0 - Fase 3/02. Resultados"
sys.path.insert(0, f"{D}/17. Revisao 5.0 - Fase 1/01. Scripts"); from f1_comum import eventos
def add(ym, k):
    y, m = divmod(ym, 100); m += k; y += (m - 1) // 12; m = (m - 1) % 12 + 1; return y * 100 + m
def dist(a, b): return abs((a // 100 * 12 + a % 100) - (b // 100 * 12 + b % 100))
T = eventos()
PRall = [("2.2", 202303), ("3.1", 202304), ("3.3", 202305), ("5.2", 202305), ("5.1", 202307), ("5.3", 202308), ("3.2", 202309), ("4.0", 202405), ("1.0", 202406),
         ("1.0", 202606), ("2.1", 202504), ("2.2", 202503), ("3.1", 202504), ("3.2", 202509), ("3.3", 202505), ("5.1", 202507), ("5.2", 202505), ("5.3", 202508), ("4.0", 202605)]
ev = T + [("3.3", 202003)] + PRall
f = lambda x: f"{float(x):.1f}"
p = pd.read_csv(f"{F2}/painel_ap_mes_2018_2026.csv"); p["AP"] = p.AP.map(f)
e = pd.read_csv(f"{F2}/painel_equipes_ap_mes.csv"); e["AP"] = e.AP.map(f)
d = p.merge(e[["AP", "ym", "z1"]], on=["AP", "ym"], how="left")
d["base"] = [not any(a == ap and dist(m, ym) <= 12 for a, m in ev) for ap, ym in zip(d.AP, d.ym)]
R = []
for v in ["y1", "y2", "z1"]:
    x = d[d.base][v].dropna(); R.append(dict(medida=v + " mensal", n=len(x), media=x.mean(), mediana=x.median(), p75=x.quantile(.75), p90=x.quantile(.9)))
# trimestres
Q = []
idx = d.set_index(["AP", "ym"])
for ap in d.AP.unique():
    for ym in sorted(d[d.AP == ap].ym):
        ms = [ym, add(ym, 1), add(ym, 2)]
        if not all((ap, m) in idx.index for m in ms): continue
        r = idx.loc[[(ap, m) for m in ms]]
        if r.base.all(): Q.append(dict(grupo="base", AP=ap, inicio=ym, y1_3m=r.y1.sum(), y2_3m=r.y2.sum(), z1_3m=r.z1.sum()))
for g, L in [("troca", T), ("prorrogacao", PRall)]:
    for ap, m0 in L:
        ms = [m0, add(m0, 1), add(m0, 2)]
        if not all((ap, m) in idx.index for m in ms): continue
        r = idx.loc[[(ap, m) for m in ms]]; Q.append(dict(grupo=g, AP=ap, inicio=m0, y1_3m=r.y1.sum(), y2_3m=r.y2.sum(), z1_3m=r.z1.sum()))
Q = pd.DataFrame(Q); Q.to_csv(f"{OUT}/F3_34_trimestres.csv", index=False, encoding="utf-8-sig")
for v in ["y1_3m", "y2_3m", "z1_3m"]:
    x = Q[Q.grupo == "base"][v].dropna(); p90 = x.quantile(.9)
    R.append(dict(medida=v.replace("_3m", "") + " trimestral (base)", n=len(x), media=x.mean(), mediana=x.median(), p75=x.quantile(.75), p90=p90))
    for g in ["troca", "prorrogacao"]:
        y = Q[Q.grupo == g][v].dropna()
        R.append(dict(medida=f"{v.replace('_3m','')} trimestral ({g})", n=len(y), media=y.mean(), mediana=y.median(), p75=y.quantile(.75), p90=y.quantile(.9), acima_p90_base=(y > p90).sum()))
jb = pd.read_csv(f"{F2}/F2_23_janelas_base.csv", encoding="utf-8-sig")
for c in ["A", "B", "IND", "C", "D"]: R.append(dict(medida=f"k+3 base {c}", n=len(jb), media=jb[c].mean(), mediana=jb[c].median(), p75=jb[c].quantile(.75), p90=jb[c].quantile(.9)))
R = pd.DataFrame(R); R.to_csv(f"{OUT}/F3_34_referencias.csv", index=False, encoding="utf-8-sig"); print(R.round(2).to_string(index=False))
print("meses-base", d.base.sum(), "de", len(d))
