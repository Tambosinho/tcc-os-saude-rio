"""Teste 6 pre-registrado: trocas a ate 60 dias de 31 de dezembro."""
import os, pandas as pd
import obj_comum as O, est_fase5 as E5
from comum import trocas
t = trocas(); t["data"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def dist(dt):
    return min(abs((dt - pd.Timestamp(f"{y}-12-31")).days) for y in (dt.year - 1, dt.year))
t["dias_da_virada"] = t.data.map(dist)
perto = t[t.dias_da_virada <= 60][["AP", "ano_troca", "data_inicio", "dias_da_virada"]]
print("trocas perto da virada:\n", perto.to_string(index=False))
P = {(a, int(y)) for a, y in zip(perto.AP, perto.ano_troca)}
d = E5.painel(); k = list(zip(d.AP, d.ano))
res = []
def roda(nome, s, B=9999):
    r = E5.estimar(s, "perm_unidade", ["troca"], ["var_estoque"], testar=["troca"], B=B)[0]; r.update(teste=nome); res.append(r)
    print(f"{nome:58s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']} trocas={int(s.troca.sum())}", flush=True)
roda("referencia", d)
roda("6a sem as transicoes com troca perto da virada", d[[x not in P for x in k]].reset_index(drop=True))
s = d.copy(); s["troca"] = [float(t_ == 1 or (a, y - 1) in P) for t_, a, y in zip(s.troca, s.AP, s.ano)]
roda("6b troca marcada tambem na transicao seguinte", s)
pd.DataFrame(res).to_csv(os.path.join(O.OUT, "T6_virada_do_ano.csv"), index=False, encoding="utf-8-sig")
perto.to_csv(os.path.join(O.OUT, "T6_trocas_perto_da_virada.csv"), index=False, encoding="utf-8-sig")
