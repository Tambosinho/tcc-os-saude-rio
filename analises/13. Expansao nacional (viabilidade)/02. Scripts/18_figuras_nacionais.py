"""Figuras dos resultados nacionais (N-2 a N-7), com n das amostras. PNG 300 dpi + PDF, 16 cm."""
import pandas as pd, numpy as np, matplotlib as mpl, matplotlib.pyplot as plt, os
mpl.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","Liberation Serif","DejaVu Serif"],"font.size":8.5,"axes.labelsize":8.5,
  "xtick.labelsize":7.5,"ytick.labelsize":7.5,"axes.spines.top":False,"axes.spines.right":False,"savefig.dpi":300,"axes.edgecolor":"#555555","legend.frameon":False,"legend.fontsize":7.5})
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"; F=f"{D}/06. Figuras/"
br=lambda v,d=1,s=False: (f"{v:+.{d}f}" if s else f"{v:.{d}f}").replace(".",",")
CM=1/2.54; Z=1.96
N={"TT":(235,58,42),"PT":(1031,306,239),"TP":(537,201,138)}
NOME={"TT":"Terceiro → terceiro","PT":"Município → terceiro","TP":"Terceiro → município"}
lab=lambda t: f"{NOME[t]}\n(n = {N[t][0]:,} unidades; {N[t][1]} blocos; {N[t][2]} municípios)".replace(",",".")
def salva(fig,nome):
    for e in ["png","pdf"]: fig.savefig(F+nome+"."+e,bbox_inches="tight")
    plt.close(fig); print(nome)
B={t:(pd.read_csv(R+(f"B_bateria_{t}.csv" if t!="PT" else "B_bateria_PT_a.csv"),index_col=0).reset_index()) for t in N}
def get(t,teste,coef="J"):
    d=B[t]; r=d[(d.teste==teste)&(d["index"]==coef)].iloc[0]; return r.coef,r.ep,r.p
# ---------- N-2: efeitos principais
T3=pd.read_csv(R+"B_T3_perm12.csv"); rio=pd.read_csv(R+"B_T0_validacao_rio.csv",index_col=0)
fig,axs=plt.subplots(1,3,figsize=(16*CM,7.2*CM),sharey=True)
rows=["TT","PT","TP"]; ylab=[lab(t) for t in rows]+["Rio de Janeiro, trocas documentadas\n(n = 237 unidades; 10 APs; 20 trocas)"]
spec=[("(a) Saída nos meses 0 a +2\n(p.p./mês)",lambda t:get(t,"T1_y1","J"),(rio.loc["J","coef"],rio.loc["J","ep"])),
      ("(b) Meses −3 a −1\n(antecipação, p.p./mês)",lambda t:get(t,"T1_y1","P3"),(rio.loc["P3","coef"],rio.loc["P3","ep"])),
      ("(c) Permanência em\n12 meses (p.p.)",lambda t:tuple(T3[T3.tipo==t][["coef","ep","p"]].iloc[0]),None)]
for ax,(tit,f,rv) in zip(axs,spec):
    ys=np.arange(len(rows)+1)[::-1]
    for y,t in zip(ys[:3],rows):
        c,e,p=f(t); ax.errorbar(c,y,xerr=Z*e,fmt="o",color="#1a1a1a",ecolor="#7a7a7a",ms=4,capsize=0,lw=1)
        ax.text(c,y+0.22,br(c,1,True)+("*" if p<0.05 else ""),ha="center",fontsize=7)
    if rv is not None:
        c,e=rv; ax.errorbar(c,ys[3],xerr=2.262*e,fmt="s",color="#ffffff",mec="#1a1a1a",ecolor="#7a7a7a",ms=4,capsize=0,lw=1)
        ax.text(c,ys[3]+0.22,br(c,1,True),ha="center",fontsize=7)
    else: ax.text(0.5,ys[3],"(não estimado com\nesta base)",transform=ax.get_yaxis_transform(),ha="center",va="center",fontsize=6.8,color="#555555")
    ax.axvline(0,color="#555555",lw=.6); ax.set_title(tit,fontsize=8.2,loc="left"); ax.set_yticks(ys); ax.set_ylim(-0.6,3.7)
axs[0].set_yticklabels(ylab[::-1][::-1] if False else [ylab[i] for i in range(3)]+[ylab[3]],fontsize=7)
axs[0].set_yticks(ys); axs[0].set_yticklabels(ylab,fontsize=7)
fig.text(0.0,-0.04,"Barras: IC 95%. * p < 0,05. Controles: 34.527 unidades sem mudança de empregador. Base de saída dos controles: 5,1% ao mês; permanência em 12 meses: 61,5%.",fontsize=6.8)
fig.tight_layout(w_pad=0.8); salva(fig,"Figura N-2 - efeitos principais por tipo")
# ---------- N-3: destino
fig,ax=plt.subplots(figsize=(16*CM,6.2*CM))
cores=["#d9d9d9","#8c8c8c","#262626"]; nomes=["Outra unidade de ESF do mesmo município","ESF de outro município","Fora de toda a ESF do país"]
for i,t in enumerate(rows):
    v=[get(t,"T5_y_mun")[0],get(t,"T5_y_outmun")[0],get(t,"T5_y_fora")[0]]; left=0
    for j,(x,c) in enumerate(zip(v,cores)):
        ax.barh(2-i,x,left=left,color=c,edgecolor="#1a1a1a",lw=.5,label=nomes[j] if i==0 else None,height=.55)
        ax.text(left+x/2,2-i,br(x),ha="center",va="center",fontsize=7,color="#ffffff" if j==2 else "#1a1a1a"); left+=x
    ax.text(left+0.12,2-i,f"total {br(sum(v))}",va="center",fontsize=7)
ax.set_yticks([2,1,0]); ax.set_yticklabels([lab(t) for t in rows],fontsize=7); ax.set_xlabel("Saída adicional nos meses 0 a +2, por destino (p.p./mês)")
ax.set_xlim(0,9.6); ax.legend(loc="upper center",bbox_to_anchor=(0.5,-0.3),ncol=3)
salva(fig,"Figura N-3 - destino de quem sai")
# ---------- N-4: placebo
PL=pd.read_csv(R+"PL_placebo_MS.csv",index_col=0).reset_index(); P2=pd.read_csv(R+"PL_placebo2_outros.csv",index_col=0).reset_index()
grp=[("PRINCIPAL tipos juntos (placebo = Min. Saude)",PL,"Todos os tipos, placebo = Ministério da Saúde"),("por tipo TT",PL,"Terceiro → terceiro"),("por tipo PT",PL,"Município → terceiro"),
     ("por tipo TP",PL,"Terceiro → município"),(P2.teste.iloc[0],P2,"Todos os tipos, placebo = outros empregadores")]
fig,ax=plt.subplots(figsize=(16*CM,7.6*CM)); ys=np.arange(len(grp))[::-1]; yl=[]
for y,(te,d,nm) in zip(ys,grp):
    s=d[d.teste==te].set_index("index"); pl=s.loc["J"]; df=s.loc["J_af"]
    ax.errorbar(pl.coef,y+0.15,xerr=Z*pl.ep,fmt="s",mfc="#ffffff",mec="#1a1a1a",ecolor="#9a9a9a",ms=4,lw=1,label="Placebo: quem não muda de empregador" if y==ys[0] else None)
    ax.errorbar(df.coef,y-0.15,xerr=Z*df.ep,fmt="o",color="#1a1a1a",ecolor="#5a5a5a",ms=4,lw=1,label="Diferença: quem muda (empregado pela entidade que sai) − placebo" if y==ys[0] else None)
    ax.text(df.coef,y-0.42,br(df.coef,1,True)+("*" if df.p<0.05 else ""),ha="center",fontsize=6.8); ax.text(pl.coef,y+0.3,br(pl.coef,1,True)+("*" if pl.p<0.05 else ""),ha="center",fontsize=6.8)
    yl.append(f"{nm}\n(n no mês −1: "+f"{int(s['est_af_k-1'].iloc[0]):,}".replace(",",".")+f" afetados; {int(s['est_pl_k-1'].iloc[0])} placebo)")
ax.axvline(0,color="#555555",lw=.6); ax.set_yticks(ys); ax.set_yticklabels(yl,fontsize=7); ax.set_ylim(-0.7,len(grp)-0.4); ax.set_xlabel("Saída adicional nos meses 0 a +2 (p.p./mês); barras: IC 95%; * p < 0,05")
ax.legend(loc="upper center",bbox_to_anchor=(0.4,-0.18),ncol=1); salva(fig,"Figura N-4 - placebo dentro da unidade")
# ---------- N-5: perda permanente (12 meses; 6 meses em texto)
PP=pd.read_csv(R+"PP_perda_permanente.csv")
fig,ax=plt.subplots(figsize=(16*CM,6.4*CM)); yl=[]
for i,t in enumerate(rows):
    f=PP[(PP.tipo==t)&(PP.medida=="fora12")].iloc[0]; e=PP[(PP.tipo==t)&(PP.medida=="esf12")].iloc[0]
    f6=PP[(PP.tipo==t)&(PP.medida=="fora6")].iloc[0]; e6=PP[(PP.tipo==t)&(PP.medida=="esf6")].iloc[0]
    ax.barh(2-i,e.J,color="#d9d9d9",edgecolor="#1a1a1a",lw=.5,height=.55,label="Está em alguma ESF do país 12 meses depois" if i==0 else None)
    ax.barh(2-i,f.J,left=e.J,color="#262626",edgecolor="#1a1a1a",lw=.5,height=.55,label="Fora de toda a ESF do país 12 meses depois" if i==0 else None)
    ax.text(e.J+f.J+0.12,2-i,f"{f.J/(f.J+e.J):.0%} fora em 12 meses".replace(".",",")+("*" if f.p<0.05 else f" (p = {f.p:.2f})".replace(".",","))+f"\n{f6.J/(f6.J+e6.J):.0%} fora em 6 meses",va="center",fontsize=7)
    yl.append(f"{NOME[t]}\n(n = {int(f.tratadas_com_dado)} unidades com 12 meses de acompanhamento)")
ax.set_yticks([2,1,0]); ax.set_yticklabels(yl,fontsize=7); ax.set_xlim(0,12); ax.set_xlabel("Saída adicional nos meses 0 a +2 (p.p./mês), pela situação 12 meses depois")
ax.legend(loc="upper center",bbox_to_anchor=(0.45,-0.28),ncol=2)
fig.text(0.0,-0.36,"* coeficiente de \"fora da ESF\" com p < 0,05. Fora da ESF não significa fora do SUS.",fontsize=6.8)
salva(fig,"Figura N-5 - perda permanente para a ESF")
# ---------- N-6: robustez
fig,axs=plt.subplots(2,2,figsize=(16*CM,10.5*CM))
for ax,t,l in zip(axs.flat[:3],rows,"abc"):
    q=pd.read_csv(R+f"B_T4_falsos_{t}.csv"); ax.hist(q.J_falso,bins=30,color="#bdbdbd",edgecolor="#555555",lw=.4)
    ax.axvline(q.J_real.iloc[0],color="#1a1a1a",lw=1.4); ax.text(q.J_real.iloc[0],ax.get_ylim()[1]*0.9,f" real: {br(q.J_real.iloc[0],1,True)}",fontsize=7)
    ax.set_title(f"({l}) {NOME[t]}: 999 datas sorteadas\n({N[t][1]} blocos; p = 0,001)",fontsize=8,loc="left"); ax.set_xlabel("Efeito estimado com datas falsas (p.p./mês)"); ax.set_ylabel("Sorteios")
L=pd.concat([pd.read_csv(R+"V_loo_0_21.csv",dtype={"mun_excluido":str}),pd.read_csv(R+"V_loo_21_42.csv",dtype={"mun_excluido":str})]).sort_values("J")
ax=axs[1,1]; ax.errorbar(L.J,np.arange(len(L)),xerr=Z*L.ep,fmt="o",ms=2.4,color="#1a1a1a",ecolor="#bdbdbd",lw=.7)
ax.axvline(5.195,color="#555555",lw=.8,ls="--"); ax.axvline(0,color="#555555",lw=.6); ax.set_yticks([])
ax.set_title("(d) Terceiro → terceiro: excluindo um\nmunicípio por vez (n = 42 rodadas)",fontsize=8,loc="left"); ax.set_xlabel("Saída adicional nos meses 0 a +2 (p.p./mês)")
ax.text(5.3,1,f"faixa: {br(L.J.min(),2)} a {br(L.J.max(),2)}",fontsize=7)
fig.tight_layout(h_pad=1.4); salva(fig,"Figura N-6 - robustez")
# ---------- N-7: magnitude
M=pd.read_csv(R+"MG_magnitude_nacional.csv"); m=M[M.amostra=="blocos>=3"]
fig,ax=plt.subplots(figsize=(16*CM,5.6*CM))
for i,t in enumerate(rows):
    p=m[(m.tipo==t)&(m.cenario=="ponto")].iloc[0]; lo=m[(m.tipo==t)&(m.cenario=="ic_inf")].iloc[0]; hi=m[(m.tipo==t)&(m.cenario=="ic_sup")].iloc[0]
    ax.barh(2-i,p.saidas_excedentes,color="#d9d9d9",edgecolor="#1a1a1a",lw=.5,height=.55,label="Saídas adicionais no período" if i==0 else None)
    ax.barh(2-i,p.sem_voltar_ESF_12m,color="#262626",height=.55,label="das quais fora da ESF 12 meses depois" if i==0 else None)
    ax.errorbar(p.saidas_excedentes,2-i,xerr=[[p.saidas_excedentes-lo.saidas_excedentes],[hi.saidas_excedentes-p.saidas_excedentes]],fmt="none",ecolor="#555555",lw=.9)
    ax.text(hi.saidas_excedentes+20,2-i,f"{int(p.saidas_excedentes):,} (≈{int(p.por_ano)}/ano)".replace(",","."),va="center",fontsize=7)
est={t:int(m[(m.tipo==t)&(m.cenario=="ponto")].estoque_m_1.iloc[0]) for t in rows}
ax.set_yticks([2,1,0]); ax.set_yticklabels([lab(t)+"\n"+f"estoque antes da troca: {est[t]:,} profissionais".replace(",",".") for t in rows],fontsize=7); ax.set_xlim(0,1450)
ax.set_xlabel("Médicos de família e enfermeiros da ESF, jul./2019 a jul./2022 (barras de erro: IC 95% do efeito)")
ax.legend(loc="upper center",bbox_to_anchor=(0.5,-0.3),ncol=2); salva(fig,"Figura N-7 - magnitude nacional")
