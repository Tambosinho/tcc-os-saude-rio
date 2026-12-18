"""09 R5 (codigo do 23, janela estendida). 07_PRE_REGISTRO_MECANISMOS.md: M1 e M2. Uso: python3 23_mecanismos_testes.py M1|M2a|M2b"""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from fe_nac import fe_ols
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"
P=pd.read_csv(f"{D}/05b. Painel nacional estendido/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str},usecols=["u","estoque","n_sai","t","CO_UNIDADE","mun"]); P=P[P.mun!="330455"]
E=pd.read_csv(f"{D}/05b. Painel nacional estendido/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str}); E=E[E.mun!="330455"]
N=pd.read_csv(R+"NJ_natureza_raizes_ext.csv",dtype=str); m=dict(zip(N.raiz,N.grupo)); m["PROPRIO"]="MUNIC"; E["gA"]=E.A.map(m); E["gB"]=E.B.map(m)
def amostra(tipo,sfl=False):
    S=E[(E.tipo==tipo)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; S=S[~S.u.isin(o.u)]
    return S[(S.gA=="SFL")&(S.gB=="SFL")] if sfl else S
ctrl=set(P.u.unique())-set(E.u.unique())
def oe_de(S):
    oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); return oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
def painel(S,Pp):
    Tr=Pp[Pp.u.isin(S.u)].merge(S[["u","m0"]],on="u"); Tr["k"]=Tr.t-Tr.m0; oe=oe_de(S)
    if len(oe):
        z=Tr[["u","t"]].reset_index().merge(oe,on="u"); Tr=Tr.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
    C=Pp[Pp.u.isin(ctrl)].copy(); C["k"]=np.nan; X=pd.concat([Tr,C],ignore_index=True)
    for c,(a,b) in {"J":(0,2),"P3":(-3,-1),"Bm":(-12,-4),"Bp":(3,12)}.items(): X[c]=X.k.between(a,b).astype(float)
    return X
def est(X,y,regs,nome,gs=None):
    w=X.estoque.values.astype(float); gs=gs or [pd.factorize(X.u)[0],pd.factorize(X.t)[0]]
    r,G=fe_ols(np.asarray(y,float),X[regs].values,w,gs,X.mun.values,regs); r["teste"]=nome; r["clusters"]=G; r["unid_trat"]=X[X.k.notna()].u.nunique()
    print("\n"+nome, "| unidades tratadas",r.unid_trat.iloc[0],"| clusters",G); print(r[["coef","ep","p"]].round(3).to_string()); return r
AM={"TT":lambda:amostra("TT"),"PT":lambda:amostra("PT"),"TP":lambda:amostra("TP"),"TT_SFL":lambda:amostra("TT",True)}
T=sys.argv[1]; out=[]; regs=["J","P3","Bm","Bp"]
if T in ("M1","M2a"):
    M=pd.read_csv(f"{D}/05b. Painel nacional estendido/mec_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str})
    Pp=P.merge(M,on=["CO_UNIDADE","t"],how="left").fillna({"n_t":0,"n_prot":0,"entr":0})
    for nm,f in AM.items():
        X=painel(f(),Pp)
        if T=="M1":
            Xl=X[X.n_t>0]; out.append(est(Xl,np.log(Xl.n_t),regs,f"M1 log_est {nm} (exclui n_t=0: {(X.n_t==0).mean():.3%})"))
            out.append(est(X,100*X.entr/X.estoque,regs,f"M1 entrada {nm}"))
        else:
            Xl=X[X.n_t>0]; out.append(est(Xl,100*Xl.n_prot/Xl.n_t,regs,f"M2a prop_protegido {nm}"))
if T=="M2b":
    C=pd.read_csv(f"{D}/05b. Painel nacional estendido/mec_classe_celulas.csv.gz",dtype={"CO_UNIDADE":str}); C=C[C.cl.isin([0,2])]
    C=C.merge(P[["u","CO_UNIDADE","mun"]].drop_duplicates("u"),on="CO_UNIDADE"); C["prot"]=(C.cl==0).astype(float); C=C.rename(columns={"est":"estoque"})
    for nm,f in AM.items():
        S=f(); X=painel(S,C)
        for c in regs: X[c+"_prot"]=X[c]*X.prot
        gs=[pd.factorize(X.u.astype(str)+"_"+X.cl.astype(str))[0],pd.factorize(X.t.astype(str)+"_"+X.cl.astype(str))[0]]
        rr=regs+[c+"_prot" for c in regs]
        k1=X[X.k==-1].groupby("cl").estoque.sum().to_dict(); r=est(X,100*X.n_sai/X.estoque,rr,f"M2b {nm} (J = sem vinculo; J_prot = protegido - sem vinculo) estoque k-1 {k1}",gs); out.append(r)
pd.concat(out).to_csv(R+f"MC_EXT_{T}.csv",encoding="utf-8-sig")
