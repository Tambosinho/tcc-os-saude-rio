"""ADICIONAL NAO LISTADO NO 08 (declarado): T3 e T4 do 03 aplicados a janela estendida 2019-2024 e ao par SFL->SFL. T3 (permanencia em 12 meses) e T4 (permutacao) do 03_PRE_REGISTRO_BATERIA_NACIONAL.md, para TT, PT e TP."""
import pandas as pd, numpy as np, os, sys, glob, time
sys.path.insert(0,os.path.dirname(__file__)); from fe_nac import fe_ols
T0=time.time(); D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"
P=pd.read_csv(f"{D}/05b. Painel nacional estendido/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str}); P=P[P.mun!="330455"]
E=pd.read_csv(f"{D}/05b. Painel nacional estendido/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str}); E=E[E.mun!="330455"]
N=pd.read_csv(R+'NJ_natureza_raizes_ext.csv',dtype=str); GR=dict(zip(N.raiz,N.grupo))
TIPOS=['TT','SFL','PT','TP']
ctrl=set(P.u.unique())-set(E.u.unique())
def amostra(tipo):
    sfl=tipo=='SFL'; tipo='TT' if sfl else tipo
    S=E[(E.tipo==tipo)&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
    o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]
    S=S[~S.u.isin(o.u)]
    if sfl: S=S[(S.A.map(GR)=='SFL')&(S.B.map(GR)=='SFL')]
    oe=E[E.u.isin(S.u)].merge(S[["u","m0"]],on="u",suffixes=("","_s")); oe=oe[oe.m0!=oe.m0_s][["u","m0"]].rename(columns={"m0":"mo"})
    return S,oe
# ---- T3: coortes
if "T3" in sys.argv:
    fr=[]
    for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
        ym=os.path.basename(f)[4:10]; x=pd.read_csv(f,sep=";",dtype=str,usecols=["CO_UNIDADE","CO_PROFISSIONAL_SUS"]); x["t"]=int(ym[:4])*12+int(ym[4:])-1; fr.append(x.drop_duplicates())
    x=pd.concat(fr); x=x[~x.CO_UNIDADE.str.startswith("330455")]
    umap=P.drop_duplicates("u").set_index("CO_UNIDADE").u; x["u"]=x.CO_UNIDADE.map(umap); x=x.dropna(subset=["u"]); x["u"]=x.u.astype(int)
    x["p"]=pd.factorize(x.CO_PROFISSIONAL_SUS)[0]; x["key"]=(x.u.values.astype(np.int64)<<32)|x.p.values.astype(np.int64)
    G={t:g for t,g in x.groupby("t")}; Ts=sorted(G); rows=[]
    for c in Ts:
        if c-1 not in G or c+11 not in G: continue
        h=G[c-1]; ok=np.isin(h.key.values,G[c+11].key.values)
        a=pd.DataFrame(dict(u=h.u.values,ok=ok)).groupby("u").agg(n=("ok","size"),perm=("ok","mean")).reset_index(); a["c"]=c; rows.append(a)
    C=pd.concat(rows); C=C.merge(P.drop_duplicates("u")[["u","mun"]],on="u"); print("coortes",C.c.nunique(),len(C),round(time.time()-T0))
    out=[]
    for tipo in TIPOS:
        S,oe=amostra(tipo); Z=C[C.u.isin(S.u)|C.u.isin(ctrl)].merge(S[["u","m0"]],on="u",how="left")
        Z["E"]=((Z.m0>=Z.c)&(Z.m0<=Z.c+11)).astype(float)
        if len(oe):
            q=Z[["u","c"]].reset_index().merge(oe,on="u"); bad=q[(q.mo>=q.c)&(q.mo<=q.c+11)]["index"].unique(); Z=Z.drop(index=bad)
        r,Gc=fe_ols(100*Z.perm.values,Z[["E"]].values,Z.n.values.astype(float),[pd.factorize(Z.u)[0],pd.factorize(Z.c)[0]],Z.mun.values,["E"])
        base=np.average(100*Z.perm[Z.m0.isna()],weights=Z.n[Z.m0.isna()])
        r["teste"]="T3_perm12"; r["tipo"]=tipo; r["base_perm12_controles"]=base; r["clusters"]=Gc; out.append(r); print(tipo,r.round(3).to_dict("index"),"base",round(base,1))
    pd.concat(out).to_csv(R+"EX_T3_perm12.csv",encoding="utf-8-sig")
# ---- T4: permutacao (efeitos de mes estimados nos controles; unidade demeaned nas tratadas)
if "T4" in sys.argv:
    rng=np.random.default_rng(20261122); out=[]
    Cc=P[P.u.isin(ctrl)]; yc=100*Cc.n_sai/Cc.estoque
    # efeito de mes nos controles com FE de unidade (1 passada iterativa)
    from fe_nac import demean
    gu=pd.factorize(Cc.u)[0]; gt=Cc.t.values
    mu_u=np.bincount(gu,weights=Cc.estoque*yc)/np.bincount(gu,weights=Cc.estoque)
    res=yc.values-mu_u[gu]; mt=pd.Series(res).groupby(gt).apply(lambda s: np.average(s,weights=Cc.estoque.values[s.index]))
    for tipo in TIPOS:
        S,oe=amostra(tipo); Tr=P[P.u.isin(S.u)].merge(S[["u","m0","bloco"]],on="u")
        if len(oe):
            z=Tr[["u","t"]].reset_index().merge(oe,on="u"); Tr=Tr.drop(index=z[(z.t-z.mo).abs()<=12]["index"].unique())
        Tr=Tr.reset_index(drop=True); y=(100*Tr.n_sai/Tr.estoque).values-mt.reindex(Tr.t).values; w=Tr.estoque.values.astype(float); gu=pd.factorize(Tr.u)[0]
        def est(m0):
            k=Tr.t.values-m0
            X=np.column_stack([(k>=0)&(k<=2),(k>=-3)&(k<=-1),(k>=-12)&(k<=-4),(k>=3)&(k<=12)]).astype(float)
            Z=np.column_stack([y,X]); sw=np.bincount(gu,weights=w)
            for j in range(Z.shape[1]): Z[:,j]-=(np.bincount(gu,weights=w*Z[:,j])/sw)[gu]
            Xt=Z[:,1:]; return np.linalg.lstsq(Xt*np.sqrt(w)[:,None],Z[:,0]*np.sqrt(w),rcond=None)[0][0]
        real=est(Tr.m0.values)
        blocos=Tr.bloco.unique(); fake=[]
        for b in range(999):
            fm=dict(zip(blocos,rng.integers(2019*12+6,2024*12+10,len(blocos)))); fake.append(est(Tr.bloco.map(fm).values))
        fake=np.array(fake); p=(1+(fake>=real).sum())/1000
        pd.DataFrame(dict(tipo=tipo,J_falso=fake,J_real=real)).to_csv(R+f"EX_T4_falsos_{tipo}.csv",index=False); out.append(dict(tipo=tipo,J_real_aprox=real,p_perm=p,media_falsos=fake.mean(),p95_falsos=np.percentile(fake,95),blocos=len(blocos)))
        print(tipo,"J real (aprox.)",round(real,2),"p perm",p,"media falsos",round(fake.mean(),2),round(time.time()-T0))
    pd.DataFrame(out).to_csv(R+"EX_T4_permutacao.csv",index=False,encoding="utf-8-sig")
