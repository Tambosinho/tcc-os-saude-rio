"""Figuras 1 a 4 do TCC em estilo acadêmico, com a paleta institucional da FGV.
Sem título dentro da imagem (o título fica na legenda ABNT do documento), eixos com nome e unidade,
legenda explicando as marcações, fonte serifada igual à do texto. PNG 300 dpi, 16 cm de largura."""
import json, re, os
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap

AQUI = os.path.dirname(os.path.abspath(__file__))
def caminho(nome):  # funciona tanto na pasta de trabalho quanto na pasta entregue
    for p in (os.path.join(AQUI, nome), os.path.join(AQUI, "..", nome)):
        if os.path.exists(p): return p
    raise FileNotFoundError(nome)

FGV = dict(marinho="#002D4D", escuro="#003A79", medio="#0C63AA", claro="#008BC9", celeste="#73BFE8",
           c80="#5C5B5F", c60="#88868B", c40="#AFAEB4", c20="#D7D9DD", laranja="#E29200",
           turquesa="#3BAE96", roxo="#9C64A2")
COR = {"spdm": FGV["escuro"], "viva": FGV["claro"], "iabas": FGV["laranja"],
       "gnosis": FGV["turquesa"], "igedes": FGV["roxo"], "outra": FGV["c40"], "rio": "#9B0A51"}
NOME = {"spdm": "SPDM", "viva": "Viva Rio / Viva Comunidade", "iabas": "IABAS",
        "gnosis": "Instituto Gnosis", "igedes": "IDEIAS / IGEDES", "outra": "Outras OS", "rio": "RioSaúde (empresa pública)"}
W_IN = 16 / 2.54
TINTA = "#222222"
FAIXA = "#ECECEC"

mpl.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
    "font.size": 9, "text.color": TINTA, "axes.labelcolor": TINTA, "axes.edgecolor": "#555555",
    "axes.linewidth": .6, "axes.spines.top": False, "axes.spines.right": False,
    "xtick.color": TINTA, "ytick.color": TINTA, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "xtick.major.size": 3, "ytick.major.size": 3, "xtick.major.width": .6, "ytick.major.width": .6,
    "axes.labelsize": 8.5, "legend.fontsize": 8, "legend.frameon": False, "savefig.dpi": 300,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.04, "text.parse_math": False,
    "hatch.color": "white", "hatch.linewidth": .7})

def br(x, nd=0):
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")
fmt_br = mpl.ticker.FuncFormatter(lambda v, p: br(v, 1 if abs(v - round(v)) > 1e-9 else 0))

# ------------------------------------------------------------------ Figura 1
def fig1():
    src = open(caminho("dados_fig1.py") if os.path.exists(os.path.join(AQUI, "dados_fig1.py")) else caminho("fig1.py")).read()
    segs = re.search(r'segs = """(.*?)"""', src, re.S).group(1).splitlines()
    aps = ["1.0", "2.1", "2.2", "3.1", "3.2", "3.3", "4.0", "5.1", "5.2", "5.3"]
    duvida = set()
    fig, ax = plt.subplots(figsize=(W_IN, 3.7))
    ax.set_xlim(2006, 2027); ax.set_ylim(len(aps) - .4, -1.0)
    ax.add_patch(Rectangle((2017, -1.0), 4, len(aps) + .6, color=FAIXA, zorder=0, lw=0))
    for xv in (2009, 2012, 2017, 2021):
        ax.axvline(xv, color="#999999", lw=.5, ls=(0, (3, 2)), zorder=0)
    for nome, a, b in [("Entrada", 2009, 2012), ("Consolidação", 2012, 2017),
                       ("Crise", 2017, 2021), ("Recomposição", 2021, 2027)]:
        ax.text((a + b) / 2, -.68, nome, ha="center", va="center", fontsize=8, style="italic")
    h = .62
    for l in segs:
        ap, os_, g, a, b, rot = l.split("|"); a, b = int(a), int(b); y = aps.index(ap)
        if g == "ad":
            ax.add_patch(Rectangle((a + .05, y - h / 2), b - a - .1, h, fc="white", ec="#888888", lw=.5,
                                   ls=(0, (2, 1.5)), zorder=2))
            continue
        ax.add_patch(Rectangle((a + .05, y - h / 2), b - a - .1, h, fc=COR[g], ec="none", zorder=2,
                               hatch="//////" if (ap, a) in duvida or g == "rio" else None))
    ax.set_yticks(range(len(aps))); ax.set_yticklabels([f"AP {a}" for a in aps])
    ax.set_xticks(range(2006, 2027, 2)); ax.set_xlabel("Ano")
    ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
    hs = [Patch(fc=COR[k], ec="none", label=NOME[k], hatch="//////" if k == "rio" else None)
          for k in ["spdm", "viva", "iabas", "gnosis", "igedes", "outra", "rio"]]
    hs += [Patch(fc="white", ec="#888888", ls=(0, (2, 1.5)), lw=.5, label="Administração direta")]
    ax.legend(handles=hs, loc="upper center", bbox_to_anchor=(.5, -.16), ncol=4, handlelength=1.3,
              handleheight=.9, columnspacing=1.3)
    fig.savefig(os.path.join(AQUI, "fig1.png"))

# ------------------------------------------------------------------ Figura 2
def fig2():
    rows = json.load(open(caminho("rows_v2.json")))
    mp = {"SPDM": "spdm", "Viva Rio": "viva", "IABAS": "iabas", "Gnosis": "gnosis", "IGEDES": "igedes",
          "Outras": "outra", "RioSaúde": "rio"}
    NOME2 = dict(NOME, outra="Outras OS (FIOTEC, Fibra, CEP 28/CEPP, IPCEP)")
    ordem = ["spdm", "viva", "iabas", "gnosis", "igedes", "outra", "rio"]
    anos = sorted({r[0] for r in rows})
    val = {(y, mp[o]): v / 1000 for y, o, v in rows}
    fig, ax = plt.subplots(figsize=(W_IN, 3.3))
    ax.add_patch(Rectangle((2016.55, 0), 3.9, 3.6, color=FAIXA, lw=0, zorder=0))
    base = np.zeros(len(anos))
    for k in ordem:
        hs = np.array([val.get((y, k), 0) for y in anos])
        ax.bar(anos, hs, bottom=base, width=.62, color=COR[k], ec="white", lw=.4, label=NOME2[k], zorder=2,
               hatch="////" if k == "rio" else None)
        base += hs
    for y, t in zip(anos, base):
        ax.text(y, t + .04, br(t, 2), ha="center", va="bottom", fontsize=7)
    ax.set_xlim(2011.4, 2025.6); ax.set_ylim(0, 3.6); ax.set_xticks(anos)
    ax.tick_params(axis="x", labelsize=7.5)
    ax.set_ylabel("R$ bilhões de 2025 (IPCA)"); ax.set_xlabel("Ano")
    ax.yaxis.set_major_formatter(fmt_br)
    ax.grid(axis="y", color="#DDDDDD", lw=.5); ax.set_axisbelow(True)
    hs, ls = ax.get_legend_handles_labels()
    hs.append(Patch(fc=FAIXA, ec="none")); ls.append("Crise (2017–2020)")
    ax.legend(hs, ls, loc="upper center", bbox_to_anchor=(.5, -.2), ncol=3, handlelength=1.3,
              handleheight=.9, columnspacing=1.3)
    fig.savefig(os.path.join(AQUI, "fig2.png"))

# ------------------------------------------------------------------ Figura 3
def fig3():
    d = json.load(open(caminho("dados34.json")))
    aps = ["1.0", "2.1", "2.2", "3.1", "3.2", "3.3", "4.0", "5.1", "5.2", "5.3"]
    anos = list(range(2008, 2026))
    cob = {(r["ap"], r["ano"]): r["cob"] for r in d["cob"]}
    trocas = {(r["ap"], r["ano"]) for r in d["trocas"]}
    entrada = {(r["ap"], r["ano"]) for r in d["entrada"]}
    cmap = LinearSegmentedColormap.from_list("seq", ["#F2F7FB", FGV["celeste"], FGV["claro"], FGV["medio"], FGV["escuro"]])
    fig = plt.figure(figsize=(W_IN, 3.75))
    ax = fig.add_axes([0.08, 0.2, 0.80, 0.78])
    ax.set_xlim(-.5, len(anos) - .5); ax.set_ylim(len(aps) - .5, -.5)
    for i, ap in enumerate(aps):
        for j, a in enumerate(anos):
            v = cob[(ap, a)]
            ax.add_patch(Rectangle((j - .5, i - .5), 1, 1, fc=cmap(min(v, 100) / 100), ec="white", lw=.8))
            ax.text(j, i + .03, str(v), ha="center", va="center", fontsize=6.4,
                    color="white" if v >= 50 else TINTA)
            if (ap, a) in trocas:
                ax.add_patch(Rectangle((j - .43, i - .43), .86, .86, fc="none", ec=FGV["laranja"], lw=1.2, zorder=4))
            if (ap, a) in entrada:
                ax.add_patch(plt.Polygon([(j - .48, i - .48), (j - .14, i - .48), (j - .48, i - .14)],
                                         fc="#111111", ec="none", zorder=5))
    ax.set_yticks(range(len(aps))); ax.set_yticklabels([f"AP {a}" for a in aps])
    ax.set_xticks(range(len(anos))); ax.set_xticklabels([str(a) for a in anos], rotation=90)
    ax.set_xlabel("Ano")
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0)
    cax = fig.add_axes([0.905, 0.2, 0.018, 0.78])
    cb = mpl.colorbar.ColorbarBase(cax, cmap=cmap, norm=mpl.colors.Normalize(0, 100))
    cb.set_ticks([0, 25, 50, 75, 100]); cb.set_ticklabels(["0", "25", "50", "75", "≥ 100"])
    cb.set_label("Cobertura potencial (%)", fontsize=8); cb.outline.set_visible(False)
    cax.tick_params(labelsize=7.5, length=2)
    hs = [Patch(fc="white", ec=FGV["laranja"], lw=1.2, label="Ano de troca de gestor"),
          Line2D([], [], marker=(3, 0, 45), ls="", ms=6, mfc="#111111", mec="none", label="Entrada da primeira OS")]
    fig.legend(handles=hs, loc="lower center", bbox_to_anchor=(.48, 0.0), ncol=2, handlelength=1.2, columnspacing=2)
    fig.savefig(os.path.join(AQUI, "fig3.png"))

# ------------------------------------------------------------------ Figura 4
def fig4():
    d = json.load(open(caminho("dados34.json")))
    aps = ["1.0", "2.1", "2.2", "3.1", "3.2", "3.3", "4.0", "5.1", "5.2", "5.3"]
    fig, axs = plt.subplots(1, 2, figsize=(W_IN, 3.0), gridspec_kw=dict(wspace=.28))
    painel = [(d["pn"], "(a) Gestantes com 7 ou mais consultas\nde pré-natal", "% dos nascidos vivos", (50, 100)),
              (d["ic"], "(b) Internações por condições sensíveis\nà atenção primária (ICSAP)", "% das internações de residentes", (6, 20))]
    for ax, (serie, tit, ylab, ylim) in zip(axs, painel):
        anos = sorted({r["ano"] for r in serie})
        ax.axvspan(2017, 2020, color=FAIXA, lw=0, zorder=0)
        for ap in aps:
            pts = sorted((r["ano"], r["v"]) for r in serie if r["s"] == ap)
            ax.plot(*zip(*pts), color=FGV["c40"], lw=.7, zorder=2)
        mun = sorted((r["ano"], r["v"]) for r in serie if r["s"] == "Município")
        ax.plot(*zip(*mun), color=FGV["escuro"], lw=1.8, zorder=3)
        ax.set_xlim(anos[0] - .5, anos[-1] + .5); ax.set_ylim(*ylim)
        ax.set_xticks([a for a in range(anos[0], anos[-1] + 1) if (a - anos[0]) % 4 == 0] + ([anos[-1]] if (anos[-1] - anos[0]) % 4 else []))
        ax.set_title(tit, fontsize=8.5, loc="left")
        ax.set_ylabel(ylab); ax.set_xlabel("Ano")
        ax.yaxis.set_major_formatter(fmt_br)
    hs = [Line2D([], [], color=FGV["escuro"], lw=1.8, label="Município"),
          Line2D([], [], color=FGV["c40"], lw=.8, label="Áreas de Planejamento (uma linha por AP)"),
          Patch(fc=FAIXA, ec="none", label="Crise (2017–2020)")]
    fig.legend(handles=hs, loc="upper center", bbox_to_anchor=(.5, -.02), ncol=3, handlelength=1.8, columnspacing=1.6)
    fig.savefig(os.path.join(AQUI, "fig4.png"))

if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4()
