"""Funcoes da A1: base AP-mes com indicadores de evento e estimacao com EF de AP e de ano-mes,
EP agrupado por AP (CR1) e p-valor por wild cluster bootstrap restrito (WCR) com pesos de Webb.
Mesma inferencia de testes.py (Parte 2) e est_fase5.py (H1), em versao vetorizada: como o ajuste
restrito pertence ao espaco das colunas de X, no bootstrap b*_j = a_j'X'(e_r*w) e e* = M(e_r*w)."""
import os, numpy as np, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
BINS = ["q_m4", "q_m3", "q_m2", "q_m1", "q_p0", "q_p1", "q_p2", "q_p3"]   # trimestres -12..-1 e 0..11

def base(variante="base", janela=12, dados=None):
    """Serie AP-mes + indicadores. Cada indicador soma as trocas da AP naquela distancia (modelo de defasagens
    distribuidas). AP-meses dentro da janela de uma troca da lista base RETIRADA pela variante (e fora da janela das mantidas)
    saem da amostra, para nao contaminar a referencia."""
    s = (pd.read_csv(os.path.join(BASE, "03. Bases", "icsap_ap_mes.csv"), dtype={"AP": str}) if dados is None
         else dados.copy())   # dados: outra base AP-mes com as colunas AP, t (AAAA-MM) e mes_cal (usada na A2)
    s["per"] = pd.PeriodIndex(s.t, freq="M"); s["m"] = s.per.map(lambda p: p.ordinal)
    e = pd.read_csv(os.path.join(BASE, "03. Bases", "eventos_trocas.csv"), dtype={"AP": str})
    e["m"] = pd.PeriodIndex(e.mes_evento, freq="M").map(lambda p: p.ordinal)
    for c in BINS + ["pre12", "post12"]: s[c] = 0.0
    s["fora"] = False; s["na_janela"] = False
    for _, r in e.iterrows():
        rel = s.m - r.m; dentro = (s.AP == r.AP) & (rel >= -janela) & (rel <= janela - 1)
        if not r[variante]:
            if r["base"]: s.loc[dentro, "fora"] = True   # so trocas da lista base retiradas pela variante
            continue
        s.loc[dentro, "na_janela"] = True
        q = np.floor(rel[dentro] / 3).astype(int)
        for k, c in zip(range(-4, 4), BINS):
            s.loc[dentro[dentro].index[q == k], c] += 1
        s.loc[dentro & (rel < 0), "pre12"] += 1; s.loc[dentro & (rel >= 0), "post12"] += 1
    s = s[~(s.fora & ~s.na_janela)].copy()
    return s.reset_index(drop=True)

def _design(s, cols, tempo="t", trend=False, sazon=False):
    partes = [pd.get_dummies(s.AP, prefix="a", drop_first=True, dtype=float),
              pd.get_dummies(s[tempo], prefix="t", drop_first=True, dtype=float)]
    aps = sorted(s.AP.unique())[1:]; extra = {}
    if trend:
        tt = (s.m - s.m.mean()) / 12 if "m" in s else s.ano - 2018
        for a in aps: extra["tr_" + a] = (s.AP == a) * tt
    if sazon:
        for a in aps:
            for mc in range(2, 13): extra[f"sz_{a}_{mc}"] = ((s.AP == a) & (s.mes_cal == mc)).astype(float)
    if extra: partes.append(pd.DataFrame(extra, index=s.index))
    frente = pd.DataFrame({"const": 1.0, **{c: s[c].values.astype(float) for c in cols}}, index=s.index)
    X = pd.concat([frente] + partes, axis=1)
    return X.values.astype(float), list(X.columns)

def estimar(s, y, xs, controles=(), testar=None, tempo="t", trend=False, sazon=False, peso=None, B=9999, seed=20261120):
    rng = np.random.default_rng(seed)
    cols = list(xs) + list(controles)
    s = s.dropna(subset=[y] + cols)
    X, nomes = _design(s, cols, tempo, trend, sazon)
    Y = s[y].values.astype(float); g = s.AP.values
    if peso is not None:
        r = np.sqrt(s[peso].values.astype(float)); X = X * r[:, None]; Y = Y * r
    keep = np.abs(X).sum(0) > 0; X = X[:, keep]; nomes = [n for n, k in zip(nomes, keep) if k]
    XtXi = np.linalg.pinv(X.T @ X); b = XtXi @ (X.T @ Y); e = Y - X @ b
    G, idx = np.unique(g, return_inverse=True); C = np.zeros((len(G), len(Y))); C[idx, np.arange(len(Y))] = 1
    n, K = X.shape; K = np.linalg.matrix_rank(X); cc = len(G) / (len(G) - 1) * (n - 1) / (n - K)
    out = []
    for v in (testar or xs):
        j = nomes.index(v); a = XtXi[j]; q = X @ a
        se = np.sqrt(cc * ((C @ (q * e)) ** 2).sum()); t = b[j] / se
        Xr = np.delete(X, j, axis=1); br = np.linalg.lstsq(Xr, Y, rcond=None)[0]; er = Y - Xr @ br
        ts = []
        for ch in range(0, B, 2000):
            nb = min(2000, B - ch); U = er[:, None] * rng.choice(W, (len(G), nb))[idx]
            XU = X.T @ U; bs = a @ XU; Es = U - X @ (XtXi @ XU)
            ts.append(bs / np.sqrt(cc * ((C @ (q[:, None] * Es)) ** 2).sum(0)))
        ts = np.concatenate(ts); p = (np.abs(ts) >= abs(t)).mean()
        out.append(dict(regressor=v, coef=b[j], ep=se, p_wcr=p, n=n, clusters=len(G)))
    return out

def coef_rapido(s, y, x, tempo="t"):
    """So o coeficiente (para a inferencia por permutacao)."""
    X, nomes = _design(s, [x], tempo); return np.linalg.lstsq(X, s[y].values, rcond=None)[0][1]
