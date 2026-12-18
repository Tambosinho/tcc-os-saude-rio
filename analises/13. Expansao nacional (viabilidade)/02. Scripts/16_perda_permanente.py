"""05_PRE_REGISTRO_PERDA_PERMANENTE.md"""
import sys,os,glob,time,pandas as pd,numpy as np
T0=time.time(); here=os.path.dirname(os.path.abspath(__file__))
sys.argv=[sys.argv[0],"x"]; exec(open(os.path.join(here,"12_verificacao.py")).read().split("m=sys.argv[1]")[0])
fr=[]
for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
    ym=os.path.basename(f)[4:10]; x=pd.read_csv(f,sep=";",dtype=str,usecols=["CO_UNIDADE","CO_PROFISSIONAL_SUS"]); x["t"]=int(ym[:4])*12+int(ym[4:])-1; fr.append(x.drop_duplicates())
x=pd.concat(fr); x["key"]=x.CO_UNIDADE+"|"+x.CO_PROFISSIONAL_SUS
G={t:g for t,g in x.groupby("t")}; Ts=sorted(G); PS={t:set(g.CO_PROFISSIONAL_SUS) for t,g in G.items()}; KS={t:set(g.key) for t,g in G.items()}
rows=[]
for i in range(1,len(Ts)):
    t=Ts[i]; h=G[Ts[i-1]]; sai=~h.key.isin(KS[t]); d=pd.DataFrame(dict(CO_UNIDADE=h.CO_UNIDADE.values,sai=sai.values))
    for hz in (6,12):
        if t+hz in PS:
            em=h.CO_PROFISSIONAL_SUS.isin(PS[t+hz]).values; d[f"esf{hz}"]=sai.values&em; d[f"fora{hz}"]=sai.values&~em
        else: d[f"esf{hz}"]=np.nan; d[f"fora{hz}"]=np.nan
    a=d.groupby("CO_UNIDADE").agg(**{c:(c,"sum" if not d[c].isna().all() else "first") for c in ["esf6","fora6","esf12","fora12"]}).reset_index(); a["t"]=t
    for hz in (6,12):
        if t+hz not in PS: a[f"esf{hz}"]=np.nan; a[f"fora{hz}"]=np.nan
    rows.append(a)
K=pd.concat(rows); print("celulas",len(K),round(time.time()-T0))
Pm=P0.merge(K,on=["CO_UNIDADE","t"],how="left"); Pm=Pm[Pm.mun!="330455"]; Em=E0[E0.mun!="330455"]
out=[]
for tipo in ["TT","PT","TP"]:
    X,S=monta(Pm,Em,tipo); res={}
    for c in ["esf6","fora6","esf12","fora12"]:
        Z=X[X[c].notna()]; y=(100*Z[c]/Z.estoque).values; w=Z.estoque.values.astype(float)
        r,G2=fe_ols(y,Z[["J","P3","Bm","Bp"]].values,w,[pd.factorize(Z.u)[0],pd.factorize(Z.t)[0]],Z.mun.values,["J","P3","Bm","Bp"])
        res[c]=r.loc["J"]; out.append(dict(tipo=tipo,medida=c,J=r.loc["J","coef"],ep=r.loc["J","ep"],p=r.loc["J","p"],N=len(Z),tratadas_com_dado=Z[Z.k.between(0,2)].u.nunique()))
    for hz in (6,12):
        f,e=res[f"fora{hz}"].coef,res[f"esf{hz}"].coef
        print(f"{tipo} h={hz}: J fora={f:.2f} (p {res[f'fora{hz}'].p:.3f}) | J em alguma ESF={e:.2f} (p {res[f'esf{hz}'].p:.3f}) | parte fora = {f/(f+e):.0%}",flush=True)
pd.DataFrame(out).to_csv(R+"PP_perda_permanente.csv",index=False,encoding="utf-8-sig"); print(round(time.time()-T0))
