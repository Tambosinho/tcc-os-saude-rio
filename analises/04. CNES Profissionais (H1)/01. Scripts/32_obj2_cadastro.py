"""Teste 2 pre-registrado: artefato de cadastro ("sai e volta" na mesma unidade em t+2). Transicoes ate 2023->2024."""
import os, pandas as pd
import obj_comum as O, est_fase5 as E5
res = []
s = O.painel_filtrado(ate=2024); sa = O.painel_filtrado(ate=2024, perm_ajustada=True)
for nome, d, y in [("2a % sai e volta", s, "sai_e_volta"), ("permanencia original (mesma amostra)", s, "perm_unidade"),
                   ("2b permanencia ajustada (fica OU volta em t+2)", sa, "perm_unidade")]:
    r = E5.estimar(d, y, ["troca"], ["var_estoque"], testar=["troca"])[0]; r.update(teste=nome, media_sem_troca=round(d[d.troca == 0][y].mean(), 2))
    res.append(r); print(f"{nome:50s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']} | media sem troca {r['media_sem_troca']}", flush=True)
o = pd.DataFrame(res); o.to_csv(os.path.join(O.OUT, "T2_cadastro.csv"), index=False, encoding="utf-8-sig")
print("razao ajustada/original:", round(o.coef[2] / o.coef[1], 3))
