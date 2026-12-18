"""Teste 3 pre-registrado: desenho do fim de prazo contratual (troca no fim do prazo x renovacao com o mesmo gestor)."""
import os, numpy as np, pandas as pd
import obj_comum as O, est_fase5 as E5
from comum import BASE
FIMC = {("1.0",2019),("2.2",2015),("2.2",2021),("3.2",2021),("4.0",2019),("4.0",2020),("5.1",2019),("5.1",2020),("5.2",2019),("5.2",2020),("5.3",2020)}
REN = {("2.1",2014),("3.1",2014),("3.3",2014),("5.3",2014),("3.2",2015),("4.0",2015),("5.1",2015),("5.2",2015)}
d = E5.painel()
k = list(zip(d.AP, d.ano))
d["troca_fim_prazo"] = [float(x in FIMC) for x in k]; d["renovacao"] = [float(x in REN) for x in k]
d["troca_outras"] = d.troca - d.troca_fim_prazo
print("eventos na amostra: troca no fim de prazo", int(d.troca_fim_prazo.sum()), "| renovacao", int(d.renovacao.sum()), "| outras trocas", int(d.troca_outras.sum()))
res = []
def roda(nome, s, xs, testar, B=9999):
    for r in E5.estimar(s, "perm_unidade", xs, ["var_estoque"], testar=testar, B=B):
        r.update(teste=nome); res.append(r)
        print(f"{nome:52s} {r['regressor']:24s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f}", flush=True)
roda("3a efeitos", d, ["troca_fim_prazo", "renovacao", "troca_outras"], None)
s = d.copy(); s["fim_prazo"] = s.troca_fim_prazo + s.renovacao
roda("3a DIFERENCA troca no fim de prazo - renovacao", s, ["fim_prazo", "troca_fim_prazo", "troca_outras"], ["troca_fim_prazo"])
s = d.copy(); c19 = np.array([float(x in O.CORTE19) for x in k])
s["troca_fim_prazo"] = s.troca_fim_prazo * (1 - c19); s["troca_corte_2019"] = c19 * d.troca; s["fim_prazo"] = s.troca_fim_prazo + s.renovacao
roda("3b DIFERENCA sem as trocas de 2019 com corte", s, ["fim_prazo", "troca_fim_prazo", "troca_corte_2019", "troca_outras"], ["troca_fim_prazo"])
pd.DataFrame(res).to_csv(os.path.join(O.OUT, "T3ab_fim_de_prazo.csv"), index=False, encoding="utf-8-sig")
# 3c equilibrio na transicao anterior ao evento
P2 = os.path.join(os.path.dirname(BASE), "02. Parte 2 - scripts")
pf = pd.read_csv(os.path.join(P2, "painel_full.csv"), dtype={"AP": str})[["AP", "ano", "pop_estimada"]]
ic = pd.read_csv(os.path.join(P2, "icsap_ap_ano.csv"), dtype={"AP": str}).merge(pf, on=["AP", "ano"])
ic["icsap_tx"] = ic.icsap / ic.pop_estimada * 1e4
full = E5.painel(min_vinc=0)[["AP", "ano", "perm_unidade", "var_estoque"]]
ev = pd.DataFrame([(a, y, 1.0) for a, y in FIMC] + [(a, y, 0.0) for a, y in REN], columns=["AP", "ano_evento", "troca"])
ev["ano"] = ev.ano_evento - 1
ev = ev.merge(full, on=["AP", "ano"], how="left").merge(ic[["AP", "ano", "icsap_tx"]], on=["AP", "ano"], how="left")
W = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)]); rng = np.random.default_rng(1)
def wcr(s, y, B=999):
    s = s.dropna(subset=[y]); X = pd.get_dummies(s.ano, prefix="t", drop_first=True, dtype=float)
    X.insert(0, "troca", s.troca.values); X.insert(0, "c", 1.0); X = X.values; Y = s[y].values; g = s.AP.values
    G, idx = np.unique(g, return_inverse=True)
    def tstat(Y):
        XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ X.T @ Y; e = Y - X @ b
        M = sum(np.outer(X[idx == j].T @ e[idx == j], X[idx == j].T @ e[idx == j]) for j in range(len(G)))
        V = XtXi @ M @ XtXi * len(G) / (len(G) - 1); return b[1], np.sqrt(V[1, 1])
    b, se = tstat(Y); Xr = np.delete(X, 1, axis=1); yr = Xr @ np.linalg.lstsq(Xr, Y, rcond=None)[0]; er = Y - yr
    ts = [];
    for _ in range(B):
        bb, ss = tstat(yr + er * rng.choice(W, len(G))[idx]); ts.append(bb / ss)
    return b, se, np.mean(np.abs(ts) >= abs(b / se)), len(s)
L = []
for y in ["perm_unidade", "var_estoque", "icsap_tx"]:
    b, se, p, n = wcr(ev, y)
    L.append(dict(variavel_pre_evento=y, media_troca=ev[ev.troca == 1][y].mean(), media_renovacao=ev[ev.troca == 0][y].mean(), diferenca_ef_ano=b, ep=se, p_wcr=p, n=n))
o = pd.DataFrame(L); o.to_csv(os.path.join(O.OUT, "T3c_equilibrio_pre_evento.csv"), index=False, encoding="utf-8-sig")
print("\n3c equilibrio (transicao anterior ao evento):\n", o.round(3).to_string(index=False))
ev.to_csv(os.path.join(O.OUT, "T3c_eventos.csv"), index=False, encoding="utf-8-sig")
