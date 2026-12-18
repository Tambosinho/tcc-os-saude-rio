# Figura 4 da Versão 7.0 (mecanismo). Base: _scripts_v50/figura2_v50.py. Única mudança: a caixa "Mesmo empregador",
# com a comparação refeita com o empregador do mês anterior à data da troca (03. Dados/20. Revisao 7.0 - Bloco 6, r24).
import sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from matplotlib.lines import Line2D
OUT = sys.argv[1]
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif"], "font.size": 9})
cm = 1/2.54
fig, ax = plt.subplots(figsize=(16*cm, 11.6*cm)); ax.set_xlim(0, 171); ax.set_ylim(-2, 100); ax.axis("off")
W, H = 40, 17
def box(cx, cy, nome, l1, l2, escuro=False, claro=False, tracejado=False):
    fc = "#1F3B5C" if escuro else ("#EDEDED" if claro else "#FFFFFF")
    tc = "#FFFFFF" if escuro else "#000000"
    ax.add_patch(Rectangle((cx-W/2, cy-H/2), W, H, facecolor=fc, edgecolor="#1F3B5C", lw=0.9,
                           linestyle=(0, (4, 2)) if tracejado else "solid"))
    ax.text(cx, cy+3.6, nome, ha="center", va="center", fontsize=9.0, fontweight="bold", color=tc)
    ax.text(cx, cy-0.6, l1, ha="center", va="center", fontsize=8.3, color=tc)
    ax.text(cx, cy-4.4, l2, ha="center", va="center", fontsize=8.3, color=tc)
def seta(x0, y0, x1, y1, tr=False):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color="#404040", lw=0.9, shrinkA=0, shrinkB=0,
                                linestyle=(0, (4, 2.5)) if tr else "solid"))
c1, c2, c3, c4 = 21, 64, 107, 150; rA, rB, rC = 88, 55, 22
box(c1, rA, "Troca de entidade", "a nova entidade assume", "o contrato da AP")
ax.add_patch(Polygon([(c2-19, rA), (c2, rA+12), (c2+19, rA), (c2, rA-12)], closed=True, facecolor="#FFFFFF", edgecolor="#1F3B5C", lw=0.9))
ax.text(c2, rA+1.6, "Muda o", ha="center", va="center", fontsize=9.2, fontweight="bold"); ax.text(c2, rA-2.6, "empregador?", ha="center", va="center", fontsize=9.2, fontweight="bold")
box(c3, rA, "Rescisão coletiva", "no mês da troca, vista", "em registros agregados", escuro=True)
box(c4, rA, "", "", "")
ax.text(c4, rA+4.6, "Novo empregador", ha="center", va="center", fontsize=9.0, fontweight="bold")
ax.text(c4, rA+0.9, "77% de quem fica na", ha="center", va="center", fontsize=8.1)
ax.text(c4, rA-2.6, "unidade; compatível", ha="center", va="center", fontsize=8.1)
ax.text(c4, rA-6.1, "com recontratação", ha="center", va="center", fontsize=8.1)
box(c4, rB, "Nova decisão", "cada um decide se fica,", "todos ao mesmo tempo", tracejado=True)
box(c3, rB, "Saída maior", "+4,9 p.p. ao mês", "nos meses 0 a +2")
box(c1, rB, "Mesmo empregador", "excesso de 2,4 contra", "13,2 p.p. (12 unidades)", claro=True)
box(c2, rC, "Fica na ESF", "cerca de metade,", "em outra unidade")
box(c4, rC, "Deixa a ESF", "cerca de metade,", "fora da ESF")
seta(c1+W/2, rA, c2-19, rA); seta(c2+19, rA, c3-W/2, rA); seta(c3+W/2, rA, c4-W/2, rA, tr=True)
seta(c4, rA-H/2, c4, rB+H/2, tr=True); seta(c4-W/2, rB, c3+W/2, rB, tr=True)
ax.plot([c2, c2, c1+W/2+1], [rA-12, rB, rB], color="#404040", lw=0.9); seta(c1+W/2+1.5, rB, c1+W/2, rB)
ax.plot([c3, c3], [rB-H/2, rB-H/2-10], color="#404040", lw=0.9); ax.plot([c2, c4], [rB-H/2-10]*2, color="#404040", lw=0.9)
seta(c2, rB-H/2-10, c2, rC+H/2); seta(c4, rB-H/2-10, c4, rC+H/2)
ax.text(c2+12, rA+5.5, "sim", ha="left", fontsize=9, style="italic"); ax.text(c2+1.5, (rA+rB)/2-2, "não", fontsize=9, style="italic")
leg = [Line2D([0], [0], color="#404040", lw=0.9), Line2D([0], [0], color="#404040", lw=0.9, linestyle=(0, (4, 2.5)))]
ax.legend(leg, ["associação observada nos dados", "canal plausível, não acompanhado por pessoa"],
          loc="lower center", bbox_to_anchor=(0.5, -0.02), ncol=2, frameon=False, fontsize=8.3, handlelength=3)
fig.savefig(f"{OUT}/figura4_mecanismo_v70.png", dpi=300, bbox_inches="tight", pad_inches=0.05); plt.close(fig)
print("figura 4 ok")
