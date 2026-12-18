"""03_PRE_REGISTRO_BATERIA_NACIONAL.md: T1, T2, T5, T6, T7, T8 e T9 por tipo (TT, PT, TP). Uso: python3 09_bateria.py TT [isolados]"""
import pandas as pd, numpy as np, os, sys, time
from scipy.stats import spearmanr
sys.path.insert(0,os.path.dirname(__file__)); from fe_nac import fe_ols
T0=time.time(); D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"
TIPO=sys.argv[1]; ISO=len(sys.argv)>2
P=pd.read_csv(f"{D}/05. Painel nacional/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str}); P=P[P.mun!="330455"]
E=pd.read_csv(f"{D}/05. Painel nacional/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str}); E=E[E.mun!="330455"]
if ISO:
    est=P.groupby("u").estoque.mean(); S=E[(E.tipo==TIPO)&(E.tam_bloco<3)&(E.u.map(est)>=4)]
else: S=E[(E.tipo==TIPO)&(E.tam_bloco>=3)]
S=S.sort_values("m0").drop_duplicates("u")
outro=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); outro=outro[(outro.m0!=outro.m0_s)&((outro.m0-outro.m0_s).abs()<=12)]
S=S[~S.u.isin(outro.u)]
ctrl=set(P.u.unique())-set(E.u.unique())
Tr=P[P.u.isin(S.u)].merge(S[["u","m0","bloco","tam_bloco"]],on="u"); Tr["k"]=Tr.t-Tr.m0
# DESVIO declarado: meses fora de [-12,+12] mantidos como referencia (evita colinearidade com o efeito fixo de unidade);
# excluem-se meses a ate 12 de outro evento (qualquer tipo) da mesma unidade
oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
if len(oe):
    z=Tr[["u","t"]].reset_index().merge(oe,on="u"); bad=z[(z.t-z.mo).abs()<=12]["index"].unique(); Tr=Tr.drop(index=bad)
Tr.loc[~Tr.k.between(-12,12),"k"]=999
C=P[P.u.isin(ctrl)].copy(); C["k"]=np.nan
X=pd.concat([Tr,C],ignore_index=True); k=X.k
X["J"]=k.between(0,2).astype(float); X["P3"]=k.between(-3,-1).astype(float); X["Bm"]=k.between(-12,-4).astype(float); X["Bp"]=k.between(3,12).astype(float)
X["reg"]=X.mun.str[0]
print(TIPO,"ISO" if ISO else "BLOCO>=3","| tratadas",S.u.nunique(),"blocos",S.bloco.nunique(),"municipios",S.mun.nunique(),"| controles",len(ctrl),"| linhas",len(X),round(time.time()-T0))
gs=[pd.factorize(X.u)[0],pd.factorize(X.t)[0]]; RG=["J","P3","Bm","Bp"]; out=[]
def roda(nome,y,w,Xm=None,regs=RG,sub=None):
    Z=X if sub is None else X[sub]; g=[pd.factorize(Z.u)[0],pd.factorize(Z.t)[0]]
    yy=y if sub is None else y[sub.values]; ww=w if sub is None else w[sub.values]
    m=ww>0; Z=Z[m]; g=[gg[m] for gg in g]
    r,G=fe_ols(yy[m],Z[regs].values,ww[m],g,Z.mun.values,regs); r["teste"]=nome; r["clusters"]=G; r["N"]=len(Z); out.append(r); salva(); print(nome,r.round(3).to_dict("index"),round(time.time()-T0)); return r
w=X.estoque.values.astype(float)
PARTE=os.environ.get("PARTE","tudo")
def salva():
    res=pd.concat(out); res["tipo"]=TIPO; res["amostra"]="isolados" if ISO else "blocos>=3"
    res.to_csv(R+f"B_bateria_{TIPO}{'_iso' if ISO else ''}{'' if PARTE=='tudo' else '_'+PARTE}.csv",encoding="utf-8-sig")
y1=100*X.n_sai/X.estoque
if PARTE!="b": r1=roda("T1_y1",y1.values,w)
base=np.average(y1[X.k.isna()],weights=w[X.k.isna()]); print("linhas de referencia das tratadas:",int((X.k==999).sum())); print("base controles",round(base,2))
if not ISO and PARTE!="b":
    for nm,col in [("T5_y_mun","n_mun"),("T5_y_outmun","n_out"),("T5_y_fora","n_fora")]: roda(nm,(100*X[col]/X.estoque).values,w)
    roda("T7_y3",(100*X.n_muda/X.n_fica.replace(0,np.nan)).fillna(0).values,X.n_fica.values.astype(float))
    roda("T7_sem_medico",(100*X.sem_medico).values,w)
    vo=X.vet_ok==1
    rv=roda("T6_y1_vet",(100*X.n_sai_vet/X.n_vet.replace(0,np.nan)).fillna(0).values,X.n_vet.values.astype(float)*vo.values)
    rn=roda("T6_y1_nov",(100*X.n_sai_nov/(X.estoque-X.n_vet).replace(0,np.nan)).fillna(0).values,(X.estoque-X.n_vet).values.astype(float)*vo.values)
    # diferenca vet-nov: empilhado com FE por categoria
    A=X[vo].copy(); a1=A.assign(cat=1,y=100*A.n_sai_vet/A.n_vet.replace(0,np.nan),w=A.n_vet); a0=A.assign(cat=0,y=100*A.n_sai_nov/(A.estoque-A.n_vet).replace(0,np.nan),w=A.estoque-A.n_vet)
    S2=pd.concat([a1,a0]); S2=S2[S2.w>0].fillna({"y":0})
    for c in RG: S2[c+"_vet"]=S2[c]*S2.cat
    rr,G=fe_ols(S2.y.values,S2[RG+[c+"_vet" for c in RG]].values,S2.w.values.astype(float),[pd.factorize(S2.u.astype(str)+"_"+S2.cat.astype(str))[0],pd.factorize(S2.t.astype(str)+"_"+S2.cat.astype(str))[0]],S2.mun.values,RG+[c+"_vet" for c in RG])
    rr["teste"]="T6_dif_vet_menos_nov"; rr["clusters"]=G; rr["N"]=len(S2); out.append(rr); print("T6 dif",rr.round(3).loc["J_vet"].to_dict())
if not ISO and PARTE!="a":
    # T9 heterogeneidade
    for nome,cat in [("T9_tam",np.where(X.tam_bloco>=5,"5+","3-4")),("T9_regiao",X.reg.values),("T9_ano",(X.m0//12).astype("Int64").astype(str).values)]:
        X["_c"]=cat; cats=sorted(set(X.loc[X.k.notna()&(X.k!=999),"_c"]))
        regs=[]
        for cc in cats: X["J_"+cc]=X.J*(X._c==cc); regs.append("J_"+cc)
        roda(nome,y1.values,w,regs=regs+["P3","Bm","Bp"])
    # event study
    for kk in range(-3,13): X[f"k{kk:+d}"]=(X.k==kk).astype(float)
    roda("T9_event_study",y1.values,w,regs=["Bm"]+[f"k{kk:+d}" for kk in range(-3,13)])
    # T8 absorcao por bloco
    Tr2=X[X.k.notna()&(X.k!=999)].copy(); Tr2["y1"]=100*Tr2.n_sai/Tr2.estoque; Tr2["y3"]=100*Tr2.n_muda/Tr2.n_fica.replace(0,np.nan)
    bj=Tr2[Tr2.J==1].groupby("bloco").agg(y1J=("y1","mean"),y3J=("y3","mean")); bb=Tr2[Tr2.Bm==1].groupby("bloco").y1.mean()
    bj["excesso"]=bj.y1J-bb.reindex(bj.index); bj=bj.dropna(); rho=spearmanr(bj.y3J,bj.excesso)
    print("T8 spearman y3J x excesso:",round(rho.correlation,3),"p",round(rho.pvalue,3),"blocos",len(bj)); bj.to_csv(R+f"B_T8_blocos_{TIPO}.csv",encoding="utf-8-sig")
    out.append(pd.DataFrame(dict(coef=[rho.correlation],ep=[np.nan],p=[rho.pvalue],teste=["T8_spearman"],clusters=[len(bj)],N=[len(bj)]),index=["rho"]))
salva(); print("fim",round(time.time()-T0))
