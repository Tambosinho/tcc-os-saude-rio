"""09 R2: Figura N-1b (janela 2019-2024, Brasil). Figura: efeito mes a mes da troca de empregador sobre a saida de medicos e enfermeiros da ESF (Rio e Brasil). PNG 300 dpi e PDF, 16 cm."""
import pandas as pd, matplotlib as mpl, matplotlib.pyplot as plt, os
mpl.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","Liberation Serif","DejaVu Serif"],"font.size":9,"axes.labelsize":8.5,
    "xtick.labelsize":7.5,"ytick.labelsize":7.5,"axes.spines.top":False,"axes.spines.right":False,"savefig.dpi":300,"axes.edgecolor":"#555555"})
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"
P=[("EXT_TT","(a) Uma entidade terceira substitui outra\nn = 509 unidades; 136 blocos; 93 municípios"),("EXT_SFL","(b) Entre entidades privadas sem fins lucrativos\nn = 246 unidades; 47 blocos; 34 municípios"),
   ("EXT_PT","(c) Município transfere a equipe a terceiro\nn = 2.134 unidades; 643 blocos; 449 municípios"),("EXT_TP","(d) Terceiro devolve a equipe ao município\nn = 838 unidades; 319 blocos; 209 municípios")]
fig,axs=plt.subplots(2,2,figsize=(16/2.54,11.5/2.54),sharey=False)
for ax,(a,tit) in zip(axs.flat,P):
    d=pd.read_csv(R+f"ES_{a}.csv"); j=pd.read_csv(R+f"ES_J_{a}.csv",index_col=0)
    ax.axvspan(-0.5,2.5,color="#e6e6e6",zorder=0); ax.axhline(0,color="#555555",lw=.6); ax.axvline(-0.5,color="#999999",lw=.6,ls="--")
    ax.errorbar(d.k,d.coef,yerr=[d.coef-d.ic_inf,d.ic_sup-d.coef],fmt="o",ms=2.6,color="#1a1a1a",ecolor="#7a7a7a",elinewidth=.8,capsize=0)
    J=j.loc["J"]; br=lambda v,sg=False: (f"{v:+.1f}" if sg else f"{v:.1f}").replace(".",",")
    ax.text(0.02,0.95,f"Meses 0 a +2: {br(J.coef,True)} p.p./mês\nIC 95%: {br(J.ic_inf)} a {br(J.ic_sup)}",transform=ax.transAxes,va="top",fontsize=7.2)
    ax.set_title(tit,fontsize=8.2,loc="left"); ax.set_xticks(range(-12,13,3)); ax.set_xlim(-12.8,12.8)
for ax in axs[1]: ax.set_xlabel("Meses em relação à troca de empregador (mês 0)")
for ax in axs[:,0]: ax.set_ylabel("Saída adicional da unidade (p.p./mês)")
fig.tight_layout(h_pad=1.2,w_pad=1.0)
for ext in ["png","pdf"]: fig.savefig(f"{D}/06. Figuras/Figura N-1b - efeito mes a mes Brasil 2019-2024.{ext}",bbox_inches="tight")
print("ok")
