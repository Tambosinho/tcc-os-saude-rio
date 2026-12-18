"""A1.5: Figura A1-1 - ICSAP em torno das trocas de gestor (event study mensal).
(a) janela principal de 12 meses, em trimestres (E1); (b) janela de 24 meses, em semestres (E4).
Pontos = coeficientes (diferenca em relacao aos AP-meses fora das janelas, ICSAP por 10 mil hab./ano);
barras = IC de 95% com EP agrupado por AP e t(9). Estilo das figuras do TCC."""
import os
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FGV = dict(escuro="#003A79", laranja="#E29200", c40="#AFAEB4")
mpl.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .6,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "savefig.dpi": 300, "savefig.bbox": "tight"})
r = pd.read_csv(os.path.join(BASE, "02. Resultados", "A1.3_event_study_mensal.csv"))
r = r[r.desfecho.str.startswith("ICSAP (/10")]
paineis = [("E1 trimestres", ["−12 a\n−10", "−9 a\n−7", "−6 a\n−4", "−3 a\n−1", "0 a 2", "3 a 5", "6 a 8", "9 a 11"],
            "(a) 12 meses, por trimestre"),
           ("E4 janela 24 meses (semestres)", ["−24 a\n−19", "−18 a\n−13", "−12 a\n−7", "−6 a\n−1", "0 a 5", "6 a 11", "12 a 17", "18 a 23"],
            "(b) 24 meses, por semestre")]
fig, axs = plt.subplots(1, 2, figsize=(16 / 2.54, 6.2 / 2.54), sharey=True, gridspec_kw=dict(wspace=.08))
for ax, (mod, rot, tit) in zip(axs, paineis):
    e = r[r.modelo == mod].reset_index(drop=True); x = range(len(e))
    ax.axhline(0, color=FGV["c40"], lw=.7, zorder=0); ax.axvline(3.5, color=FGV["c40"], lw=.6, ls=":", zorder=0)
    ax.errorbar(x, e.coef, yerr=2.262 * e.ep, fmt="none", ecolor=FGV["c40"], elinewidth=1.1, capsize=2, zorder=1)
    ax.scatter(x, e.coef, c=[FGV["escuro"]] * 4 + [FGV["laranja"]] * 4, s=18, zorder=2)
    ax.set_xticks(list(x)); ax.set_xticklabels(rot, fontsize=6.3)
    ax.set_title(tit, fontsize=8, loc="left"); ax.text(3.55, 13.2, "troca", fontsize=6.5, color="#555555")
axs[0].set_ylabel("Diferença na ICSAP\n(internações por 10 mil hab./ano)")
axs[0].set_ylim(-3, 14)
fig.supxlabel("Meses em relação ao início do novo gestor", fontsize=7.5, y=-0.06)
axs[0].yaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: f"{v:.0f}".replace("-", "−")))
out = os.path.join(BASE, "04. Figuras", "Figura A1-1 - ICSAP em torno das trocas.png")
fig.savefig(out); print(out)
