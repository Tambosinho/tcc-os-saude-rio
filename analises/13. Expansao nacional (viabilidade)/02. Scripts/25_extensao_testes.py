"""08_PRE_REGISTRO_EXTENSAO.md: E1 (bateria J por tipo), E2 (N1 SFL->SFL; tambem so eventos novos), E3 (N2). Janela 2019-03..2024-12."""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from fe_nac import fe_ols
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"; O=f"{D}/05b. Painel nacional estendido"
P=pd.read_csv(f"{O}/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str},usecols=["u","estoque","n_sai","t","CO_UNIDADE","mun"]); P=P[P.mun!="330455"]
E=pd.read_csv(f"{O}/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str}); E=E[E.mun!="330455"]
N=pd.read_csv(R+"NJ_natureza_raizes_ext.csv",dtype=str); m=dict(zip(N.raiz,N.grupo)); m["PROPRIO"]="MUNIC"; E["gA"]=E.A.map(m).fillna("ND"); E["gB"]=E.B.map(m).fillna("ND")
NOVO=2022*12+10-1
def amostra(tipo):
    S=E[(E.tipo==tipo)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; return S[~S.u.isin(o.u)]
ctrl=set(P.u.unique())-set(E.u.unique())
def painel(S):
    Tr=P[P.u.isin(S.u)].merge(S[["u","m0","gA","gB"]],on="u"); Tr["k"]=Tr.t-Tr.m0
    oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
    if len(oe):
        z=Tr[["u","t"]].reset_index().merge(oe,on="u"); Tr=Tr.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
    C=P[P.u.isin(ctrl)].copy(); C["k"]=np.nan; X=pd.concat([Tr,C],ignore_index=True)
    for c,(a,b) in {"J":(0,2),"P3":(-3,-1),"Bm":(-12,-4),"Bp":(3,12)}.items(): X[c]=X.k.between(a,b).astype(float)
    return X
def est(X,regs,nome,S):
    y=(100*X.n_sai/X.estoque).values; w=X.estoque.values.astype(float)
    r,G=fe_ols(y,X[regs].values,w,[pd.factorize(X.u)[0],pd.factorize(X.t)[0]],X.mun.values,regs)
    r["teste"]=nome; r["clusters"]=G; r["unidades"]=S.u.nunique(); r["blocos"]=S.bloco.nunique(); r["municipios"]=S.mun.nunique()
    print(f"\n{nome} | unidades {S.u.nunique()} blocos {S.bloco.nunique()} municipios {S.mun.nunique()} clusters {G}"); print(r[["coef","ep","p"]].round(3).to_string()); return r
regs=["J","P3","Bm","Bp"]; out=[]
for tp in ["TT","PT","TP"]:
    S=amostra(tp); r=est(painel(S),regs,f"E1 {tp}",S); out.append(r); print("CRITERIO E1",tp,"CUMPRIDO" if r.loc["J","coef"]>0 and r.loc["J","p"]<.05 else "NAO CUMPRIDO")
S=amostra("TT"); Ss=S[(S.gA=="SFL")&(S.gB=="SFL")]
r=est(painel(Ss),regs,"E2 TT SFL->SFL (janela toda)",Ss); out.append(r); print("CRITERIO E2","CUMPRIDO" if r.loc["J","coef"]>0 and r.loc["J","p"]<.05 else "NAO CUMPRIDO")
Sn=Ss[Ss.m0>NOVO]
if Sn.bloco.nunique()>=5: out.append(est(painel(Sn),regs,"E2b TT SFL->SFL so eventos novos (m0>2022-10)",Sn))
else: print("E2b: menos de 5 blocos novos:",Sn.bloco.nunique())
X=painel(S); X["J_sfl"]=X.J*(X.gA.eq("SFL")&X.gB.eq("SFL")).astype(float)
out.append(est(X,["J","J_sfl","P3","Bm","Bp"],"E3 TT: J = demais pares; J_sfl = SFL->SFL menos demais",S))
print("\npares TT na amostra:",(S.gA+">"+S.gB).value_counts().head(10).to_dict())
pd.concat(out).to_csv(R+"EX_extensao.csv",encoding="utf-8-sig")
