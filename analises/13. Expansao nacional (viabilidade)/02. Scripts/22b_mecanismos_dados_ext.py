"""09 R5 (codigo do 22, janela estendida). 07_PRE_REGISTRO_MECANISMOS.md: dados de M1 e M2 (versão vetorizada)."""
import pandas as pd, numpy as np, glob, os, time
T0=time.time(); D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)")
C=f"/tmp/cn/mec_x_ext.pkl"
CL={"prot":0,"temp":1,"semv":2,"bolsa":3,"outro":4}
def classe(v):
    v=str(v)[:4]
    if v in ("0101","0102","0105","0801","0804","0807"): return 0
    if v in ("0103","0104","0802","0803"): return 1
    if v[:2] in ("02","03","09","04") or v in ("0805","0806"): return 2
    if v[:2] in ("05","06","07"): return 3
    return 4
if not os.path.exists(C):
    fr=[]
    for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
        ym=os.path.basename(f)[4:10]; x=pd.read_csv(f,sep=";",dtype=str,usecols=["CO_UNIDADE","CO_PROFISSIONAL_SUS","IND_VINCULACAO"]); x["t"]=int(ym[:4])*12+int(ym[4:])-1
        fr.append(x.drop_duplicates(["CO_UNIDADE","CO_PROFISSIONAL_SUS"]))
    x=pd.concat(fr); x=x[~x.CO_UNIDADE.str.startswith("330455")]
    cm={c:classe(c) for c in x.IND_VINCULACAO.unique()}; x["cl"]=x.IND_VINCULACAO.map(cm).astype("int8")
    x["uc"]=x.CO_UNIDADE.astype("category"); x["pc"]=x.CO_PROFISSIONAL_SUS.astype("category").cat.codes.astype("int64")
    x=x[["uc","pc","cl","t"]]; x.to_pickle(C); print("cache",round(time.time()-T0)); 
x=pd.read_pickle(C); cats=x.uc.cat.categories; u=x.uc.cat.codes.values.astype("int64"); NU=len(cats)
key=u*10**8+x.pc.values; t=x.t.values; cl=x.cl.values; Ts=np.unique(t); A=[]; B=[]; prev=None
for i,tt in enumerate(Ts):
    m=t==tt; k=key[m]; uu=u[m]; cc=cl[m]; ks=np.sort(k)
    n_t=np.bincount(uu,minlength=NU); n_p=np.bincount(uu,weights=(cc==0),minlength=NU)
    if prev is not None:
        pk,pu,pc=prev; novo=~np.isin(k,pk[3],assume_unique=True); entr=np.bincount(uu,weights=novo,minlength=NU)
        sai=~np.isin(pk[0],ks,assume_unique=True)
        idx=pu*5+pc; est=np.bincount(idx,minlength=NU*5); ns=np.bincount(idx,weights=sai,minlength=NU*5)
        nz=np.nonzero(est)[0]; B.append(pd.DataFrame(dict(ui=nz//5,cl=nz%5,est=est[nz],n_sai=ns[nz].astype(int),t=tt)))
    else: entr=np.full(NU,np.nan)
    ok=np.nonzero(n_t)[0]; A.append(pd.DataFrame(dict(ui=ok,n_t=n_t[ok],n_prot=n_p[ok].astype(int),entr=entr[ok],t=tt)))
    prev=((k,None,None,ks),uu,cc); prev=((k,0,0,ks),uu,cc)
A=pd.concat(A); B=pd.concat(B); A["CO_UNIDADE"]=cats[A.ui.values]; B["CO_UNIDADE"]=cats[B.ui.values]
A.drop(columns="ui").to_csv(f"{D}/05b. Painel nacional estendido/mec_unidade_mes.csv.gz",index=False,compression="gzip")
B.drop(columns="ui").to_csv(f"{D}/05b. Painel nacional estendido/mec_classe_celulas.csv.gz",index=False,compression="gzip"); print("ok",round(time.time()-T0),len(A),len(B))
