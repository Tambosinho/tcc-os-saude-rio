"""M-J e M-ev do pre-registro 00_PRE_REGISTRO_MENSAL.md (21/11/2026 14:44 UTC)."""
import os, sys, pandas as pd, numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H1 = os.path.join(os.path.dirname(B), "04. CNES Profissionais (H1)", "01. Scripts"); sys.path.insert(0, H1)
import est_fase5 as E5
from comum import trocas
R = os.path.join(B, "03. Resultados")
d = pd.read_csv(os.path.join(R, "painel_ap_mes.csv"), dtype={"AP": str})
d["ano"] = d.ym  # efeito fixo de mes-calendario (a funcao chama de "ano")
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0)
base = t[(t.m0 >= 201907) & (t.m0 <= 202206)][["AP", "m0"]].values.tolist()
R1 = base + [["3.3", mes0(pd.Timestamp("2020-02-21"))]]
CORTE = {("4.0", 201908), ("5.1", 201907), ("5.2", 201907)}
def idx(ym): return (ym // 100) * 12 + ym % 100
def marca(df, evs):
    df = df.copy()
    for c in ["J", "P3", "Bpre", "Bpost"] + [f"k{k:+d}" for k in range(-3, 4)]: df[c] = 0.0
    for ap, m0 in evs:
        k = df.ym.map(idx) - idx(m0); s = df.AP == ap
        df.loc[s & k.between(0, 2), "J"] += 1; df.loc[s & k.between(-3, -1), "P3"] += 1
        df.loc[s & k.between(-12, -4), "Bpre"] += 1; df.loc[s & k.between(4, 12), "Bpost"] += 1
        for kk in range(-3, 4): df.loc[s & (k == kk), f"k{kk:+d}"] += 1
    return df
res = []
def roda(df, y, xs, testar, nome):
    s = df.dropna(subset=[y])
    for r in E5.estimar(s, y, xs, testar=testar, B=9999):
        r.update(desfecho=y, especificacao=nome); res.append(r)
        print(f"{nome:28s} {y:8s} {r['regressor']:6s} {r['coef']:7.3f} ({r['ep']:.3f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
MJ = ["J", "P3", "Bpre", "Bpost"]; MEV = [f"k{k:+d}" for k in range(-3, 4)] + ["Bpre", "Bpost"]
d0 = marca(d, base)
PARTE = os.environ.get("PARTE", "1")
print("eventos:", len(base), "| media y1 fora de +-12:", round(d0[(d0[MEV].sum(axis=1) == 0)].y1.mean(), 2))
if PARTE == "1":
    for y in ["y1", "y2", "y3", "y4"]: roda(d0, y, MJ, ["J", "P3"], "M-J principal")
    roda(d0, "y1", MEV, [f"k{k:+d}" for k in range(-3, 4)], "M-ev descritivo")
else:
    roda(d0, "y3", MEV, [f"k{k:+d}" for k in range(-3, 4)], "M-ev descritivo")
    roda(marca(d, [e for e in base if tuple(e) not in CORTE]), "y1", MJ, ["J", "P3"], "sens: sem 2019 com corte")
    roda(d0, "y1_so_t", MJ, ["J", "P3"], "sens: ausencia so em t")
    roda(marca(d, R1), "y1", MJ, ["J", "P3"], "sens: R1")
o = pd.DataFrame(res); f = os.path.join(R, "M_resultados_mensal.csv")
o.to_csv(f, index=False, encoding="utf-8-sig", mode="w" if PARTE == "1" else "a", header=PARTE == "1")
