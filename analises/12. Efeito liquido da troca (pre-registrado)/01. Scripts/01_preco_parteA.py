"""Pre-registro 00_PRE_REGISTRO_PRECO.md, Parte A: despesa por equipe com janelas pre/0/pos para trocas e renovacoes."""
import os, sys, numpy as np, pandas as pd
BASE = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, os.path.join(BASE, "04. CNES Profissionais (H1)", "01. Scripts"))
import est_fase5 as E5
from comum import trocas_variante
OUT = os.path.join(BASE, "12. Efeito liquido da troca (pre-registrado)", "02. Resultados")
g = pd.read_csv(os.path.join(BASE, "08. Custos da troca (pre-registrado)", "02. Resultados", "B2_base_ap_ano.csv"), dtype={"AP": str})
TRO = trocas_variante("base"); REN = {("2.1",2014),("3.1",2014),("3.3",2014),("5.3",2014),("3.2",2015),("4.0",2015),("5.1",2015),("5.2",2015)}
REN_ = {}
for a, y in REN: REN_.setdefault(a, []).append(y)
def janela(ev, nome):
    for col, ks in [("pre", [-1]), ("0", [0]), ("post", [1, 2, 3])]:
        g[nome + col] = [float(sum(1 for y0 in ev.get(a, []) for k in ks if y == y0 + k)) for a, y in zip(g.AP, g.ano)]
janela(TRO, "T"); janela(REN_, "R")
g["ldesp"] = np.log(g.aps); g["leq"] = np.log(g.equipes); g["ldesp_eq"] = np.log(g.desp_eq)
g["TRpost"] = g.Tpost + g.Rpost
g.to_csv(os.path.join(OUT, "A_base.csv"), index=False, encoding="utf-8-sig")
print("trocas por ano:", {a: TRO.get(a) for a in sorted(TRO)})
res = []
X = ["Tpre", "T0", "Tpost", "Rpre", "R0", "Rpost"]
def roda(s, y, nome, xs=X, testar=("Tpre", "T0", "Tpost", "Rpost")):
    for r in E5.estimar(s, y, list(xs), testar=list(testar), B=9999):
        r.update(desfecho=y, especificacao=nome, dmd80=3.15 * r["ep"]); res.append(r)
        print(f"{nome:28s} {y:9s} {r['regressor']:6s} {r['coef']:9.3f} ({r['ep']:.3f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
roda(g, "desp_eq", "principal")
roda(g, "desp_eq", "Tpost - Rpost", xs=["Tpre", "T0", "Tpost", "Rpre", "R0", "TRpost"], testar=["Tpost"])
roda(g, "ldesp", "decomposicao", testar=["T0", "Tpost"]); roda(g, "leq", "decomposicao", testar=["T0", "Tpost"])
roda(g[~g.ano.isin([2019, 2020])], "desp_eq", "S1 sem 2019-2020")
roda(g[~(g.AP.isin(["4.0", "5.1", "5.2"]) & g.ano.between(2019, 2022))], "desp_eq", "S2 sem 4.0/5.1/5.2 19-22")
roda(g, "ldesp_eq", "S3 log")
pd.DataFrame(res).to_csv(os.path.join(OUT, "A_resultados.csv"), index=False, encoding="utf-8-sig")
print("media desp/equipe (R$ mil 2025) em AP-anos sem janela:", round(g[(g[X].sum(axis=1) == 0)].desp_eq.mean(), 0), "| geral:", round(g.desp_eq.mean(), 0))
