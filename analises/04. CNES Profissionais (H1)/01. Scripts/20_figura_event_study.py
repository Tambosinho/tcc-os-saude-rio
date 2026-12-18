"""Figura H1-2: event study da permanencia na unidade em torno das trocas (etapa 5.3, especificacao com a
variacao do estoque). Pontos = coeficientes; barras = intervalo de 95% com EP agrupado por AP e t de Student
com 9 graus de liberdade (10 clusters). Mesmo estilo da Figura H1-1."""
import os
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from comum import RES, BASE
FGV = dict(escuro="#003A79", claro="#008BC9", laranja="#E29200", c40="#AFAEB4")
mpl.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .6,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight"})
e = pd.read_csv(os.path.join(RES, "5.3_event_study.csv"))
e = e[e.especificacao == "com variacao do estoque"].sort_values("k")
T9 = 2.262
fig, ax = plt.subplots(figsize=(12 / 2.54, 6.5 / 2.54))
ax.axhline(0, color=FGV["c40"], lw=.7, zorder=0)
ax.axvline(-.5, color=FGV["c40"], lw=.6, ls=":", zorder=0)
cores = [FGV["laranja"] if k == 0 else FGV["escuro"] for k in e.k]
ax.errorbar(e.k, e.coef, yerr=T9 * e.ep, fmt="none", ecolor=FGV["c40"], elinewidth=1.2, capsize=2.5, zorder=1)
ax.scatter(e.k, e.coef, c=cores, s=22, zorder=2)
for k, c, p in zip(e.k, e.coef, e.p_wcr):
    ax.annotate(f"{c:+.1f}\n(p = {p:.3f})".replace(".", ",").replace("-", "−"), (k, c), xytext=(7, 0), textcoords="offset points",
                fontsize=6.5, va="center")
ax.set_xticks(e.k)
ax.set_xticklabels(["2 anos\nantes", "1 ano\nantes", "ano da\ntroca", "1 ano\ndepois", "2 anos\ndepois"])
ax.set_ylabel("Diferença na permanência\nna unidade (p.p.)")
ax.set_xlim(-2.5, 2.9)
ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: f"{v:.0f}".replace("-", "−")))
out = os.path.join(BASE, "06. Figuras (H1)", "Figura H1-2 - event study da permanencia.png")
fig.savefig(out); print(out)
