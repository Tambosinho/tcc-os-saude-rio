"""Etapa 5.3: event study (janela -2 a +2) da permanencia na unidade em torno das trocas.
k = 0 e a transicao em que a troca ocorre (dez/t-1 -> dez/t, com troca no ano t);
k = -1, -2: transicoes 1 e 2 anos ANTES de uma troca (teste de antecipacao / tendencia previa);
k = +1, +2: transicoes 1 e 2 anos DEPOIS (persistencia ou recuperacao).
Como varias APs tem trocas em anos seguidos (ex.: 5.1 em 2019, 2020 e 2021), cada indicador vale 1 se
QUALQUER troca da AP esta a k anos; os coeficientes sao lida como um modelo de defasagens distribuidas.
Referencia: transicoes a mais de 2 anos de qualquer troca. Mesma especificacao da 5.2 (M2)."""
import os, pandas as pd
from comum import RES, trocas_variante
import est_fase5 as E
TRO = trocas_variante("base")
d = E.painel()
K = [-2, -1, 0, 1, 2]
nome = {k: (f"k_m{abs(k)}" if k < 0 else f"k_p{k}") for k in K}
for k in K:
    d[nome[k]] = d.apply(lambda r: float((r.ano - k) in TRO.get(r.AP, [])), axis=1)
d["n_janela"] = d[[nome[k] for k in K]].sum(axis=1)
print("Transicoes por k:", {k: int(d[nome[k]].sum()) for k in K}, "| na referencia:", int((d.n_janela == 0).sum()))
xs = [nome[k] for k in K]
res = []
for ctrl, lab in [(["var_estoque"], "com variacao do estoque"), ([], "sem controle")]:
    for r in E.estimar(d, "perm_unidade", xs, ctrl):
        r.update(k=K[xs.index(r["regressor"])], especificacao=lab); res.append(r)
        print(f"{lab:26s} k={r['k']:+d} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f}", flush=True)
o = pd.DataFrame(res)[["especificacao", "k", "regressor", "coef", "ep", "p_wcr", "n", "clusters"]]
o.to_csv(os.path.join(RES, "5.3_event_study.csv"), index=False, encoding="utf-8-sig")
