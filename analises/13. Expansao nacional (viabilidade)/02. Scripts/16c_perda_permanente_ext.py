"""09 R3: replica 16_perda_permanente.py (05_PRE_REGISTRO) na janela estendida 05b, com amostra SFL. Calculo das celulas vetorizado (mesmas definicoes)."""
import sys,os,glob,time,pandas as pd,numpy as np
T0=time.time(); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from fe_nac import fe_ols
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"; O=f"{D}/05b. Painel nacional estendido"
CACHE=f"{O}/perda_celulas.csv.gz"
if not os.path.exists(CACHE):
    fr=[]
    for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
        ym=os.path.basename(f)[4:10]; x=pd.read_csv(f,sep=";",dtype=str,usecols=["CO_UNIDADE","CO_PROFISSIONAL_SUS"]); x["t"]=int(ym[:4])*12+int(ym[4:])-1; fr.append(x.drop_duplicates())
    x=pd.concat(fr); x["uc"]=x.CO_UNIDADE.astype("category"); cats=x.uc.cat.categories; u=x.uc.cat.codes.values.astype(np.int64)
    p=pd.factorize(x.CO_PROFISSIONAL_SUS)[0].astype(np.int64); t=x.t.values; key=u*10**8+p; NU=len(cats); Ts=np.unique(t)
    K={tt:np.sort(key[t==tt]) for tt in Ts}; PSs={tt:np.unique(p[t==tt]) for tt in Ts}; U={tt:u[t==tt] for tt in Ts}; Pp={tt:p[t==tt] for tt in Ts}; KK={tt:key[t==tt] for tt in Ts}
    rows=[]
    for i in range(1,len(Ts)):
        tt=Ts[i]; h=Ts[i-1]; sai=~np.isin(KK[h],K[tt],assume_unique=True); uu=U[h]; d=dict(t=tt)
        cols={}
        for hz in (6,12):
            if tt+hz in PSs:
                em=np.isin(Pp[h],PSs[tt+hz]); cols[f"esf{hz}"]=np.bincount(uu,weights=sai&em,minlength=NU); cols[f"fora{hz}"]=np.bincount(uu,weights=sai&~em,minlength=NU)
            else: cols[f"esf{hz}"]=np.full(NU,np.nan); cols[f"fora{hz}"]=np.full(NU,np.nan)
        ok=np.nonzero(np.bincount(uu,minlength=NU))[0]
        a=pd.DataFrame({c:v[ok] for c,v in cols.items()}); a["CO_UNIDADE"]=cats[ok]; a["t"]=tt; rows.append(a)
    pd.concat(rows).to_csv(CACHE,index=False,compression="gzip"); print("cache",round(time.time()-T0)); raise SystemExit
K=pd.read_csv(CACHE,dtype={"CO_UNIDADE":str})
P0=pd.read_csv(f"{O}/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str},usecols=["u","estoque","n_sai","t","CO_UNIDADE","mun"])
E0=pd.read_csv(f"{O}/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str})
N=pd.read_csv(R+"NJ_natureza_raizes_ext.csv",dtype=str); GR=dict(zip(N.raiz,N.grupo))
def monta(P,E,tipo):
    sfl=tipo=="SFL"; tp="TT" if sfl else tipo
    S=E[(E.tipo==tp)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; S=S[~S.u.isin(o.u)]
    if sfl: S=S[(S.A.map(GR)=="SFL")&(S.B.map(GR)=="SFL")]
    ctrl=set(P.u.unique())-set(E.u.unique())
    Tr=P[P.u.isin(S.u)].merge(S[["u","m0"]],on="u"); Tr["k"]=Tr.t-Tr.m0
    oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
    if len(oe):
        z=Tr[["u","t"]].reset_index().merge(oe,on="u"); Tr=Tr.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
    C=P[P.u.isin(ctrl)].copy(); C["k"]=999; X=pd.concat([Tr,C],ignore_index=True)
    X["J"]=X.k.between(0,2).astype(float); X["P3"]=X.k.between(-3,-1).astype(float); X["Bm"]=X.k.between(-12,-4).astype(float); X["Bp"]=X.k.between(3,12).astype(float)
    return X,S
Pm=P0.merge(K,on=["CO_UNIDADE","t"],how="left"); Pm=Pm[Pm.mun!="330455"]; Em=E0[E0.mun!="330455"]
out=[]; tipos=sys.argv[1:] or ["TT","SFL","PT","TP"]
for tipo in tipos:
    X,S=monta(Pm,Em,tipo); res={}
    for c in ["esf6","fora6","esf12","fora12"]:
        Z=X[X[c].notna()]; y=(100*Z[c]/Z.estoque).values; w=Z.estoque.values.astype(float)
        r,G2=fe_ols(y,Z[["J","P3","Bm","Bp"]].values,w,[pd.factorize(Z.u)[0],pd.factorize(Z.t)[0]],Z.mun.values,["J","P3","Bm","Bp"])
        res[c]=r.loc["J"]; out.append(dict(tipo=tipo,medida=c,J=r.loc["J","coef"],ep=r.loc["J","ep"],p=r.loc["J","p"],N=len(Z),tratadas_com_dado=Z[Z.k.between(0,2)].u.nunique()))
    for hz in (6,12):
        f,e=res[f"fora{hz}"].coef,res[f"esf{hz}"].coef
        print(f"{tipo} h={hz}: J fora={f:.2f} (p {res[f'fora{hz}'].p:.3f}) | J em alguma ESF={e:.2f} (p {res[f'esf{hz}'].p:.3f}) | parte fora = {f/(f+e):.0%} | tratadas c/ dado {Z[Z.k.between(0,2)].u.nunique()}",flush=True)
    print("CRITERIO R3",tipo,"CUMPRIDO" if res["fora12"].coef>0 and res["fora12"].p<.05 else "NAO CUMPRIDO",round(time.time()-T0),flush=True)
pd.DataFrame(out).to_csv(R+f"EX_PP_perda_permanente_{'_'.join(tipos)}.csv",index=False,encoding="utf-8-sig")
