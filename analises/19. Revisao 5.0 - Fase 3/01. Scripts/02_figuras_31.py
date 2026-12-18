import os, numpy as np, pandas as pd
from estilo_fig import *
B = os.path.expanduser("~/mnt/TCC/03. Dados/19. Revisao 5.0 - Fase 3"); R = pd.read_csv(f"{B}/02. Resultados/F3_31_trocas.csv", encoding="utf-8-sig")
FIG = f"{B}/03. Figuras"
MK = {"organizada": ("o", AZUL, "Organizada"), "desorganizada": ("s", "white", "Desorganizada"), "indeterminada": ("^", CLARO, "Indeterminada")}
# F3_31a antecedencia por troca
d = R.dropna(subset=["antecedencia_dias"]).sort_values("antecedencia_dias", ascending=True).reset_index(drop=True)
fig, ax = plt.subplots(figsize=(15 * CM, 9.5 * CM))
for i, r in d.iterrows():
    m, c, _ = MK[r.modalidade]; ax.hlines(i, 0, r.antecedencia_dias, color=CLARO, lw=1)
    ax.plot(r.antecedencia_dias, i, m, ms=6, mfc=c, mec=AZUL, mew=1.1)
    ax.text(r.antecedencia_dias + 2.5, i, f"{int(r.antecedencia_dias)}" + ("*" if r.troca == "5.1/2021" else ""), va="center", fontsize=8)
ax.set_yticks(range(len(d))); ax.set_yticklabels(d.troca)
ax.axvline(30, color=CINZA, ls="--", lw=.8); ax.text(30.8, 2.6, "30 dias\n(aviso prévio\nmínimo, CLT)", fontsize=7.5, color=CINZA, va="top")
ax.axvline(60, color=CINZA, ls=":", lw=.8); ax.text(60.8, len(d) - 1.6, "60 dias (transição prevista\nno edital de SP, 2025)", fontsize=7.5, color=CINZA, va="top")
ax.set_xlim(0, 125); ax.set_xlabel("Dias entre o ato que define a nova gestora e o início da operação")
for k in ["organizada", "desorganizada"]:
    m, c, l = MK[k]; ax.plot([], [], m, mfc=c, mec=AZUL, label=l)
ax.legend(loc="lower right", title="Classificação documental", title_fontsize=8, fontsize=8)
salvar(fig, f"{FIG}/F3_31a_antecedencia_por_troca")
# F3_31b antecedencia x excesso de saida
fig, ax = plt.subplots(figsize=(15 * CM, 9 * CM)); ax.grid(axis="y")
for _, r in d.iterrows():
    m, c, _ = MK[r.modalidade]; ax.plot(r.antecedencia_dias, r.O1_excesso_y1, m, ms=6.5, mfc=c, mec=AZUL, mew=1.1, zorder=3)
    dx, ha = (3, "left") if r.antecedencia_dias < 100 else (-3, "right")
    dy = {"1.0/2019": .6, "2.1/2021": -.95}.get(r.troca, .35); ax.text(r.antecedencia_dias + dx, r.O1_excesso_y1 + dy, r.troca, fontsize=7, color=CINZA, ha=ha)
ax.axhline(0, color=CINZA, lw=.8)
ax.set_xlim(0, 125); ax.set_ylim(-3, 13)
ax.set_xlabel("Antecedência (dias)"); ax.set_ylabel("Excesso de saída nos meses 0 a +2\n(p.p. por mês, sobre a base da AP)")
for k in ["organizada", "desorganizada"]:
    m, c, l = MK[k]; ax.plot([], [], m, mfc=c, mec=AZUL, label=l)
ax.legend(loc="upper right", fontsize=8)
salvar(fig, f"{FIG}/F3_31b_antecedencia_x_excesso")
# F3_31c desfechos por grupo de antecedencia (medianas, com pontos individuais)
d["grupo"] = np.where(d.antecedencia_dias >= 30, "30 dias ou mais", "Menos de 30 dias")
O = [("O1_excesso_y1", "Excesso de saída\n(p.p./mês)", 1), ("O2_excesso_z1", "Excesso de equipes que\nperdem o médico (p.p./mês)", 1),
     ("O3_vac3m", "Perdas de médico com\n3 meses ou mais de vaga (%)", 100), ("O4_D", "Saíram da ESF do\nmunicípio em k+3 (%)", 100)]
fig, axs = plt.subplots(1, 4, figsize=(16 * CM, 6.5 * CM))
rng = np.random.default_rng(1)
for ax, (col, lab, f) in zip(axs, O):
    for j, g in enumerate(["Menos de 30 dias", "30 dias ou mais"]):
        v = d[d.grupo == g][col].values * f; med = np.median(v)
        ax.bar(j, med, width=.55, color=AZUL if j == 0 else CINZA, zorder=2)
        ax.plot(j + rng.uniform(-.12, .12, len(v)), v, "o", ms=3, mfc="white", mec=TEXTO, mew=.6, zorder=3)
    ax.axhline(0, color=CINZA, lw=.6); ax.set_xticks([0, 1]); ax.set_xticklabels(["< 30", "≥ 30"]); ax.set_title(lab, fontsize=7.5, loc="left")
    ax.set_xlabel("dias", fontsize=7.5); eixo_br(ax)
fig.tight_layout(w_pad=1.2)
salvar(fig, f"{FIG}/F3_31c_desfechos_por_antecedencia")
print("ok")
