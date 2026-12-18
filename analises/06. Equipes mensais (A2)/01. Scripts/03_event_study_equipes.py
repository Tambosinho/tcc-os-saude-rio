"""A2.3: event study mensal do numero de equipes de Saude da Familia em torno das trocas de gestor.
Mesmo desenho da A1 (funcoes em ../../05. ICSAP mensal (A1)/01. Scripts/est_mensal.py): EF de AP e de ano-mes,
EP por AP, WCR Webb; janela -12 a +11 meses; indicadores somam trocas sobrepostas.
Desfecho principal: 100 x ln(equipes ativas, definicao harmonizada) -> coeficientes ~ diferenca percentual.
Complementares (so ate abr/2020, antes da troca de codigos): 100 x ln(equipes, definicao estreita) e
% de equipes na definicao estreita entre as da harmonizada (proxy de equipes com composicao de ESF).
Periodo: jan/2009-set/2025."""
import os, sys, numpy as np, pandas as pd
A1 = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "05. ICSAP mensal (A1)", "01. Scripts")
sys.path.insert(0, A1); import est_mensal as M
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "02. Resultados")
q = pd.read_csv(os.path.join(BASE, "03. Bases", "equipes_esf_ap_mes.csv"), dtype={"AP": str})
q["ln_eq"] = 100 * np.log(q.n_eq)
q["ln_eq_estreita"] = np.where(q.ym <= 202004, 100 * np.log(q.n_eq_estreita.where(q.n_eq_estreita > 0)), np.nan)
q["pct_estreita"] = np.where(q.ym <= 202004, 100 * q.n_eq_estreita / q.n_eq, np.nan)
def prep(s): s = s.copy(); s["janela"] = s.pre12 + s.post12; return s
S = prep(M.base(dados=q))
print("obs:", len(S), "| AP-meses na janela:", int(S.na_janela.sum()))
res = []
def reg(mod, y, xs, testar=None, s=S, B=9999, nome=None):
    for r in M.estimar(s, y, xs, testar=testar, B=B):
        r.update(modelo=mod, desfecho=y)
        if nome: r["regressor"] = nome
        res.append(r)
        print(f"{mod:30s} {y:15s} {r['regressor']:14s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
reg("E1 trimestres", "ln_eq", M.BINS)
reg("E2 agregado", "ln_eq", ["pre12", "post12"])
reg("E3 salto", "ln_eq", ["janela", "post12"], testar=["post12"], nome="post12 - pre12")
for y in ["ln_eq_estreita", "pct_estreita"]:
    reg("E2 agregado (ate abr/2020)", y, ["pre12", "post12"], B=999)
    reg("E3 salto (ate abr/2020)", y, ["janela", "post12"], testar=["post12"], B=999, nome="post12 - pre12")
# janela de 24 meses em semestres
e = pd.read_csv(os.path.join(os.path.dirname(A1), "03. Bases", "eventos_trocas.csv"), dtype={"AP": str}); e = e[e.base]
e["m"] = pd.PeriodIndex(e.mes_evento, freq="M").map(lambda p: p.ordinal)
s24 = M.base(janela=24, dados=q); SEM = [f"s_m{k}" for k in (4, 3, 2, 1)] + [f"s_p{k}" for k in (0, 1, 2, 3)]
for c in SEM: s24[c] = 0.0
for _, r in e.iterrows():
    rr = s24.m - r.m; dd = (s24.AP == r.AP) & (rr >= -24) & (rr <= 23); k = np.floor(rr[dd] / 6).astype(int)
    for kk, c in zip(range(-4, 4), SEM): s24.loc[dd[dd].index[k == kk], c] += 1
reg("E4 janela 24 meses (semestres)", "ln_eq", SEM, s=s24)
pd.DataFrame(res)[["modelo", "desfecho", "regressor", "coef", "ep", "p_wcr", "n", "clusters"]].to_csv(
    os.path.join(OUT, "A2.3_event_study_equipes.csv"), index=False, encoding="utf-8-sig")
