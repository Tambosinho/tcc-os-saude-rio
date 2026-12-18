"""P-1 e P-2 do pre-registro (00_PRE_REGISTRO_PRENATAL.md). MQP com EF absorvidos por projecoes alternadas;
EP CR1 por cluster; p-valor WCR (Webb, 9.999) nos dados residualizados (FWL). Uso: PARTE=1|2."""
import os, sys, numpy as np, pandas as pd
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DADOS = os.path.dirname(B)
sys.path.insert(0, os.path.join(DADOS, "04. CNES Profissionais (H1)", "01. Scripts")); from comum import trocas
O = os.path.join(B, "03. Resultados"); PARTE = os.environ.get("PARTE", "1")
d = pd.read_csv(os.path.join(O, "painel_bairro_mes.csv"), dtype={"bairro_cod": str, "AP": str})
d = d[(d.ym >= 201001) & (d.ym <= 202312)].copy()
def idx(v): return (v // 100) * 12 + v % 100
d["t"] = d.ym.map(idx)
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0); EV = t[["AP", "m0"]].values.tolist()
def demean(X, w, groups, tol=1e-9, it=500):
    X = X.copy()
    for _ in range(it):
        mx = 0
        for g in groups:
            sw = np.bincount(g, w); 
            for j in range(X.shape[1]):
                mu = np.bincount(g, w * X[:, j]) / np.where(sw > 0, sw, 1); X[:, j] -= mu[g]; mx = max(mx, np.abs(mu).max())
        if mx < tol: break
    return X
def fit(df, y, xs, fes, cl, w, testar, B_=9999, seed=20261122):
    df = df.dropna(subset=[y, w]); df = df[df[w] > 0]
    groups = [pd.factorize(df[f])[0] for f in fes]; ww = df[w].values.astype(float)
    Z = demean(np.column_stack([df[y].values] + [df[x].values for x in xs]).astype(float), ww, groups)
    Y, X = Z[:, 0], Z[:, 1:]; r = np.sqrt(ww); Yw, Xw = Y * r, X * r[:, None]; G = pd.factorize(df[cl])[0]; nG = G.max() + 1
    XtXi = np.linalg.pinv(Xw.T @ Xw); b = XtXi @ Xw.T @ Yw; e = Yw - Xw @ b
    n, k = Xw.shape; c = nG / (nG - 1) * (n - 1) / (n - k - len(np.unique(groups[0])))
    def se_cr(e_, j):
        s = np.zeros((nG, k)); s = np.column_stack([np.bincount(G, Xw[:, i] * e_, minlength=nG) for i in range(k)]); V = c * XtXi @ (s.T @ s) @ XtXi; return np.sqrt(V[j, j])
    rng = np.random.default_rng(seed); out = []
    webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
    for v in testar:
        j = xs.index(v); se = se_cr(e, j); tt = b[j] / se
        keep = [i for i in range(k) if i != j]; Xr = Xw[:, keep]; br = np.linalg.lstsq(Xr, Yw, rcond=None)[0]; er = Yw - Xr @ br
        cnt = 0
        for _ in range(B_):
            wb = webb[rng.integers(0, 6, nG)][G]; ys = Xr @ br + er * wb; bs = XtXi @ Xw.T @ ys; es = ys - Xw @ bs
            if abs(bs[j] / se_cr(es, j)) >= abs(tt): cnt += 1
        out.append(dict(regressor=v, coef=b[j], ep=se, t=tt, p_wcr=(cnt + 1) / (B_ + 1), n=n, clusters=nG, desfecho=y, dmd80=3.15 * se))
    return out
res = []
if PARTE == "1":
    for c in ["EXP", "Bpre", "Bpost", "EXP_11_15", "EXP_19_22"] + [f"q{q}" for q in range(-4, 8)]: d[c] = 0.0
    for ap, m0 in EV:
        k = d.t - idx(m0); s = d.AP == ap; per = "EXP_11_15" if m0 <= 201512 else "EXP_19_22"
        d.loc[s & k.between(1, 9), "EXP"] += 1; d.loc[s & k.between(1, 9), per] += 1
        d.loc[s & k.between(-12, 0), "Bpre"] += 1; d.loc[s & k.between(10, 21), "Bpost"] += 1
        for q in range(-4, 8): d.loc[s & k.between(3 * q, 3 * q + 2), f"q{q}"] += 1
    for y, w in [("Y1", "ninf"), ("Y2", "ninf2")]:
        res += fit(d, y, ["EXP", "Bpre", "Bpost"], ["bairro_cod", "t"], "AP", w, ["EXP"])
        res += [dict(r, especificacao="por periodo") for r in fit(d, y, ["EXP_11_15", "EXP_19_22", "Bpre", "Bpost"], ["bairro_cod", "t"], "AP", w, ["EXP_11_15", "EXP_19_22"], B_=1999)]
    es = [f"q{q}" for q in range(-4, 8)]
    res += [dict(r, especificacao="event study trimestral (descritivo)") for r in fit(d, "Y1", es, ["bairro_cod", "t"], "AP", "ninf", es, B_=999)]
    for r in res: r.setdefault("especificacao", "P-1 principal")
    pd.DataFrame(res).to_csv(os.path.join(O, "P1_resultados.csv"), index=False, encoding="utf-8-sig")
else:
    dz = pd.read_csv(os.path.join(O, "dose_bairro_troca.csv"), dtype={"bairro_cod": str, "AP": str})
    d = d[d.bairro_cod.isin(dz.bairro_cod.unique())].copy(); d["apt"] = d.AP + "_" + d.t.astype(str)
    d["DOSE"] = 0.0; d["DOSE_PRE"] = 0.0
    for _, r in dz.iterrows():
        k = d.t - idx(int(r.m0)); s = (d.bairro_cod == r.bairro_cod) & (d.AP == r.AP)
        d.loc[s & k.between(1, 9), "DOSE"] += r.perda / 10; d.loc[s & k.between(-9, -1), "DOSE_PRE"] += r.perda / 10
    for y, w in [("Y1", "ninf"), ("Y2", "ninf2")]:
        for cl in ["bairro_cod", "AP"]:
            res += [dict(r, cluster=cl, especificacao="P-2") for r in fit(d, y, ["DOSE", "DOSE_PRE"], ["bairro_cod", "apt"], cl, w, ["DOSE", "DOSE_PRE"], B_=(9999 if cl == "AP" else 999))]
    pd.DataFrame(res).to_csv(os.path.join(O, "P2_resultados.csv"), index=False, encoding="utf-8-sig")
for r in res: print(f"{r.get('especificacao',''):28s} {r['desfecho']} {r['regressor']:10s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']} G={r['clusters']}", flush=True)
