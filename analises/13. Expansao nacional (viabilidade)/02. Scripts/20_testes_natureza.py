"""06_PRE_REGISTRO_NATUREZA_EMPREGADOR.md: N1-N4. Uso: python3 20_testes_natureza.py N1|N2|N3|N4"""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from fe_nac import fe_ols
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"
P=pd.read_csv(f"{D}/05. Painel nacional/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str}); P=P[P.mun!="330455"]
E=pd.read_csv(f"{D}/05. Painel nacional/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str}); E=E[E.mun!="330455"]
N=pd.read_csv(R+"NJ_natureza_raizes.csv",dtype=str); m=dict(zip(N.raiz,N.grupo)); m["PROPRIO"]="MUNIC"; E["gA"]=E.A.map(m); E["gB"]=E.B.map(m)
def amostra(tipo):
    S=E[(E.tipo==tipo)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; return S[~S.u.isin(o.u)]
def painel(S):
    ctrl=set(P.u.unique())-set(E.u.unique())
    Tr=P[P.u.isin(S.u)].merge(S[["u","m0","bloco","gA","gB"]],on="u"); Tr["k"]=Tr.t-Tr.m0
    oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
    if len(oe):
        z=Tr[["u","t"]].reset_index().merge(oe,on="u"); Tr=Tr.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
    C=P[P.u.isin(ctrl)].copy(); C["k"]=np.nan; X=pd.concat([Tr,C],ignore_index=True)
    X["J"]=X.k.between(0,2).astype(float); X["P3"]=X.k.between(-3,-1).astype(float); X["Bm"]=X.k.between(-12,-4).astype(float); X["Bp"]=X.k.between(3,12).astype(float)
    return X
def est(X,regs,nome):
    y=(100*X.n_sai/X.estoque).values; w=X.estoque.values.astype(float)
    r,G=fe_ols(y,X[regs].values,w,[pd.factorize(X.u)[0],pd.factorize(X.t)[0]],X.mun.values,regs)
    r["ic_inf"]=r.coef-1.96*r.ep; r["ic_sup"]=r.coef+1.96*r.ep; r["teste"]=nome; r["clusters"]=G; print("\n"+nome); print(r[["coef","ep","p","ic_inf","ic_sup"]].round(3).to_string()); return r
def resumo(S,col):
    t=S.groupby(col).agg(unidades=("u","nunique"),blocos=("bloco","nunique"),municipios=("mun","nunique")); print(t.to_string()); return t
T=sys.argv[1]; out=[]
if T=="N1":
    S=amostra("TT"); S=S[(S.gA=="SFL")&(S.gB=="SFL")]; S["par"]="SFL>SFL"; t=resumo(S,"par")
    r=est(painel(S),["J","P3","Bm","Bp"],"N1 TT SFL->SFL"); r["unidades"]=t.unidades.iloc[0]; r["blocos"]=t.blocos.iloc[0]; r["municipios"]=t.municipios.iloc[0]; out.append(r)
    print("CRITERIO N1:", "CUMPRIDO" if r.loc["J","coef"]>0 and r.loc["J","p"]<0.05 else "NAO CUMPRIDO")
if T=="N2":
    S=amostra("TT"); S["par"]=np.where((S.gA=="SFL")&(S.gB=="SFL"),"SFL>SFL","demais"); t=resumo(S,"par")
    X=painel(S); X["J_sfl"]=X.J*(X.gA.eq("SFL")&X.gB.eq("SFL")).astype(float)
    r=est(X,["J","J_sfl","P3","Bm","Bp"],"N2 TT: J = demais pares; J_sfl = diferenca SFL->SFL menos demais"); out.append(r)
if T in ("N3","N4"):
    tipo,col=("PT","gB") if T=="N3" else ("TP","gA"); S=amostra(tipo); t=resumo(S,col)
    X=painel(S); regs=[]
    for g in ["SFL","EMP","COOP","PUB"]:
        if g in t.index and t.loc[g,"blocos"]>=5:
            X["J_"+g]=X.J*(X[col]==g); X["P3_"+g]=X.P3*(X[col]==g); regs+=["J_"+g,"P3_"+g]
    r=est(X,regs+["Bm","Bp"],f"{T} {tipo} por natureza ({col})"); out.append(r)
    for g in ["SFL","EMP","COOP"]:
        if "J_"+g in regs:
            from fe_nac import fe_ols as _f
    # diferencas de cada grupo privado contra PUB
    if "J_PUB" in regs:
        for g in ["SFL","EMP","COOP"]:
            if "J_"+g in regs:
                X2=X.copy(); X2["Jall"]=X2[[c for c in regs if c.startswith("J_")]].sum(axis=1)
                Xd=X2.copy(); Xd["Jdif"]=Xd["J_"+g]
                rr=est(Xd,["Jall","Jdif"]+[c for c in regs if c.startswith("P3_")]+["Bm","Bp"]+[c for c in regs if c.startswith("J_") and c not in ("J_PUB","J_"+g)],f"{T} diferenca {g} - PUB (Jall = PUB)")
                out.append(rr.loc[["Jdif"]])
pd.concat(out).to_csv(R+f"NJ_{T}.csv",encoding="utf-8-sig")
