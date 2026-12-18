"""A2.4: robustez do modelo agregado da A2.3 (antes, depois e salto), 100 x ln(equipes, harmonizada).
EF de AP e ano-mes, EP por AP, WCR Webb 999. Inclui deixa uma AP fora e permutacao de datas (2.000 sorteios)."""
import os, sys, numpy as np, pandas as pd
A1 = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "05. ICSAP mensal (A1)", "01. Scripts")
sys.path.insert(0, A1); import est_mensal as M
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(BASE, "02. Resultados"); B = 999
q = pd.read_csv(os.path.join(BASE, "03. Bases", "equipes_esf_ap_mes.csv"), dtype={"AP": str}); q["ln_eq"] = 100 * np.log(q.n_eq)
def prep(s): s = s.copy(); s["janela"] = s.pre12 + s.post12; return s
def tres(grupo, nome, s, y="ln_eq", **kw):
    a = M.estimar(s, y, ["pre12", "post12"], B=B, **kw)
    c = M.estimar(s, y, ["janela", "post12"], testar=["post12"], B=B, **kw)[0]; c["regressor"] = "salto"
    for r in a + [c]: r.update(grupo=grupo, teste=nome, desfecho=y)
    pr, po, sa = a + [c]
    print(f"{grupo:16s} {nome:36s} antes {pr['coef']:6.2f} (p {pr['p_wcr']:.3f}) | depois {po['coef']:6.2f} (p {po['p_wcr']:.3f}) | salto {sa['coef']:6.2f} (p {sa['p_wcr']:.3f}) n={pr['n']}", flush=True)
    return a + [c]
S = prep(M.base(dados=q)); res = []
res += tres("0 principal", "agregado, 999 repeticoes", S)
for v, nm in [("R1", "R1 (+ AP 3.3 em fev/2020)"), ("R2", "R2 (sem 4.0 em jul/2020)"), ("R3", "R3 (sem trocas de 2011)"),
              ("primeira_do_grupo", "so a primeira de cada grupo"), ("isolada", "so trocas isoladas")]:
    res += tres("1 trocas", nm, prep(M.base(v, dados=q)))
res += tres("2 amostra", "sem mar/2020-dez/2021 (covid-19)", S[~((S.t >= "2020-03") & (S.t <= "2021-12"))])
res += tres("2 amostra", "ate dez/2019", S[S.t <= "2019-12"])
res += tres("3 modelo", "tendencia linear por AP", S, trend=True)
res += tres("3 modelo", "nivel (equipes, sem log)", S, y="n_eq")
for ap in sorted(S.AP.unique()):
    res += tres("4 deixa uma AP fora", f"sem AP {ap}", S[S.AP != ap])
pd.DataFrame(res).to_csv(os.path.join(OUT, "A2.4_robustez.csv"), index=False, encoding="utf-8-sig")
# permutacao
rng = np.random.default_rng(7)
e = pd.read_csv(os.path.join(os.path.dirname(A1), "03. Bases", "eventos_trocas.csv"), dtype={"AP": str}); e = e[e.base]
lo, hi = pd.Period("2010-01", "M").ordinal, pd.Period("2024-09", "M").ordinal
S0 = q.copy(); S0["m"] = pd.PeriodIndex(S0.t, freq="M").map(lambda p: p.ordinal)
X, _ = M._design(S0.assign(z=0.0), ["z"]); F = np.delete(X, 1, axis=1)
P = np.eye(len(S0)) - F @ np.linalg.pinv(F.T @ F) @ F.T; yt = P @ S0.ln_eq.values; apv = S0.AP.values; mv = S0.m.values
def coefs(meses):
    pre = np.zeros(len(S0)); post = np.zeros(len(S0))
    for ap, m in meses:
        rel = mv - m; ok = apv == ap; pre += ok & (rel >= -12) & (rel < 0); post += ok & (rel >= 0) & (rel <= 11)
    b = np.linalg.lstsq(P @ np.column_stack([pre, post]), yt, rcond=None)[0]
    bs = np.linalg.lstsq(P @ np.column_stack([pre + post, post]), yt, rcond=None)[0]; return b[0], b[1], bs[1]
obs = coefs(list(zip(e.AP, pd.PeriodIndex(e.mes_evento, freq="M").map(lambda p: p.ordinal))))
sim = np.array([coefs([(ap, rng.integers(lo, hi + 1)) for ap in e.AP]) for _ in range(2000)])
o = pd.DataFrame(dict(regressor=["pre12", "post12", "salto"], coef=obs, p_permutacao=(np.abs(sim) >= np.abs(np.array(obs))).mean(0)))
o.to_csv(os.path.join(OUT, "A2.4_permutacao.csv"), index=False, encoding="utf-8-sig"); print(o.round(3).to_string(index=False))
