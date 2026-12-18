"""Item 6: intervalos de confianca de 95% e diferenca minima detectavel (DMD) com 80% de poder.
IC = coef +/- t(9; 0,975) x EP agrupado por AP (10 clusters -> 9 g.l.); DMD = (t(9; 0,975) + t(9; 0,80)) x EP = 3,15 x EP.
Sao aproximacoes pelo EP agrupado; os p-valores do trabalho continuam os do bootstrap restrito (WCR).
Uma diferenca nao significativa com DMD grande nao autoriza dizer que os grupos sao iguais: so que a amostra
nao detectaria diferencas menores que a DMD."""
import os, numpy as np, pandas as pd
from comum import RES, trocas
import est_fase5 as E5
T975, T80 = 2.262, 0.883
d = E5.painel()
t = trocas(); t["ano"] = t.ano_troca.astype(int); tt = t.set_index(["AP", "ano"])
def marca(f): return np.array([float(r.troca == 1 and (r.AP, r.ano) in tt.index and f(tt.loc[(r.AP, r.ano)], r)) for r in d.itertuples()])
CURTO = {("4.0", 2019), ("4.0", 2020), ("5.1", 2019), ("5.2", 2019), ("5.3", 2020)}
K = {"RioSaude (entrada ou saida)": marca(lambda x, r: "empresa publica" in x.tipo),
     "mudanca de vinculo no CNES": marca(lambda x, r: x.mudanca_de_vinculo_no_cnes == "sim"),
     "retorno de gestor anterior": marca(lambda x, r: x.retorno_gestor_anterior == "sim"),
     "contrato emergencial ou curto": marca(lambda x, r: (r.AP, r.ano) in CURTO),
     "trocas de 2019 com corte": marca(lambda x, r: r.var_estoque <= -20)}
REN = {("2.1", 2014), ("3.1", 2014), ("3.3", 2014), ("5.3", 2014), ("3.2", 2015), ("4.0", 2015), ("5.1", 2015), ("5.2", 2015)}
d["renovacao"] = [float((a, y) in REN) for a, y in zip(d.AP, d.ano)]
L = []
def add(nome, r):
    L.append(dict(comparacao=nome, coef=r["coef"], ep=r["ep"], ic95_inf=r["coef"] - T975 * r["ep"], ic95_sup=r["coef"] + T975 * r["ep"],
                  dmd80=(T975 + T80) * r["ep"], p_wcr=r["p_wcr"]))
add("efeito da troca (M2)", E5.estimar(d, "perm_unidade", ["troca"], ["var_estoque"], testar=["troca"], B=999)[0])
add("efeito da renovacao (com troca no modelo)", E5.estimar(d, "perm_unidade", ["renovacao", "troca"], ["var_estoque"], testar=["renovacao"], B=999)[0])
d["evento"] = d.troca + d.renovacao
add("diferenca troca - renovacao", E5.estimar(d, "perm_unidade", ["evento", "troca"], ["var_estoque"], testar=["troca"], B=999)[0])
for nome, k in K.items():
    s = d.copy(); s["troca_x_K"] = s.troca * k
    add(f"diferenca: {nome} (com - sem)", E5.estimar(s, "perm_unidade", ["troca", "troca_x_K"], ["var_estoque"], testar=["troca_x_K"], B=999)[0])
o = pd.DataFrame(L)
o.to_csv(os.path.join(RES, "B5_ic_e_dmd.csv"), index=False, encoding="utf-8-sig")
pd.set_option("display.width", 200); print(o.round(2).to_string(index=False))
