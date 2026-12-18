"""A2.5: Figura A2-1 - equipes de Saude da Familia em torno das trocas (event study mensal, trimestres, -12 a +11).
(a) todas as 25 trocas; (b) sem as trocas de 2011 (variante R3). 100 x ln(equipes): coeficiente ~ diferenca %.
Barras = IC de 95% (EP por AP, t de 9 g.l.). WCR com 999 repeticoes para o painel (b)."""
import os, sys, numpy as np, pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
A1 = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "05. ICSAP mensal (A1)", "01. Scripts")
sys.path.insert(0, A1); import est_mensal as M
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = pd.read_csv(os.path.join(BASE, "03. Bases", "equipes_esf_ap_mes.csv"), dtype={"AP": str}); q["ln_eq"] = 100 * np.log(q.n_eq)
r = pd.read_csv(os.path.join(BASE, "02. Resultados", "A2.3_event_study_equipes.csv"))
a = r[(r.modelo == "E1 trimestres")].reset_index(drop=True)
b = pd.DataFrame(M.estimar(M.base("R3", dados=q), "ln_eq", M.BINS, B=999))
b.to_csv(os.path.join(BASE, "02. Resultados", "A2.5_event_study_R3_trimestres.csv"), index=False, encoding="utf-8-sig")
FGV = dict(escuro="#003A79", laranja="#E29200", c40="#AFAEB4")
mpl.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .6,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "savefig.dpi": 300, "savefig.bbox": "tight"})
rot = ["−12 a\n−10", "−9 a\n−7", "−6 a\n−4", "−3 a\n−1", "0 a 2", "3 a 5", "6 a 8", "9 a 11"]
fig, axs = plt.subplots(1, 2, figsize=(16 / 2.54, 6.2 / 2.54), sharey=True, gridspec_kw=dict(wspace=.08))
for ax, e, tit in zip(axs, [a, b], ["(a) todas as trocas (25)", "(b) sem as trocas de 2011 (22)"]):
    x = range(len(e))
    ax.axhline(0, color=FGV["c40"], lw=.7, zorder=0); ax.axvline(3.5, color=FGV["c40"], lw=.6, ls=":", zorder=0)
    ax.errorbar(x, e.coef, yerr=2.262 * e.ep, fmt="none", ecolor=FGV["c40"], elinewidth=1.1, capsize=2, zorder=1)
    ax.scatter(x, e.coef, c=[FGV["escuro"]] * 4 + [FGV["laranja"]] * 4, s=18, zorder=2)
    ax.set_xticks(list(x)); ax.set_xticklabels(rot, fontsize=6.3); ax.set_title(tit, fontsize=8, loc="left")
    ax.text(3.55, 12, "troca", fontsize=6.5, color="#555555")
axs[0].set_ylim(-30, 15)
axs[0].set_ylabel("Diferença no número de equipes\nde Saúde da Família (%)")
fig.supxlabel("Meses em relação ao início do novo gestor", fontsize=7.5, y=-0.06)
axs[0].yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: f"{v:.0f}".replace("-", "−")))
out = os.path.join(BASE, "04. Figuras", "Figura A2-1 - equipes em torno das trocas.png"); fig.savefig(out)
print(b[["regressor", "coef", "ep", "p_wcr"]].round(3).to_string(index=False))
