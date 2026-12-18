"""Funcoes de estimacao da Fase 5 (H1). Mesma logica de testes.py da Parte 2:
MQO com efeitos fixos de AP e de ano (ano = ano de chegada da transicao), EP agrupado por AP (CR1)
e p-valor por wild cluster bootstrap restrito (WCR) com pesos de Webb.
Diferencas em relacao a testes.py: aceita controles, varios regressores de interesse (um teste por regressor),
pesos (MQP) e tendencia linear por AP."""
import os
import numpy as np, pandas as pd
from comum import RES
W = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
PERM = os.path.join(RES, "4.3_permanencia_ap_transicao.csv")

def painel(variante="principal (sem residentes)", categoria="ambos", min_vinc=30):
    """Painel AP-transicao da etapa 4.3 com as variaveis da Fase 5."""
    d = pd.read_csv(PERM, dtype={"AP": str})
    d = d[(d.variante == variante) & (d.categoria == categoria)].copy()
    for c in ["troca", "troca_R1", "troca_R2", "troca_R3"]:
        d[c] = d[c].astype(float)
    d["ano"] = d["para"]
    # variacao do estoque de vinculos entre dez/t e dez/t+1, em %
    d["var_estoque"] = 100 * (d.vinculos_t1 - d.vinculos_t) / d.vinculos_t
    d["corte_estoque"] = d.var_estoque.clip(upper=0)          # so a parte negativa
    if min_vinc: d = d[d.vinculos_t >= min_vinc]
    return d.sort_values(["AP", "ano"]).reset_index(drop=True)

def _design(s, cols, trend=False):
    X = pd.get_dummies(s.AP, prefix="a", drop_first=True, dtype=float).join(
        pd.get_dummies(s.ano, prefix="t", drop_first=True, dtype=float))
    if trend:
        for a in sorted(s.AP.unique())[1:]:
            X["tr_" + a] = (s.AP == a) * (s.ano - 2018)
    for i, c in enumerate(cols):
        X.insert(i, c, s[c].values.astype(float))
    X.insert(0, "const", 1.0)
    return X.values.astype(float), list(X.columns)

def _crve(X, e, g, XtXi):
    G = np.unique(g); M = np.zeros((X.shape[1],) * 2)
    for k in G:
        sc = X[g == k].T @ e[g == k]; M += np.outer(sc, sc)
    n, kk = X.shape; c = len(G) / (len(G) - 1) * (n - 1) / (n - kk)
    return XtXi @ M @ XtXi * c

def estimar(s, y, xs, controles=(), testar=None, trend=False, peso=None, B=9999, seed=20261120):
    """Retorna uma linha por regressor testado: coef, EP (CR1), p-valor WCR, n, clusters."""
    rng = np.random.default_rng(seed)
    cols = list(xs) + list(controles)
    s = s.dropna(subset=[y] + cols).copy()
    X, nomes = _design(s, cols, trend)
    Y = s[y].values.astype(float); g = s.AP.values
    if peso is not None:
        r = np.sqrt(s[peso].values.astype(float)); X = X * r[:, None]; Y = Y * r
    XtXi = np.linalg.pinv(X.T @ X)
    b = XtXi @ (X.T @ Y); e = Y - X @ b; V = _crve(X, e, g, XtXi)
    G = np.unique(g); idx = np.searchsorted(G, g)
    out = []
    for v in (testar or xs):
        j = nomes.index(v); se = np.sqrt(V[j, j]); t = b[j] / se
        Xr = np.delete(X, j, axis=1); br = np.linalg.lstsq(Xr, Y, rcond=None)[0]
        yr = Xr @ br; er = Y - yr; ts = np.empty(B)
        for i in range(B):
            w = rng.choice(W, len(G)); ys = yr + er * w[idx]; bs = XtXi @ (X.T @ ys); es = ys - X @ bs
            ts[i] = bs[j] / np.sqrt(_crve(X, es, g, XtXi)[j, j])
        p = (np.abs(ts) >= abs(t)).mean()
        out.append(dict(regressor=v, coef=b[j], ep=se, p_wcr=p, n=len(s), clusters=len(G)))
    return out
