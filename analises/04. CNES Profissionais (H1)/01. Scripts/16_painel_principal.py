"""Etapa 5.2: painel AP-transicao (dez/t -> dez/t+1, 2011-2025), medida principal = permanencia na unidade
(medicos + enfermeiros da ESF, sem residentes). Efeitos fixos de AP e de ano, exclusao das transicoes com
menos de 30 vinculos, EP agrupado por AP e p-valor WCR (Webb, 9.999 repeticoes).
M1 sem controle; M2 (principal) com a variacao do estoque de vinculos; M3 so com a parte negativa (corte)."""
import os, pandas as pd
from comum import RES
import est_fase5 as E
d = E.painel()
specs = [("M1 sem controle", []), ("M2 + variacao do estoque (principal)", ["var_estoque"]),
         ("M3 + corte do estoque", ["corte_estoque"])]
res = []
for nome, ctrl in specs:
    for r in E.estimar(d, "perm_unidade", ["troca"], ctrl, testar=["troca"] + ctrl):
        r.update(modelo=nome, desfecho="perm_unidade"); res.append(r)
        print(f"{nome:38s} {r['regressor']:14s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
o = pd.DataFrame(res)[["modelo", "desfecho", "regressor", "coef", "ep", "p_wcr", "n", "clusters"]]
o.to_csv(os.path.join(RES, "5.2_painel_principal.csv"), index=False, encoding="utf-8-sig")
print("\nMedia da permanencia nas transicoes sem troca:", round(d[d.troca == 0].perm_unidade.mean(), 1),
      "| DP entre transicoes:", round(d.perm_unidade.std(), 1))
