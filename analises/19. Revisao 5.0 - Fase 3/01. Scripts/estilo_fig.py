"""Estilo unico das figuras do TCC: sem titulo na imagem, fonte Arial (Liberation Sans, metricamente igual), 9 pt,
largura <= 16 cm, 300 dpi + SVG, legivel em preto e branco (azul-escuro, cinzas e formas de marcador distintas)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
AZUL, CINZA, CLARO, TEXTO, GRADE = "#1f3b63", "#7f7f7f", "#c9c9c9", "#222222", "#e3e3e3"
CM = 1 / 2.54
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"], "font.size": 9,
    "axes.edgecolor": CINZA, "axes.labelcolor": TEXTO, "xtick.color": TEXTO, "ytick.color": TEXTO, "text.color": TEXTO,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False, "grid.color": GRADE, "grid.linewidth": .6,
    "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight", "axes.formatter.use_locale": False})
def br(x, d=0):
    s = f"{x:,.{d}f}"; return s.replace(",", "X").replace(".", ",").replace("X", ".")
def salvar(fig, caminho):
    fig.savefig(caminho + ".png"); fig.savefig(caminho + ".svg"); plt.close(fig)
from matplotlib.ticker import FuncFormatter
def eixo_br(ax, eixo="y", d=None):
    def f(x, _):
        dd = d if d is not None else (0 if abs(x - round(x)) < 1e-9 else 1)
        return br(x, dd).replace("-", "−")
    (ax.yaxis if eixo == "y" else ax.xaxis).set_major_formatter(FuncFormatter(f))
