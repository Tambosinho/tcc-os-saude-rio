"""Verificacoes NAO registradas (robustez) do resultado T->T nacional e da comparabilidade com o Rio.
Uso: python3 12_verificacao.py semPeso | rioAuto | loo INI FIM"""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(__file__)); from fe_nac import fe_ols
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"
P0=pd.read_csv(f"{D}/05. Painel nacional/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str})
E0=pd.read_csv(f"{D}/05. Painel nacional/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str})
def monta(P,E,tipo="TT",excl_mun=None):
    S=E[(E.tipo==tipo)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; S=S[~S.u.isin(o.u)]
    if excl_mun is not None: S=S[S.mun!=excl_mun]
    ctrl=set(P.u.unique())-set(E.u.unique())
    Tr=P[P.u.isin(S.u)].merge(S[["u","m0"]],on="u"); Tr["k"]=Tr.t-Tr.m0
    oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
    if len(oe):
        z=Tr[["u","t"]].reset_index().merge(oe,on="u"); Tr=Tr.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
    C=P[P.u.isin(ctrl)].copy(); C["k"]=999; X=pd.concat([Tr,C],ignore_index=True)
    X["J"]=X.k.between(0,2).astype(float); X["P3"]=X.k.between(-3,-1).astype(float); X["Bm"]=X.k.between(-12,-4).astype(float); X["Bp"]=X.k.between(3,12).astype(float)
    return X,S
def est(X,peso=True):
    y=(100*X.n_sai/X.estoque).values; w=X.estoque.values.astype(float) if peso else np.ones(len(X))
    r,G=fe_ols(y,X[["J","P3","Bm","Bp"]].values,w,[pd.factorize(X.u)[0],pd.factorize(X.t)[0]],X.mun.values,["J","P3","Bm","Bp"]); return r,G
m=sys.argv[1]
if m=="semPeso":
    X,S=monta(P0[P0.mun!="330455"],E0[E0.mun!="330455"]); r,G=est(X,False); print(r.round(3)); r.assign(teste="TT sem peso").to_csv(R+"V_semPeso.csv",encoding="utf-8-sig")
if m=="rioAuto":
    for tipo in ["TT","PT","TP"]:
        X,S=monta(P0[P0.mun=="330455"],E0[E0.mun=="330455"],tipo)
        if S.u.nunique()==0: print(tipo,"sem eventos"); continue
        # no Rio todas as unidades tem cluster unico (municipio): agrupa por unidade
        y=(100*X.n_sai/X.estoque).values; w=X.estoque.values.astype(float)
        r,G=fe_ols(y,X[["J","P3","Bm","Bp"]].values,w,[pd.factorize(X.u)[0],pd.factorize(X.t)[0]],X.u.values,["J","P3","Bm","Bp"])
        print(tipo,"unidades tratadas",S.u.nunique(),"blocos",S.bloco.nunique(),"meses",sorted(set(f"{t//12}-{t%12+1:02d}" for t in S.m0)),"cluster=unidade",G); print(r.round(3))
        r.assign(teste=f"Rio deteccao automatica {tipo}").to_csv(R+f"V_rioAuto_{tipo}.csv",encoding="utf-8-sig")
if m=="loo":
    P=P0[P0.mun!="330455"]; E=E0[E0.mun!="330455"]; _,S=monta(P,E); muns=sorted(S.mun.unique()); a,b=int(sys.argv[2]),int(sys.argv[3]); out=[]
    for mu in muns[a:b]:
        X,_=monta(P,E,excl_mun=mu); r,G=est(X); out.append(dict(mun_excluido=mu,J=r.loc["J","coef"],ep=r.loc["J","ep"],p=r.loc["J","p"])); print(mu,round(r.loc["J","coef"],2),round(r.loc["J","p"],4),flush=True)
    pd.DataFrame(out).to_csv(R+f"V_loo_{a}_{b}.csv",index=False,encoding="utf-8-sig"); print("n mun",len(muns))
