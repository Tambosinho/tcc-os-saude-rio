"""A1.4: robustez do padrao da A1.3 (modelo agregado): pre12 (12 meses antes), post12 (12 meses depois) e
salto (depois - antes). EF de AP e ano-mes, EP por AP, WCR Webb 999. Desfecho principal: ICSAP /10 mil hab. anualizada.
Uso: python 04_robustez.py [parte]  (parte 1 = especificacoes; parte 2 = deixa uma AP fora; parte 3 = permutacao)."""
import os, sys, numpy as np, pandas as pd
import est_mensal as M
OUT = os.path.join(M.BASE, "02. Resultados"); B = 999
parte = sys.argv[1] if len(sys.argv) > 1 else "1"
def prep(s): s = s.copy(); s["janela"] = s.pre12 + s.post12; return s
def tres(grupo, nome, s, y="icsap_tx", **kw):
    a = M.estimar(s, y, ["pre12", "post12"], B=B, **kw)
    c = M.estimar(s, y, ["janela", "post12"], testar=["post12"], B=B, **kw)[0]; c["regressor"] = "salto"
    rows = []
    for r in a + [c]:
        r.update(grupo=grupo, teste=nome, desfecho=y); rows.append(r)
    pr, po, sa = rows
    print(f"{grupo:16s} {nome:40s} antes {pr['coef']:6.2f} (p {pr['p_wcr']:.3f}) | depois {po['coef']:6.2f} (p {po['p_wcr']:.3f}) | salto {sa['coef']:6.2f} (p {sa['p_wcr']:.3f}) n={pr['n']}", flush=True)
    return rows
S = prep(M.base())
res = []
if parte == "1":
    res += tres("0 principal", "agregado, 999 repeticoes", S)
    res += tres("1 desfecho", "ICSAP % das internacoes", S, y="icsap_pct")
    res += tres("2 trocas", "R1 (+ AP 3.3 em fev/2020)", prep(M.base("R1")))
    res += tres("2 trocas", "R2 (sem 4.0 em jul/2020)", prep(M.base("R2")))
    res += tres("2 trocas", "R3 (sem trocas de 2011)", prep(M.base("R3")))
    res += tres("2 trocas", "so a primeira de cada grupo (21)", prep(M.base("primeira_do_grupo")))
    res += tres("2 trocas", "so trocas isoladas (17)", prep(M.base("isolada")))
    pand = S[~((S.t >= "2020-03") & (S.t <= "2021-12"))]
    res += tres("3 amostra", "sem mar/2020-dez/2021 (covid-19)", pand)
    res += tres("3 amostra", "ate dez/2019 (antes da covid-19)", S[S.t <= "2019-12"])
    res += tres("4 modelo", "tendencia linear por AP", S, trend=True)
    res += tres("4 modelo", "sazonalidade por AP", S, sazon=True)
    res += tres("4 modelo", "ponderado pela populacao", S, peso="pop")
    pd.DataFrame(res).to_csv(os.path.join(OUT, "A1.4_robustez_parte1.csv"), index=False, encoding="utf-8-sig")
elif parte == "2":
    for ap in sorted(S.AP.unique()):
        res += tres("5 deixa uma AP fora", f"sem AP {ap}", S[S.AP != ap])
    pd.DataFrame(res).to_csv(os.path.join(OUT, "A1.4_robustez_parte2_LOO.csv"), index=False, encoding="utf-8-sig")
else:
    # inferencia por permutacao: cada troca recebe um mes aleatorio na propria AP (jan/2009-set/2024),
    # 2.000 sorteios; p = parcela dos sorteios com |coef| >= |coef observado|
    rng = np.random.default_rng(7)
    e = pd.read_csv(os.path.join(M.BASE, "03. Bases", "eventos_trocas.csv"), dtype={"AP": str}); e = e[e.base]
    lo, hi = pd.Period("2009-01", "M").ordinal, pd.Period("2024-09", "M").ordinal
    S0 = pd.read_csv(os.path.join(M.BASE, "03. Bases", "icsap_ap_mes.csv"), dtype={"AP": str})
    S0["m"] = pd.PeriodIndex(S0.t, freq="M").map(lambda p: p.ordinal)
    X, _ = M._design(S0.assign(z=0.0), ["z"]); F = np.delete(X, 1, axis=1)
    P = np.eye(len(S0)) - F @ np.linalg.pinv(F.T @ F) @ F.T
    yt = P @ S0.icsap_tx.values; apv = S0.AP.values; mv = S0.m.values
    def coefs(meses):
        pre = np.zeros(len(S0)); post = np.zeros(len(S0))
        for ap, m in meses:
            rel = mv - m; ok = apv == ap
            pre += ok & (rel >= -12) & (rel < 0); post += ok & (rel >= 0) & (rel <= 11)
        Z = P @ np.column_stack([pre, post]); b = np.linalg.lstsq(Z, yt, rcond=None)[0]
        Zs = P @ np.column_stack([pre + post, post]); bs = np.linalg.lstsq(Zs, yt, rcond=None)[0]
        return b[0], b[1], bs[1]
    obs = coefs(list(zip(e.AP, pd.PeriodIndex(e.mes_evento, freq="M").map(lambda p: p.ordinal))))
    sim = np.array([coefs([(ap, rng.integers(lo, hi + 1)) for ap in e.AP]) for _ in range(2000)])
    p = (np.abs(sim) >= np.abs(np.array(obs))).mean(0)
    o = pd.DataFrame(dict(regressor=["pre12", "post12", "salto"], coef=obs, p_permutacao=p,
                          pct5=np.percentile(sim, 5, axis=0), pct95=np.percentile(sim, 95, axis=0)))
    o.to_csv(os.path.join(OUT, "A1.4_robustez_parte3_permutacao.csv"), index=False, encoding="utf-8-sig")
    print(o.round(3).to_string(index=False))
