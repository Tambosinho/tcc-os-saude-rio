"""A1.4 (complemento): desvio da ICSAP em cada troca. Desvio = residuo de um modelo so com EF de AP e de ano-mes,
estimado nos AP-meses de referencia (fora de qualquer janela) e aplicado a todos; media nos 12 meses antes
e nos 12 meses depois de cada troca. Descritivo (sem inferencia)."""
import os, numpy as np, pandas as pd
import est_mensal as M
s = M.base(); ref = s[~s.na_janela]
X = pd.get_dummies(ref.AP, prefix="a", dtype=float).join(pd.get_dummies(ref.t, prefix="t", dtype=float))
b = dict(zip(X.columns, np.linalg.lstsq(X.values, ref.icsap_tx.values, rcond=None)[0]))
# cada coluna "a_" e "t_" com todas as categorias; o modelo nao e identificado, mas a soma a_AP + t_mes e
s["esp"] = s.AP.map(lambda a: b["a_" + a]) + s.t.map(lambda t: b.get("t_" + t, np.nan))
s["desvio"] = s.icsap_tx - s.esp
e = pd.read_csv(os.path.join(M.BASE, "03. Bases", "eventos_trocas.csv"), dtype={"AP": str}); e = e[e.base]
L = []
for _, r in e.iterrows():
    m = pd.Period(r.mes_evento, "M").ordinal; x = s[s.AP == r.AP]; rel = x.m - m
    L.append(dict(AP=r.AP, mes_troca=r.mes_evento, gestor_entrada=r.gestor_entrada,
                  desvio_12m_antes=round(x[(rel >= -12) & (rel < 0)].desvio.mean(), 1),
                  desvio_12m_depois=round(x[(rel >= 0) & (rel <= 11)].desvio.mean(), 1)))
o = pd.DataFrame(L); o["mudanca"] = o.desvio_12m_depois - o.desvio_12m_antes
o.to_csv(os.path.join(M.BASE, "02. Resultados", "A1.4_desvio_por_troca.csv"), index=False, encoding="utf-8-sig")
print(o.to_string(index=False))
print("antes > 0:", int((o.desvio_12m_antes > 0).sum()), "/ 25 | depois > 0:", int((o.desvio_12m_depois > 0).sum()),
      "| depois < antes:", int((o.mudanca < 0).sum()))
print("mediana antes", o.desvio_12m_antes.median(), "| depois", o.desvio_12m_depois.median())
print("sem 2011:", o[~o.mes_troca.str.startswith("2011")][["desvio_12m_antes", "desvio_12m_depois"]].mean().round(1).to_dict())
