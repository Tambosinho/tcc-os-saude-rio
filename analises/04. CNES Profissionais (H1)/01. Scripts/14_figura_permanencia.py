"""Etapa 4.5: Figura da permanencia na unidade (medida principal, sem residentes), por AP, medicos e enfermeiros,
com as trocas de gestor marcadas. Estilo das figuras do TCC (serifada, paleta FGV, sem titulo na imagem, 16 cm, 300 dpi)."""
import os
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from comum import *

FGV = dict(escuro="#003A79", claro="#008BC9", laranja="#E29200", c40="#AFAEB4")
mpl.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .6,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight"})
r = pd.read_csv(os.path.join(RES, "4.3_permanencia_ap_transicao.csv"), dtype={"AP": str})
r = r[r.variante.str.startswith("principal")]
tro = trocas_variante("base")
aps = ["1.0", "2.1", "2.2", "3.1", "3.2", "3.3", "4.0", "5.1", "5.2", "5.3"]
fig, axs = plt.subplots(2, 5, figsize=(16 / 2.54, 7.6 / 2.54), sharex=True, sharey=True, gridspec_kw=dict(hspace=.35, wspace=.12))
for ax, ap in zip(axs.flat, aps):
    ax.axvspan(2017, 2020, color="#ECECEC", lw=0, zorder=0)
    for a in tro.get(ap, []):
        ax.axvline(a, color=FGV["laranja"], lw=.9, zorder=1)
    for cat, cor in [("medico", FGV["escuro"]), ("enfermeiro", FGV["claro"])]:
        s = r[(r.AP == ap) & (r.categoria == cat) & (r.vinculos_t >= 15)].sort_values("para")
        ax.plot(s.para, s.perm_unidade, color=cor, lw=1.1, zorder=3)
    ax.set_title(f"AP {ap}", fontsize=8, pad=2)
    ax.set_ylim(0, 100); ax.set_xlim(2010.5, 2025.5); ax.set_xticks([2012, 2016, 2020, 2024])
    ax.set_yticks([0, 25, 50, 75, 100]); ax.grid(axis="y", color="#E5E5E5", lw=.4); ax.set_axisbelow(True)
for ax in axs[:, 0]: ax.set_ylabel("Permanência (%)", fontsize=7.5)
fig.supxlabel("Ano de chegada da transição (dezembro do ano anterior → dezembro do ano)", fontsize=7.5, y=0.0)
hs = [Line2D([], [], color=FGV["escuro"], lw=1.2, label="Médicos"), Line2D([], [], color=FGV["claro"], lw=1.2, label="Enfermeiros"),
      Line2D([], [], color=FGV["laranja"], lw=.9, label="Ano de troca de gestor"), Patch(fc="#ECECEC", label="Crise (2017–2020)")]
fig.legend(handles=hs, loc="lower center", bbox_to_anchor=(.5, -.11), ncol=4, fontsize=7.5)
out = os.path.join(BASE, "06. Figuras (H1)", "Figura H1-1 - permanencia na unidade por AP.png")
fig.savefig(out); print("ok", out)
