"""09_PRE_REGISTRO_REPLICACAO_ESTENDIDA.md R1 (codigo do 15, dados 05b). 04_PRE_REGISTRO_PLACEBO_MS.md: saida de quem muda de empregador (A) vs. placebo (Ministerio da Saude) na mesma unidade e mes."""
import pandas as pd, numpy as np, glob, os, sys, time
sys.path.insert(0,os.path.dirname(__file__)); from fe_nac import fe_ols
T0=time.time(); D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"; MS="00394544"
P=pd.read_csv(f"{D}/05b. Painel nacional estendido/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str},usecols=["u","CO_UNIDADE","mun"]).drop_duplicates("u")
E=pd.read_csv(f"{D}/05b. Painel nacional estendido/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str}); E=E[E.mun!="330455"]
def amostra(tipo):
    S=E[(E.tipo==tipo)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; return S[~S.u.isin(o.u)]
S=pd.concat([amostra(t) for t in ["TT","PT","TP"]]).sort_values("m0").drop_duplicates("u")
oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
ctrl=set(P[P.mun!="330455"].u)-set(E.u)
cache=f"{D}/05b. Painel nacional estendido/celulas_grupo.csv.gz"
if not os.path.exists(cache):
    fr=[]
    for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
        ym=os.path.basename(f)[4:10]; x=pd.read_csv(f,sep=";",dtype=str,usecols=["CO_UNIDADE","CO_PROFISSIONAL_SUS","EMP_RAIZ"]); x["t"]=int(ym[:4])*12+int(ym[4:])-1; fr.append(x.drop_duplicates(["CO_UNIDADE","CO_PROFISSIONAL_SUS"]))
    x=pd.concat(fr); x=x[~x.CO_UNIDADE.str.startswith("330455")]
    x["emp"]=np.where(x.EMP_RAIZ.isna(),"PROPRIO",x.EMP_RAIZ)  # MS mantido como raiz propria
    x["key"]=x.CO_UNIDADE+"|"+x.CO_PROFISSIONAL_SUS
    G={t:g for t,g in x.groupby("t")}; Ts=sorted(G); rows=[]
    print("lendo",round(time.time()-T0))
    for i in range(1,len(Ts)):
        h=G[Ts[i-1]]; sai=~h.key.isin(set(G[Ts[i]].key))
        a=pd.DataFrame(dict(CO_UNIDADE=h.CO_UNIDADE.values,emp=h.emp.values,sai=sai.values)).groupby(["CO_UNIDADE","emp"]).agg(est=("sai","size"),n_sai=("sai","sum")).reset_index(); a["t"]=Ts[i]; rows.append(a)
    C=pd.concat(rows); C.to_csv(cache,index=False,compression="gzip"); print("cache",len(C),round(time.time()-T0))
C=pd.read_csv(cache,dtype={"CO_UNIDADE":str,"emp":str}); C=C.merge(P[["u","CO_UNIDADE","mun"]],on="CO_UNIDADE")
def rodar(Ssub,nome,plac="MS"):
    Tc=C[C.u.isin(Ssub.u)].merge(Ssub[["u","m0","A","B"]],on="u")
    if plac=="MS": Tc["g"]=np.where(Tc.emp==Tc.A,"af",np.where(Tc.emp==MS,"pl",None))
    else: Tc["g"]=np.where(Tc.emp==Tc.A,"af",np.where(~Tc.emp.isin([MS])&(Tc.emp!=Tc.A)&(Tc.emp!=Tc.B),"pl",None))
    Tc=Tc[Tc.g.notna()]; Tc["k"]=Tc.t-Tc.m0
    if len(oe):
        z=Tc[["u","t"]].reset_index().merge(oe,on="u"); Tc=Tc.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
    Tc.loc[~Tc.k.between(-12,12),"k"]=999
    Cc=C[C.u.isin(ctrl)].copy()
    Cc["g"]=np.where(Cc.emp==MS,"pl","af") if plac=="MS" else "af"
    if plac!="MS": Cc=Cc  # placebo 2: controles so no grupo af e pl = proprio/outros
    Cc=Cc.groupby(["u","mun","t","g"],as_index=False)[["est","n_sai"]].sum(); Cc["k"]=999
    Tg=Tc.groupby(["u","mun","t","g","k"],as_index=False)[["est","n_sai"]].sum()
    X=pd.concat([Tg,Cc],ignore_index=True); X["af"]=(X.g=="af").astype(float)
    for c,(a,b) in {"J":(0,2),"P3":(-3,-1),"Bm":(-12,-4),"Bp":(3,12)}.items(): X[c]=X.k.between(a,b).astype(float); X[c+"_af"]=X[c]*X.af
    regs=["J","P3","Bm","Bp","J_af","P3_af","Bm_af","Bp_af"]
    y=100*X.n_sai/X.est; w=X.est.values.astype(float)
    r,G=fe_ols(y.values,X[regs].values,w,[pd.factorize(X.u.astype(str)+X.g)[0],pd.factorize(X.t.astype(str)+X.g)[0]],X.mun.values,regs)
    npl=Tc[(Tc.g=="pl")&(Tc.k==-1)].est.sum(); naf=Tc[(Tc.g=="af")&(Tc.k==-1)].est.sum()
    print(f"\n{nome}: estoque em k=-1 afetado={naf} placebo={npl} unidades tratadas={Tc.u.nunique()} clusters={G}")
    print(r.loc[["J","J_af","P3","P3_af"]].round(3).to_string())
    r["teste"]=nome; r["est_pl_k-1"]=npl; r["est_af_k-1"]=naf; return r
out=[rodar(S,"PRINCIPAL tipos juntos (placebo = Min. Saude)")]
for t in ["TT","PT","TP"]: out.append(rodar(S[S.tipo==t],f"por tipo {t}"))
pd.concat(out).to_csv(R+"EX_PL_placebo_MS.csv",encoding="utf-8-sig"); print(round(time.time()-T0))
