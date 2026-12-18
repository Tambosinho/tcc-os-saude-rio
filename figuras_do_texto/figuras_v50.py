"""Gráficos da Versão 5.0 no estilo das figuras da 4.0 (serifa Times New Roman/Liberation Serif, azul #1F3B5C, cinzas)."""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
U = "/mnt/user-data/uploads/TCC/03. Dados"; OUT = os.path.expanduser("~/v50/fig")
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif"], "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300, "savefig.bbox": "tight"})
AZ, CZ, CL, CM = "#1F3B5C", "#808A96", "#D0D0D0", 1 / 2.54
br = lambda x, d=1: (f"{x:.{d}f}").replace(".", ",").replace("-", "−")
fmt = FuncFormatter(lambda x, _: br(x, 0 if abs(x - round(x)) < 1e-9 else 1))
# Gráfico 1: estudo de evento no painel principal (CNES-PF, mesma base da estimativa principal)
e = pd.read_csv(f"{U}/17. Revisao 5.0 - Fase 1/02. Resultados/F1_13_event_study_k-12_k+12.csv", encoding="utf-8-sig")
fig, ax = plt.subplots(figsize=(16 * CM, 7 * CM))
ax.axvspan(-0.5, 2.5, color="#E3E3E3", zorder=0); ax.axhline(0, color="black", lw=0.7)
ax.errorbar(e.k, e.coef, yerr=1.96 * e.ep, fmt="o", ms=3.5, color=AZ, ecolor=CZ, elinewidth=1, capsize=1.5)
ax.set_xticks(range(-12, 13, 2)); ax.set_xticklabels([br(k, 0) for k in range(-12, 13, 2)])
ax.yaxis.set_major_formatter(fmt); ax.set_xlabel("Meses em relação à troca (0 = mês da troca; saída datada no primeiro mês de ausência)")
ax.set_ylabel("Diferença na saída mensal (p.p.)")
fig.savefig(f"{OUT}/grafico1_v50.png"); plt.close(fig)
# Gráfico 2: saída em três meses nos meses sem evento, prorrogações e trocas
Q = pd.read_csv(f"{U}/19. Revisao 5.0 - Fase 3/02. Resultados/F3_34_trimestres.csv", encoding="utf-8-sig")
G = [("base", "Meses sem evento"), ("prorrogacao", "Prorrogações\n(2023–2026)"), ("troca", "Trocas\n(2019–2022)")]
P = [("y1_3m", "Saída de médicos e enfermeiros da AP\nem três meses (% da equipe)"), ("z1_3m", "Equipes que perdem todos os médicos\nem três meses (% das equipes)")]
fig, axs = plt.subplots(1, 2, figsize=(16 * CM, 7.2 * CM)); rng = np.random.default_rng(3)
for ax, (v, lab) in zip(axs, P):
    b = Q[Q.grupo == "base"][v]; p90 = b.quantile(.9)
    ax.axhline(p90, color=CZ, ls="--", lw=.8); ax.text(1.0, p90 + .8, f"P90 dos meses sem evento: {br(p90)}%", fontsize=7.5, color="#505050", ha="center", va="bottom")
    for j, (g, _) in enumerate(G):
        y = Q[Q.grupo == g][v].dropna().values; x = j + rng.uniform(-.17, .17, len(y))
        ax.plot(x, y, "o", ms=3 if g == "base" else 4, mfc={"base": CL, "prorrogacao": "white", "troca": AZ}[g], mec=CZ if g == "base" else AZ, mew=.7, zorder=3)
        m = np.median(y); ax.hlines(m, j - .3, j + .3, color="black", lw=1.5, zorder=4); ax.text(j + .32, m, br(m), fontsize=8, va="center")
    ax.set_xticks(range(3)); ax.set_xticklabels([l for _, l in G], fontsize=8.5); ax.set_xlim(-.5, 2.6); ax.set_ylim(0, None)
    ax.set_title(lab, fontsize=9, loc="left"); ax.yaxis.set_major_formatter(fmt)
fig.tight_layout(w_pad=2); fig.savefig(f"{OUT}/grafico2_v50.png"); plt.close(fig)
# Gráfico 4: situação em k+3 de quem estava na AP em k-1
E = pd.read_csv(f"{U}/18. Revisao 5.0 - Fase 2/02. Resultados/F2_23_trajetoria_por_evento.csv", encoding="utf-8-sig"); E = E[E.h.astype(str) == "3"]
B = pd.read_csv(f"{U}/18. Revisao 5.0 - Fase 2/02. Resultados/F2_23_janelas_base.csv", encoding="utf-8-sig")
cats = [("B", "Mesma unidade, mesmo empregador", CL, None), ("A", "Mesma unidade, novo empregador", AZ, None),
        ("C", "Outra unidade da ESF do município", "#7FA3C6", None), ("D", "Fora da ESF do município", "white", "///"),
        ("IND", "Empregador não identificado", "#F2F2F2", "...")]
grupos = [("Meses sem evento\n(66 janelas)", B), ("Prorrogações (9)", E[E.tipo == "prorrogacao"]), ("Trocas (20)", E[E.tipo == "troca"])]
fig, ax = plt.subplots(figsize=(16 * CM, 6.3 * CM))
for i, (nome, g) in enumerate(grupos):
    left = 0
    for c, lab, cor, h in cats:
        w = 100 * g[c].mean()
        ax.barh(i, w, left=left, color=cor, edgecolor="#404040", lw=.6, height=.6, hatch=h, label=lab if i == 0 else None)
        if w >= 4.5:
            ax.text(left + w / 2, i, br(w, 0), ha="center", va="center", fontsize=8.5, color="white" if c == "A" else "black",
                    bbox=dict(facecolor="white", edgecolor="none", pad=.6) if c == "D" else None)
        left += w
ax.set_yticks(range(3)); ax.set_yticklabels([n for n, _ in grupos]); ax.invert_yaxis(); ax.set_xlim(0, 100)
ax.set_xlabel("Médicos e enfermeiros da ESF presentes na AP em k−1, segundo a situação em k+3 (%)"); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
ax.legend(loc="upper center", bbox_to_anchor=(.45, -.3), ncol=3, frameon=False, fontsize=8)
fig.savefig(f"{OUT}/grafico4_v50.png"); plt.close(fig)
print({n: {c: round(100 * g[c].mean(), 1) for c, *_ in cats} for n, g in grupos})
