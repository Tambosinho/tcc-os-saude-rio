"""08_PRE_REGISTRO_EXTENSAO (mesmo codigo do 07, saida em 05b). 03_PRE_REGISTRO_BATERIA_NACIONAL.md: painel unidade-mes (saida, destinos, y3, sem medico, veteranos) e eventos/blocos."""
import pandas as pd, numpy as np, glob, os, time
T0=time.time()
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); O=f"{D}/05b. Painel nacional estendido"
fr=[]
for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
    ym=os.path.basename(f)[4:10]; x=pd.read_csv(f,sep=";",dtype=str); x["t"]=int(ym[:4])*12+int(ym[4:])-1; fr.append(x)
x=pd.concat(fr,ignore_index=True)
x["emp"]=np.where(x.EMP_RAIZ.notna()&(x.EMP_RAIZ!="00394544"),x.EMP_RAIZ,"PROPRIO")
x=x.sort_values(["t","CO_UNIDADE","CO_PROFISSIONAL_SUS","CO_CBO"]).drop_duplicates(["t","CO_UNIDADE","CO_PROFISSIONAL_SUS"])
x["u"]=pd.factorize(x.CO_UNIDADE)[0]; x["p"]=pd.factorize(x.CO_PROFISSIONAL_SUS)[0]
x["mun"]=x.CO_UNIDADE.str[:6]; x["m"]=pd.factorize(x.mun)[0]
x["med"]=(x.CO_CBO=="225142").astype(int)
print("linhas",len(x),round(time.time()-T0))
T=sorted(x.t.unique()); G={t:g for t,g in x.groupby("t")}
rows=[]; ten_prev=None
for i,t in enumerate(T):
    g=G[t]; k=(g.u.values.astype(np.int64)<<32)|g.p.values
    if i==0:
        ten_prev=pd.Series(1,index=k); continue
    h=G[T[i-1]]; kh=(h.u.values.astype(np.int64)<<32)|h.p.values
    # tenure em t-1 = ten_prev (indexado por chave de t-1)
    ten=ten_prev.reindex(kh).fillna(1).values
    fica=np.isin(kh,k)
    pres_t=np.isin(h.p.values,g.p.values)
    km=(h.m.values.astype(np.int64)<<32)|h.p.values; kmt=(g.m.values.astype(np.int64)<<32)|g.p.values
    mesmo_mun=np.isin(km,kmt)
    sai=~fica
    y_mun=sai&mesmo_mun; y_out=sai&pres_t&~mesmo_mun; y_fora=sai&~pres_t
    emp_t=pd.Series(g.emp.values,index=k); muda=fica & (emp_t.reindex(kh).values!=h.emp.values)
    vet=ten>=12
    df=pd.DataFrame(dict(u=h.u.values,sai=sai,y_mun=y_mun,y_out=y_out,y_fora=y_fora,fica=fica,muda=muda,vet=vet,sai_vet=sai&vet,sai_nov=sai&~vet))
    a=df.groupby("u").agg(estoque=("sai","size"),n_sai=("sai","sum"),n_mun=("y_mun","sum"),n_out=("y_out","sum"),n_fora=("y_fora","sum"),n_fica=("fica","sum"),n_muda=("muda","sum"),n_vet=("vet","sum"),n_sai_vet=("sai_vet","sum"),n_sai_nov=("sai_nov","sum")).reset_index()
    med=g.groupby("u").med.sum(); a["sem_medico"]=(med.reindex(a.u).fillna(0).values==0).astype(int)
    a["t"]=t; a["vet_ok"]=int(i>=12); rows.append(a)
    # tenure em t
    tprev=pd.Series(ten,index=kh)
    ten_prev=pd.Series(np.where(np.isin(k,kh),tprev.reindex(k).fillna(0).values+1,1),index=k)
P=pd.concat(rows,ignore_index=True)
umap=x.drop_duplicates("u").set_index("u").CO_UNIDADE; P["CO_UNIDADE"]=P.u.map(umap); P["mun"]=P.CO_UNIDADE.str[:6]
print("painel",len(P),round(time.time()-T0))
# moda e eventos
c=x.groupby(["t","u","emp"]).size().reset_index(name="n").sort_values(["t","u","n","emp"],ascending=[True,True,False,True]).drop_duplicates(["t","u"])
pv=c.pivot(index="u",columns="t",values="emp").reindex(columns=T)
ev=[]
V=pv.values
for r in range(V.shape[0]):
    v=V[r]
    for i in range(3,len(T)-2):
        a,b=v[i-1],v[i]
        if isinstance(a,str) and isinstance(b,str) and a!=b and all(v[j]==a for j in range(i-3,i)) and all(v[j]==b for j in range(i,i+3)):
            ev.append((pv.index[r],T[i],a,b))
E=pd.DataFrame(ev,columns=["u","m0","A","B"]); E["CO_UNIDADE"]=E.u.map(umap); E["mun"]=E.CO_UNIDADE.str[:6]
E["tipo"]=np.where((E.A!="PROPRIO")&(E.B!="PROPRIO"),"TT",np.where(E.A=="PROPRIO","PT","TP"))
E=E.sort_values(["mun","A","B","m0"]); bid=[]; cur=None; nb=-1
for _,e in E.iterrows():
    key=(e.mun,e.A,e.B)
    if cur is None or key!=cur[0] or e.m0>cur[1]+2: nb+=1; cur=(key,e.m0)
    bid.append(nb)
E["bloco"]=bid; E["tam_bloco"]=E.groupby("bloco").u.transform("nunique")
print("eventos",len(E),E.groupby(["tipo",E.tam_bloco>=3]).u.nunique().to_dict(),round(time.time()-T0))
P.to_csv(f"{O}/painel_unidade_mes.csv.gz",index=False,compression="gzip"); E.to_csv(f"{O}/eventos_blocos.csv",index=False)
print("ok",round(time.time()-T0))
