"""01_PRE_REGISTRO_TIPO_DE_TROCA.md: efeito mensal (y1, y3) por tipo de troca, 2019-2022."""
import os, sys, pandas as pd
BASE = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, os.path.join(BASE, "04. CNES Profissionais (H1)", "01. Scripts"))
import est_fase5 as E5
from comum import trocas
M = os.path.join(BASE, "09. CNES-PF mensal (trocas)", "03. Resultados"); OUT = os.path.join(BASE, "12. Efeito liquido da troca (pre-registrado)", "02. Resultados")
d = pd.read_csv(os.path.join(M, "painel_ap_mes.csv"), dtype={"AP": str}); d["ano"] = d.ym
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0); base = t[(t.m0 >= 201907) & (t.m0 <= 202206)][["AP", "m0"]].values.tolist()
RUPT = {("2.1", 2020), ("3.1", 2020), ("5.3", 2021)}; EMERG = {("4.0", 2019), ("5.1", 2019), ("5.2", 2019)}
def idx(ym): return (ym // 100) * 12 + ym % 100
for c in ["J", "P3", "Bpre", "Bpost", "J_RUPT", "J_EMERG"]: d[c] = 0.0
print("eventos:", len(base))
for ap, m0 in base:
    k = d.ym.map(idx) - idx(m0); s = d.AP == ap; lab = (ap, m0 // 100)
    d.loc[s & k.between(0, 2), "J"] += 1; d.loc[s & k.between(-3, -1), "P3"] += 1
    d.loc[s & k.between(-12, -4), "Bpre"] += 1; d.loc[s & k.between(4, 12), "Bpost"] += 1
    if lab in RUPT: d.loc[s & k.between(0, 2), "J_RUPT"] += 1
    if lab in EMERG: d.loc[s & k.between(0, 2), "J_EMERG"] += 1
print("RUPT:", sorted(l for l in [(a, m // 100) for a, m in base] if l in RUPT), "EMERG:", sorted(l for l in [(a, m // 100) for a, m in base] if l in EMERG))
res = []
for y in ["y1", "y3"]:
    s = d.dropna(subset=[y])
    for r in E5.estimar(s, y, ["J", "J_RUPT", "J_EMERG", "P3", "Bpre", "Bpost"], testar=["J", "J_RUPT", "J_EMERG"], B=9999):
        r.update(desfecho=y, dmd80=3.15 * r["ep"]); res.append(r)
        print(f"{y} {r['regressor']:8s} {r['coef']:7.3f} ({r['ep']:.3f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
pd.DataFrame(res).to_csv(os.path.join(OUT, "E_tipo_de_troca_mensal.csv"), index=False, encoding="utf-8-sig")
