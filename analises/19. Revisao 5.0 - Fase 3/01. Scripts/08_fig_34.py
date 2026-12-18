import os, numpy as np, pandas as pd
from estilo_fig import *
B = os.path.expanduser("~/mnt/TCC/03. Dados/19. Revisao 5.0 - Fase 3"); Q = pd.read_csv(f"{B}/02. Resultados/F3_34_trimestres.csv", encoding="utf-8-sig")
G = [("base", "Meses sem\nevento"), ("prorrogacao", "Prorrogações\n(2023–2026)"), ("troca", "Trocas\n(2019–2022)")]
P = [("y1_3m", "Saída de médicos e enfermeiros da AP\nem três meses (% da equipe)"), ("z1_3m", "Equipes que perdem o médico\nem três meses (% das equipes)")]
fig, axs = plt.subplots(1, 2, figsize=(16 * CM, 7.5 * CM)); rng = np.random.default_rng(3)
for ax, (v, lab) in zip(axs, P):
    b = Q[Q.grupo == "base"][v]; p50, p90 = b.median(), b.quantile(.9)
    ax.axhspan(0, p90, color="#eef1f5", zorder=0)
    ax.axhline(p90, color=CINZA, ls="--", lw=.8); ax.text(1.0, p90 + .8, f"P90 dos meses sem evento: {br(p90, 1)}%", fontsize=6.5, color=CINZA, va="bottom", ha="center")
    for j, (g, _) in enumerate(G):
        y = Q[Q.grupo == g][v].dropna().values; x = j + rng.uniform(-.17, .17, len(y))
        ax.plot(x, y, "o", ms=3.2 if g == "base" else 4.2, mfc=AZUL if g == "troca" else ("white" if g == "prorrogacao" else CLARO), mec=AZUL if g != "base" else CINZA, mew=.7, zorder=3, alpha=.9)
        m = np.median(y); ax.hlines(m, j - .3, j + .3, color=TEXTO, lw=1.6, zorder=4); ax.text(j + .32, m, br(m, 1), fontsize=7, va="center")
    ax.set_xticks(range(3)); ax.set_xticklabels([l for _, l in G], fontsize=7.5); ax.set_xlim(-.5, 2.6); ax.set_ylim(0, None)
    ax.set_title(lab, fontsize=8, loc="left"); eixo_br(ax)
fig.tight_layout(w_pad=2)
salvar(fig, f"{B}/03. Figuras/F3_34a_referencias_trimestrais")
