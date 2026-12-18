"""09 R2: codigo do 11 com dados 05b e amostra SFL (TT SFL->SFL). Uso: TT|PT|TP|SFL. Event study mes a mes (k=-12..+12, referencia = meses fora de +-12 e controles) para Rio (datas documentadas) e Brasil (TT, PT, TP).
Uso: python3 11_event_study.py RIO|TT|PT|TP   -> 03. Resultados/ES_<amostra>.csv (coef, ep, IC95, p por k; e J 0..+2 na mesma amostra)"""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(__file__)); from fe_nac import fe_ols
B=os.path.expanduser("~/mnt/TCC/03. Dados"); D=f"{B}/13. Expansao nacional (viabilidade)"; R=f"{D}/03. Resultados/"
A=sys.argv[1]; K=list(range(-12,13))
P=pd.read_csv(f"{D}/05b. Painel nacional estendido/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str})
if A=="RIO":
    P=P[P.mun=="330455"].copy(); u=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/04. Tabelas de apoio (unidades e equipes)/cnes_ap_ano.csv.gz",dtype=str)
    P["CNES"]=P.CO_UNIDADE.str[6:13]; P["ano"]=(P.t//12).astype(str); P=P.merge(u[u.tem_esf=="True"][["ano","CNES","AP_fixa"]],on=["ano","CNES"])
    t3=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv",dtype=str)
    t3["d"]=pd.to_datetime(t3.data_inicio,dayfirst=True); t3["m0"]=t3.d.dt.year*12+t3.d.dt.month-1+(t3.d.dt.day>15).astype(int)
    ev=t3[t3.ano_troca.astype(int)>=2019].groupby("AP").m0.apply(list).to_dict()
    for k in K: P[f"k{k}"]=P.apply(lambda r: float(any(r.t-m==k for m in ev.get(r.AP_fixa,[]))),axis=1)
    P["J"]=P[["k0","k1","k2"]].max(axis=1); P["P3"]=P[["k-3","k-2","k-1"]].max(axis=1)
    P["Bm"]=P[[f"k{k}" for k in range(-12,-3)]].max(axis=1); P["Bp"]=P[[f"k{k}" for k in range(3,13)]].max(axis=1)
    X=P; cl=X.AP_fixa.values
else:
    P=P[P.mun!="330455"]; E=pd.read_csv(f"{D}/05b. Painel nacional estendido/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str}); E=E[E.mun!="330455"]
    TP_=("TT" if A=="SFL" else A); S=E[(E.tipo==TP_)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; S=S[~S.u.isin(o.u)]
    if A=='SFL':
        N=pd.read_csv(R+'NJ_natureza_raizes_ext.csv',dtype=str); GR=dict(zip(N.raiz,N.grupo)); S=S[(S.A.map(GR)=='SFL')&(S.B.map(GR)=='SFL')]
    print('amostra',A,'unidades',S.u.nunique(),'blocos',S.bloco.nunique(),'municipios',S.mun.nunique())
    ctrl=set(P.u.unique())-set(E.u.unique())
    Tr=P[P.u.isin(S.u)].merge(S[["u","m0"]],on="u"); Tr["k"]=Tr.t-Tr.m0
    oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
    if len(oe):
        z=Tr[["u","t"]].reset_index().merge(oe,on="u"); Tr=Tr.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
    C=P[P.u.isin(ctrl)].copy(); C["k"]=999; X=pd.concat([Tr,C],ignore_index=True)
    for k in K: X[f"k{k}"]=(X.k==k).astype(float)
    X["J"]=X.k.between(0,2).astype(float); X["P3"]=X.k.between(-3,-1).astype(float); X["Bm"]=X.k.between(-12,-4).astype(float); X["Bp"]=X.k.between(3,12).astype(float)
    cl=X.mun.values
y=(100*X.n_sai/X.estoque).values; w=X.estoque.values.astype(float); gs=[pd.factorize(X.u)[0],pd.factorize(X.t)[0]]
r,G=fe_ols(y,X[[f"k{k}" for k in K]].values,w,gs,cl,[str(k) for k in K])
from scipy.stats import t as tdist
q=tdist.ppf(0.975,G-1); r["ic_inf"]=r.coef-q*r.ep; r["ic_sup"]=r.coef+q*r.ep; r["k"]=K; r["amostra"]=A; r["clusters"]=G
rj,_=fe_ols(y,X[["J","P3","Bm","Bp"]].values,w,gs,cl,["J","P3","Bm","Bp"]); rj["ic_inf"]=rj.coef-q*rj.ep; rj["ic_sup"]=rj.coef+q*rj.ep
base=np.average(y[(X[[f"k{k}" for k in K]].sum(axis=1)==0).values],weights=w[(X[[f"k{k}" for k in K]].sum(axis=1)==0).values])
r.to_csv(R+f"ES_EXT_{A}.csv",index=False,encoding="utf-8-sig"); rj.assign(amostra=A,clusters=G,base=base).to_csv(R+f"ES_J_EXT_{A}.csv",encoding="utf-8-sig")
print(A,"clusters",G,"base",round(base,2)); print(rj.round(3).to_string()); print(r[["k","coef","ic_inf","ic_sup","p"]].round(2).to_string(index=False))

pre=r[(r.k>=-6)&(r.k<=-1)]; print("PRE-TENDENCIA (algum k -6..-1 com p<0,05/6):","SIM" if (pre.p<0.05/6).any() else "NAO", pre[["k","coef","p"]].round(3).to_dict("records"))
