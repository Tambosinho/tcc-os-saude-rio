"""A1.3: event study mensal da ICSAP em torno das trocas de gestor.
Base AP-mes, jan/2008-set/2025 (2.130 obs.). Desfecho principal: ICSAP por 10 mil hab., anualizada.
Janela: 12 meses antes a 11 meses depois do mes de inicio do novo gestor, em trimestres
(q_m4 = meses -12 a -10, ..., q_m1 = -3 a -1, q_p0 = mes da troca e 2 seguintes, ..., q_p3 = 9 a 11).
Referencia: AP-meses fora de qualquer janela. EF de AP e de ano-mes (descontam choques comuns, como a covid-19
e a sazonalidade da cidade). EP por AP, WCR Webb 9.999.
E1 = trimestres; E2 = agregado (pre12 = media dos 12 meses antes; post12 = media dos 12 meses depois);
E3 = salto na troca: janela (qualquer mes da janela) + post12 -> o coeficiente de post12 e a diferenca depois - antes;
E4 = diagnostico com janela de 24 meses em semestres (quando comeca a elevacao)."""
import os, pandas as pd
import est_mensal as M
OUT = os.path.join(M.BASE, "02. Resultados")
s = M.base()
print("obs:", len(s), "| AP-meses na janela:", int(s.na_janela.sum()), "| referencia:", int((~s.na_janela).sum()))
res = []
for y, yn in [("icsap_tx", "ICSAP (/10 mil hab., anualizada)"), ("icsap_pct", "ICSAP (% das internacoes)")]:
    for r in M.estimar(s, y, M.BINS):
        r.update(modelo="E1 trimestres", desfecho=yn); res.append(r)
        print(f"E1 {yn:34s} {r['regressor']:6s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f}", flush=True)
    for r in M.estimar(s, y, ["pre12", "post12"]):
        r.update(modelo="E2 agregado", desfecho=yn); res.append(r)
        print(f"E2 {yn:34s} {r['regressor']:6s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f}", flush=True)
s["janela"] = s.pre12 + s.post12
for y, yn in [("icsap_tx", "ICSAP (/10 mil hab., anualizada)"), ("icsap_pct", "ICSAP (% das internacoes)")]:
    for r in M.estimar(s, y, ["janela", "post12"], testar=["post12"]):
        r.update(modelo="E3 salto (depois - antes)", desfecho=yn, regressor="post12 - pre12"); res.append(r)
        print(f"E3 {yn:34s} salto  {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f}", flush=True)
s24 = M.base(janela=24)
rel = []
import numpy as np
e = pd.read_csv(os.path.join(M.BASE, "03. Bases", "eventos_trocas.csv"), dtype={"AP": str}); e = e[e.base]
e["m"] = pd.PeriodIndex(e.mes_evento, freq="M").map(lambda p: p.ordinal)
SEM = [f"s_m{k}" for k in (4, 3, 2, 1)] + [f"s_p{k}" for k in (0, 1, 2, 3)]
for c in SEM: s24[c] = 0.0
for _, r in e.iterrows():
    rr = s24.m - r.m; dd = (s24.AP == r.AP) & (rr >= -24) & (rr <= 23)
    k = np.floor(rr[dd] / 6).astype(int)
    for kk, c in zip(range(-4, 4), SEM): s24.loc[dd[dd].index[k == kk], c] += 1
for r in M.estimar(s24, "icsap_tx", SEM):
    r.update(modelo="E4 janela 24 meses (semestres)", desfecho="ICSAP (/10 mil hab., anualizada)"); res.append(r)
    print(f"E4 {r['regressor']:6s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f}", flush=True)
o = pd.DataFrame(res)[["modelo", "desfecho", "regressor", "coef", "ep", "p_wcr", "n", "clusters"]]
o.to_csv(os.path.join(OUT, "A1.3_event_study_mensal.csv"), index=False, encoding="utf-8-sig")
ref = s[~s.na_janela]
print("media de referencia: icsap_tx", round(ref.icsap_tx.mean(), 1), "| icsap_pct", round(ref.icsap_pct.mean(), 2))
