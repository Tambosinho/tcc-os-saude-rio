"""Fase 1 (00_PROTOCOLO_FASE1.md): funcoes comuns. Mesmo desenho do pre-registro mensal (09/03_estimacao_mensal.py):
MQO com efeitos fixos de AP e de mes-calendario, EP CR1 agrupado por AP, WCR restrito com pesos de Webb."""
import os, sys, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts")
from comum import trocas
import est_fase5 as E5
P09 = f"{D}/09. CNES-PF mensal (trocas)/03. Resultados"
OUT = f"{D}/17. Revisao 5.0 - Fase 1/02. Resultados"
W = E5.W
SEED = 20261124

def idx(ym): return (ym // 100) * 12 + ym % 100
def mes0(x):
    y, m = x.year, x.month + (1 if x.day > 15 else 0)
    return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)

def painel():
    d = pd.read_csv(f"{P09}/painel_ap_mes.csv", dtype={"AP": str})
    d["ano"] = d.ym
    return d.sort_values(["AP", "ym"]).reset_index(drop=True)

def eventos(r1=False):
    t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True); t["m0"] = t.dt.map(mes0)
    ev = t[(t.m0 >= 201907) & (t.m0 <= 202206)][["AP", "m0"]].values.tolist()
    if r1: ev = ev + [["3.3", mes0(pd.Timestamp("2020-02-21"))]]
    return [(a, int(m)) for a, m in ev]

def kmat(df, evs):
    """Matriz AP-mes x evento com k (NaN se outro AP)."""
    K = np.full((len(df), len(evs)), np.nan)
    ii = df.ym.map(idx).values
    for j, (ap, m0) in enumerate(evs):
        s = (df.AP == ap).values; K[s, j] = ii[s] - idx(m0)
    return K

def marca(df, evs, modo="soma"):
    """Indicadores M-J. modo: soma (pre-registro), proximo (E2: so o evento mais proximo)."""
    df = df.copy(); K = kmat(df, evs)
    if modo == "proximo":
        A = np.where(np.isnan(K), np.inf, np.abs(K))
        # empate: o mais recente (maior m0) -> menor k
        A2 = A + np.where(np.isnan(K), 0, 1e-6 * (K > 0))
        j = np.argmin(A2, axis=1); keep = np.zeros_like(K, dtype=bool)
        ok = np.isfinite(A.min(axis=1)); keep[np.arange(len(df))[ok], j[ok]] = True
        K = np.where(keep, K, np.nan)
    for c, lo, hi in [("J", 0, 2), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 4, 12)]:
        df[c] = ((K >= lo) & (K <= hi)).sum(axis=1).astype(float)
    return df

def marca_es(df, evs, lo=-12, hi=12, prefixo="e"):
    df = df.copy(); K = kmat(df, evs); cols = []
    for k in range(lo, hi + 1):
        c = f"{prefixo}{k:+d}"; df[c] = (K == k).sum(axis=1).astype(float); cols.append(c)
    return df, cols

def _scores(X, e, Z):  # G x k
    return Z @ (X * e[:, None])

class Modelo:
    def __init__(self, s, y, xs):
        s = s.dropna(subset=[y] + list(xs)).reset_index(drop=True)
        self.s = s; self.X, self.nomes = E5._design(s, list(xs)); self.Y = s[y].values.astype(float)
        self.g = s.AP.values; self.G = np.unique(self.g)
        self.Z = (self.g[None, :] == self.G[:, None]).astype(float)
        n, k = self.X.shape; self.c = len(self.G) / (len(self.G) - 1) * (n - 1) / (n - k)
        self.XtXi = np.linalg.pinv(self.X.T @ self.X)
        self.b = self.XtXi @ (self.X.T @ self.Y); self.e = self.Y - self.X @ self.b
        self.V = self.vcov(self.e)
    def vcov(self, e):
        S = _scores(self.X, e, self.Z); return self.c * self.XtXi @ (S.T @ S) @ self.XtXi
    def j(self, nomes): return [self.nomes.index(v) for v in nomes]
    def wald(self, b, V, J, b0):
        d = b[J] - b0; return float(d @ np.linalg.pinv(V[np.ix_(J, J)]) @ d)
    def wcr(self, testar, b0=None, B=9999, seed=SEED):
        """H0: beta[testar] = b0 (WCR restrito). Devolve estatistica observada e p bootstrap."""
        J = self.j(testar); b0 = np.zeros(len(J)) if b0 is None else np.asarray(b0, float)
        stat = self.wald(self.b, self.V, J, b0)
        y0 = self.Y - self.X[:, J] @ b0
        Xr = np.delete(self.X, J, axis=1); br = np.linalg.lstsq(Xr, y0, rcond=None)[0]
        yr = Xr @ br; er = y0 - yr
        rng = np.random.default_rng(seed); idxg = np.searchsorted(self.G, self.g); cnt = 0
        for _ in range(B):
            w = rng.choice(W, len(self.G)); ys = yr + er * w[idxg]
            bs = self.XtXi @ (self.X.T @ ys); es = ys - self.X @ bs
            if self.wald(bs, self.vcov(es), J, np.zeros(len(J))) >= stat: cnt += 1
        return stat, cnt / B
    def ic(self, v, passo=0.05, B=9999, alfa=0.05):
        """IC por inversao do teste WCR: busca grossa (B=999) e refinamento nas bordas (B)."""
        j = self.nomes.index(v); b = self.b[j]; se = np.sqrt(self.V[j, j])
        def aceita(b0, BB): return self.wcr([v], [b0], B=BB)[1] >= alfa
        lims = []
        for sinal in (-1, 1):
            x = b; dentro = True
            while dentro:
                x2 = x + sinal * 0.25 * se
                dentro = aceita(x2, 999); x = x2 if dentro else x
                if abs(x - b) > 8 * se: break
            # refinamento entre x (aceito) e x + 0,25 se (rejeitado), passo fixo
            grade = np.arange(0, 0.25 * se + passo, passo)
            ult = x
            for dx in grade:
                if aceita(x + sinal * dx, B): ult = x + sinal * dx
                else: break
            lims.append(ult)
        return min(lims), max(lims)
    def coef(self, v):
        j = self.nomes.index(v); return self.b[j], np.sqrt(self.V[j, j])
