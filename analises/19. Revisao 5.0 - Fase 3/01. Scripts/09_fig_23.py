"""Figura da conclusao do item 2.3 (Fase 2): situacao em k+3 de quem estava na AP em k-1. Dados: F2_23_trajetoria_por_evento.csv e F2_23_janelas_base.csv."""
import os, numpy as np, pandas as pd
from estilo_fig import *
D = os.path.expanduser("~/mnt/TCC/03. Dados"); F2 = f"{D}/18. Revisao 5.0 - Fase 2/02. Resultados"; FIG = f"{D}/19. Revisao 5.0 - Fase 3/03. Figuras"
E = pd.read_csv(f"{F2}/F2_23_trajetoria_por_evento.csv", encoding="utf-8-sig"); E = E[E.h.astype(str) == "3"]
B = pd.read_csv(f"{F2}/F2_23_janelas_base.csv", encoding="utf-8-sig")
cats = [("B", "Mesma unidade, mesmo empregador", "#c9c9c9"), ("A", "Mesma unidade, novo empregador", AZUL), ("C", "Outra unidade do município", "#8fa3bf"), ("D", "Saiu da ESF do município", "#5a5a5a"), ("IND", "Empregador não identificado", "white")]
grupos = [("Meses sem evento (66 janelas)", B), ("Prorrogações (9)", E[E.tipo == "prorrogacao"]), ("Trocas (20)", E[E.tipo == "troca"])]
fig, ax = plt.subplots(figsize=(16 * CM, 6 * CM))
for i, (nome, g) in enumerate(grupos):
    m = {c: g[c].mean() for c, _, _ in cats}; tot = 1.0; left = 0
    for c, lab, cor in cats:
        w = 100 * m[c] / tot; ax.barh(i, w, left=left, color=cor, edgecolor=CINZA if c == "IND" else "white", height=.62, label=lab if i == 0 else None)
        if w >= 4: ax.text(left + w / 2, i, br(w, 0) + "%", ha="center", va="center", fontsize=7.5, color="white" if c in ("A", "D") else TEXTO)
        left += w
ax.set_yticks(range(3)); ax.set_yticklabels([n for n, _ in grupos], fontsize=8); ax.invert_yaxis(); ax.set_xlim(0, 100); ax.set_xlabel("% dos médicos e enfermeiros da ESF presentes na AP em k−1 (situação em k+3)")
for s in ["left"]: ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0); eixo_br(ax, "x")
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.32), ncol=3, fontsize=7.5)
salvar(fig, f"{FIG}/F2_23a_trajetoria_k3")
print({n: {c: round(100 * g[c].mean() , 1) for c, _, _ in cats} for n, g in grupos})
