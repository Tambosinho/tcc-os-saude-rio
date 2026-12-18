"""B1 (etapa 2): estimacao do placebo.
(a) Mesmo modelo M2 da Fase 5 (EF de AP e ano + variacao do estoque, >= 30 vinculos, EP por AP, WCR Webb 9.999)
    aplicado a cada grupo placebo.
(b) Diferenca tripla: painel empilhado ESF (medida principal da Fase 5) + placebo, com EF de AP x ano (absorvem
    qualquer choque da AP naquele ano, inclusive do cadastro), EF de grupo x AP e grupo x ano e variacao do estoque
    por grupo. O coeficiente de troca x ESF mede quanto a queda na ESF supera a do placebo na mesma AP e no mesmo ano."""
import os, sys, numpy as np, pandas as pd
from comum import RES
import est_fase5 as E5
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "05. ICSAP mensal (A1)", "01. Scripts"))
import est_mensal as M
p = pd.read_csv(os.path.join(RES, "B1_placebo_permanencia_fora_esf.csv"), dtype={"AP": str})
p["ano"] = p.para; p["troca"] = p.troca.astype(float); p["troca_R3"] = p.troca_R3.astype(float)
p["var_estoque"] = 100 * (p.vinculos_t1 - p.vinculos_t) / p.vinculos_t
p = p[p.vinculos_t >= 30]
res = []
def guarda(r, analise, grupo):
    r.update(analise=analise, grupo=grupo); res.append(r)
    print(f"{analise:26s} {grupo:34s} {r['regressor']:10s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
esf = E5.painel()
guarda(E5.estimar(esf, "perm_unidade", ["troca"], ["var_estoque"], testar=["troca"])[0], "(a) M2 por grupo", "ESF (Fase 5, referencia)")
for g in ["todas sem eSF", "publicas sem eSF", "privadas sem eSF"]:
    s = p[p.grupo == g]
    guarda(E5.estimar(s, "perm_unidade", ["troca"], ["var_estoque"], testar=["troca"])[0], "(a) M2 por grupo", g)
    guarda(E5.estimar(s, "perm_unidade", ["troca_R3"], ["var_estoque"], testar=["troca_R3"], B=999)[0], "(a) M2 por grupo, R3", g)
for g in ["todas sem eSF", "publicas sem eSF"]:
    a = esf[["AP", "ano", "perm_unidade", "troca", "var_estoque"]].assign(esf=1.0)
    b = p[p.grupo == g][["AP", "ano", "perm_unidade", "troca", "var_estoque"]].assign(esf=0.0)
    s = pd.concat([a, b], ignore_index=True)
    s["AP_ano"] = s.AP + "_" + s.ano.astype(str); s["troca_x_esf"] = s.troca * s.esf
    s["var_x_esf"] = s.var_estoque * s.esf; s["var_x_plac"] = s.var_estoque * (1 - s.esf)
    ctrl = ["var_x_esf", "var_x_plac"]
    for ap in sorted(s.AP.unique())[1:]: s[f"g_ap_{ap}"] = s.esf * (s.AP == ap); ctrl.append(f"g_ap_{ap}")
    for an in sorted(s.ano.unique())[1:]: s[f"g_an_{an}"] = s.esf * (s.ano == an); ctrl.append(f"g_an_{an}")
    s["mes_cal"] = 1
    guarda(M.estimar(s, "perm_unidade", ["troca_x_esf"], ctrl, testar=["troca_x_esf"], tempo="AP_ano")[0],
           "(b) diferenca tripla", f"ESF - {g}")
o = pd.DataFrame(res)[["analise", "grupo", "regressor", "coef", "ep", "p_wcr", "n", "clusters"]]
o.to_csv(os.path.join(RES, "B1_placebo_resultados.csv"), index=False, encoding="utf-8-sig")
