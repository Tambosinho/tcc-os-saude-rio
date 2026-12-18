"""Verificacao NAO registrada: a saida na troca e artefato de recadastramento? Mede quem sai em t e volta a MESMA unidade em t+1..t+3."""
import pandas as pd, numpy as np, os, sys, glob
here=os.path.dirname(os.path.abspath(__file__)); sys.argv=[sys.argv[0],"x"]
exec(open(os.path.join(here,"20_testes_natureza.py")).read().split("T=sys.argv[1]")[0])
cache=f"{D}/05. Painel nacional/retorno_rapido.csv.gz"
if not os.path.exists(cache):
    fr=[]
    for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
        ym=os.path.basename(f)[4:10]; x=pd.read_csv(f,sep=";",dtype=str,usecols=["CO_UNIDADE","CO_PROFISSIONAL_SUS"]); x["t"]=int(ym[:4])*12+int(ym[4:])-1; fr.append(x.drop_duplicates())
    x=pd.concat(fr); x["key"]=x.CO_UNIDADE+"|"+x.CO_PROFISSIONAL_SUS; K={t:set(g.key) for t,g in x.groupby("t")}; G={t:g for t,g in x.groupby("t")}; Ts=sorted(K); rows=[]
    for i in range(1,len(Ts)-3):
        t=Ts[i]; h=G[Ts[i-1]]; sai=~h.key.isin(K[t]); volta=h.key.isin(K[t+1]|K[t+2]|K[t+3])
        d=pd.DataFrame(dict(CO_UNIDADE=h.CO_UNIDADE.values,ret=(sai&volta).values,real=(sai&~volta).values)).groupby("CO_UNIDADE").agg(n_ret=("ret","sum"),n_real=("real","sum")).reset_index(); d["t"]=t; rows.append(d)
    pd.concat(rows).to_csv(cache,index=False,compression="gzip")
Rr=pd.read_csv(cache,dtype={"CO_UNIDADE":str})
P=P.merge(Rr,on=["CO_UNIDADE","t"],how="inner")
out=[]
def roda(S,nome,col=None):
    X=painel(S); w=X.estoque.values.astype(float); res={}
    for c in ["n_ret","n_real"]:
        y=(100*X[c]/X.estoque).values
        r,G=fe_ols(y,X[["J","P3","Bm","Bp"]].values,w,[pd.factorize(X.u)[0],pd.factorize(X.t)[0]],X.mun.values,["J","P3","Bm","Bp"]); res[c]=r.loc["J"]
    a,b=res["n_ret"],res["n_real"]; print(f"{nome}: J volta em ate 3 meses = {a.coef:.2f} (p {a.p:.3f}) | J saida sem volta = {b.coef:.2f} (p {b.p:.3f}) | parte que volta = {a.coef/(a.coef+b.coef):.0%}",flush=True)
    out.append(dict(amostra=nome,J_volta3=a.coef,p_volta3=a.p,J_sem_volta=b.coef,ep_sem_volta=b.ep,p_sem_volta=b.p))
S=amostra("TT"); roda(S,"TT todos"); roda(S[(S.gA=="SFL")&(S.gB=="SFL")],"TT SFL>SFL"); roda(S[~((S.gA=="SFL")&(S.gB=="SFL"))],"TT demais")
S=amostra("PT"); [roda(S[S.gB==g],f"PT ->{g}") for g in ["SFL","EMP","COOP","PUB"]]
S=amostra("TP"); [roda(S[S.gA==g],f"TP {g}->") for g in ["SFL","EMP","COOP","PUB"]]
pd.DataFrame(out).to_csv(R+"V_retorno_rapido.csv",index=False,encoding="utf-8-sig")
