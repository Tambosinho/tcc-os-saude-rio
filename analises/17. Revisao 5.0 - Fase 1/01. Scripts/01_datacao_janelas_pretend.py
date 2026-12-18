"""00_PROTOCOLO_FASE1.md, itens 1.1, 1.2 e 1.3 (T1 a T3). Uso: python3 01_... [parte]  (partes: datacao, janelas, ic, pretend)"""
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_comum import *
parte = sys.argv[1]
d0 = painel(); ev = eventos(); MJ = ["J", "P3", "Bpre", "Bpost"]
res = []
def grava(nome):
    pd.DataFrame(res).to_csv(f"{OUT}/F1_{nome}.csv", index=False, encoding="utf-8-sig")

if parte == "datacao":
    d = d0.copy(); d["y1_ult"] = d.groupby("AP").y1.shift(-1)
    MEV = [f"k{k:+d}" for k in range(-3, 4)]
    def mev(df):
        df = df.copy(); K = kmat(df, ev)
        for k in range(-3, 4): df[f"k{k:+d}"] = (K == k).sum(axis=1).astype(float)
        df["Bpre"] = ((K >= -12) & (K <= -4)).sum(axis=1).astype(float); df["Bpost"] = ((K >= 4) & (K <= 12)).sum(axis=1).astype(float)
        return df
    dm = mev(d)
    for y, nome in [("y1", "D0 primeiro mes ausente"), ("y1_ult", "D1 ultimo mes presente"), ("y1_so_t", "D2 ausencia so em t")]:
        m = Modelo(dm, y, MEV + ["Bpre", "Bpost"])
        for v in MEV:
            b, se = m.coef(v); p = m.wcr([v])[1]
            res.append(dict(datacao=nome, k=int(v[1:]), coef=b, ep=se, p_wcr=p, n=len(m.s)))
            print(nome, v, round(b, 2), round(se, 2), round(p, 4), flush=True)
    grava("11_datacao")
    # cruzamento com o pico das rescisoes (documentos de rescisao por mes, OSINFO)
    R = pd.read_csv(f"{D}/15. Despesas OSINFO/02. Resultados/OS_serie_docs_rescisao_m-6_m+6.csv")
    cr = []
    for ap, m0 in ev:
        lab = f"{ap}/{m0 // 100}"
        if lab not in set(R.evento): continue
        r = R[R.evento == lab].iloc[0].drop("evento").dropna()
        ser = {idx(int(c)) - idx(m0): float(v) for c, v in r.items()}
        ser = {k: v for k, v in ser.items() if -3 <= k <= 6}
        y = d[(d.AP == ap)].assign(k=lambda x: x.ym.map(idx) - idx(m0)); y = y[(y.k >= -3) & (y.k <= 6)].set_index("k").y1
        cr.append(dict(evento=lab, k_pico_rescisao=max(ser, key=ser.get) if ser else None, docs_pico=max(ser.values()) if ser else None,
                       k_pico_saida_D0=int(y.idxmax()), saida_pico=float(y.max())))
    pd.DataFrame(cr).to_csv(f"{OUT}/F1_11_pico_rescisao_x_saida.csv", index=False, encoding="utf-8-sig"); print(pd.DataFrame(cr).to_string())

elif parte == "janelas":
    K = kmat(d0, ev); n_ev = (np.abs(K) <= 12).sum(axis=1)
    e1 = marca(d0[n_ev <= 1].reset_index(drop=True), ev)
    e2 = marca(d0, ev, modo="proximo")
    gap = {}
    for i, (a, m) in enumerate(ev):
        gap[i] = min([abs(idx(m) - idx(m2)) for j, (a2, m2) in enumerate(ev) if a2 == a and j != i] or [999])
    ev3 = [e for i, e in enumerate(ev) if gap[i] >= 12]; fora = [e for i, e in enumerate(ev) if gap[i] < 12]
    Kf = kmat(d0, fora); drop = (np.abs(Kf) <= 12).any(axis=1) if fora else np.zeros(len(d0), bool)
    e3 = marca(d0[~drop].reset_index(drop=True), ev3)
    for nome, df, nev in [("E0 principal (soma)", marca(d0, ev), len(ev)), ("E1 sem meses compartilhados", e1, len(ev)),
                          ("E2 evento mais proximo", e2, len(ev)), ("E3 so eventos isolados", e3, len(ev3))]:
        m = Modelo(df, "y1", MJ)
        for v in ["J", "P3"]:
            b, se = m.coef(v); p = m.wcr([v])[1]
            res.append(dict(especificacao=nome, regressor=v, coef=b, ep=se, p_wcr=p, n=len(m.s), eventos=nev))
            print(nome, v, round(b, 3), round(se, 3), round(p, 4), len(m.s), nev, flush=True)
    print("eventos fora de E3:", fora)
    grava("12_janelas")

elif parte == "ic":
    m = Modelo(marca(d0, ev), "y1", MJ); lo, hi = m.ic("J")
    b, se = m.coef("J"); p = m.wcr(["J"])[1]
    res.append(dict(regressor="J", coef=b, ep=se, p_wcr=p, ic_inf=lo, ic_sup=hi, metodo="inversao WCR (999 na busca, 9999 nas bordas)"))
    print(res[-1]); grava("12_ic_J")

elif parte == "pretend":
    # T1: P3 e Bpre conjuntos no M-J
    m = Modelo(marca(d0, ev), "y1", MJ); st, p = m.wcr(["P3", "Bpre"])
    res.append(dict(teste="T1 P3=Bpre=0 (M-J)", wald=st, p_wcr=p, gl=2, n=len(m.s))); print(res[-1], flush=True)
    # T2: estudo de evento -12..+12, leads conjuntos
    de, cols = marca_es(d0, ev); me = Modelo(de, "y1", cols)
    leads = [c for c in cols if int(c[1:]) < 0]
    st, p = me.wcr(leads); res.append(dict(teste="T2 leads k-12..k-1 conjuntos", wald=st, p_wcr=p, gl=len(leads), n=len(me.s))); print(res[-1], flush=True)
    st, p = me.wcr([c for c in cols if -6 <= int(c[1:]) <= -1]); res.append(dict(teste="T2b leads k-6..k-1 conjuntos", wald=st, p_wcr=p, gl=6, n=len(me.s))); print(res[-1], flush=True)
    es = pd.DataFrame([dict(k=int(c[1:]), coef=me.coef(c)[0], ep=me.coef(c)[1]) for c in cols]); es.to_csv(f"{OUT}/F1_13_event_study_k-12_k+12.csv", index=False, encoding="utf-8-sig")
    # T3: extrapolacao linear dos leads
    jl = me.j(leads); jw = me.j([f"e{k:+d}" for k in (0, 1, 2)]); kk = np.array([int(c[1:]) for c in leads], float)
    def ajust(b, V):
        w = 1 / np.diag(V)[jl]; A = np.c_[np.ones_like(kk), kk]
        coef = np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * b[jl]))
        return float(np.mean(b[jw] - (coef[0] + coef[1] * np.array([0, 1, 2])))), coef
    a0, coef = ajust(me.b, me.V)
    rng = np.random.default_rng(SEED); idxg = np.searchsorted(me.G, me.g); bs_ = []
    yhat = me.X @ me.b
    for _ in range(9999):
        w = rng.choice(W, len(me.G)); ys = yhat + me.e * w[idxg]; bb = me.XtXi @ (me.X.T @ ys); ee = ys - me.X @ bb
        bs_.append(ajust(bb, me.vcov(ee))[0])
    sem = float(np.mean(me.b[jw]))
    res.append(dict(teste="T3 media k0..k2 sem ajuste", estimativa=sem))
    res.append(dict(teste="T3 media k0..k2 menos tendencia linear dos leads", estimativa=a0, ic_inf=np.percentile(bs_, 2.5), ic_sup=np.percentile(bs_, 97.5),
                    inclinacao_pre=coef[1], intercepto_pre=coef[0], metodo="wild cluster bootstrap nao restrito, percentil, 9999"))
    print(res[-2:], flush=True); grava("13_pretendencias")
