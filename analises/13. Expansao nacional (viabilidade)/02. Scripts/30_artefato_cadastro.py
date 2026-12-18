"""10 + 10a: artefato de cadastro na transicao k=0 (PF por pessoa). Uso: python3 30_artefato_cadastro.py [so_poa]"""
import pandas as pd, numpy as np, os, sys
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"; O=f"{D}/05b. Painel nacional estendido"; F=f"{D}/08. PF teste 10"
ESF={"225142","223565"}; UFC={"21":"MA","23":"CE","24":"RN","26":"PE","29":"BA","33":"RJ","35":"SP","43":"RS"}
PARES={24233:["CE"],24238:["SP"],24239:["SP"],24240:["CE","RS"],24249:["SP"],24250:["CE","RS"],24271:["CE","PE","BA"],24277:["CE","SP"],24278:["RS"],24292:["RJ"],24294:["CE","BA","SP"],24296:["MA","RN"]}
if len(sys.argv)>1 and sys.argv[1]=="so_poa": PARES={24278:["RS"]}
E=pd.read_csv(f"{O}/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str}); E=E[E.mun!="330455"]
S=E[(E.tipo=="TT")&(E.tam_bloco>=3)].sort_values("m0").drop_duplicates("u")
o=E.merge(S[["u","m0"]],on="u",suffixes=("","_s")); o=o[(o.m0!=o.m0_s)&((o.m0-o.m0_s).abs()<=12)]; S=S[~S.u.isin(o.u)]
P=pd.read_csv(f"{O}/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str},usecols=["CO_UNIDADE","t","estoque","n_sai","mun"])
evu=set(pd.read_csv(f"{O}/eventos_blocos.csv",dtype={"CO_UNIDADE":str}).CO_UNIDADE); ctrl=set(P.CO_UNIDADE)-evu
ym=lambda t: f"{str(t//12)[2:]}{t%12+1:02d}"
def taxa(a,b):
    a0=a[a.CBO.isin(ESF)][["CO_UNIDADE","P"]].drop_duplicates()
    b_esf=set(zip(*[b[b.CBO.isin(ESF)][c] for c in ["CO_UNIDADE","P"]])); b_any=set(zip(b.CO_UNIDADE,b.P))
    outros=a[["CO_UNIDADE","P"]].drop_duplicates().groupby("P").CO_UNIDADE.nunique()
    k=list(zip(a0.CO_UNIDADE,a0.P)); a0["s1"]=[x not in b_esf for x in k]; a0["s2"]=[x not in b_any for x in k]
    a0["s2_multi"]=a0.s2 & (a0.P.map(outros).fillna(1)>1)
    return a0.groupby("CO_UNIDADE").agg(est=("P","size"),s1=("s1","sum"),s2=("s2","sum"),s2m=("s2_multi","sum")).reset_index()
rows=[]
for m0,ufs in PARES.items():
    for uf in ufs:
        fa,fb=f"{F}/pf_{uf}{ym(m0-1)}.csv.gz",f"{F}/pf_{uf}{ym(m0)}.csv.gz"
        if not (os.path.exists(fa) and os.path.exists(fb)): print("FALTA",uf,m0); continue
        a=pd.read_csv(fa,sep=";",dtype=str); b=pd.read_csv(fb,sep=";",dtype=str); t=taxa(a,b)
        tr=set(S[(S.m0==m0)&(S.mun.str[:2].map(UFC)==uf)].CO_UNIDADE)
        t["grupo"]=np.where(t.CO_UNIDADE.isin(tr),"trat",np.where(t.CO_UNIDADE.isin(ctrl)&~t.CO_UNIDADE.str.startswith("330455"),"ctrl",None))
        t=t[t.grupo.notna()].copy(); t["m0"]=m0; t["uf"]=uf; t["mun"]=t.CO_UNIDADE.str[:6]
        pm=P[P.t==m0][["CO_UNIDADE","estoque","n_sai"]]; t=t.merge(pm,on="CO_UNIDADE",how="left"); rows.append(t)
X=pd.concat(rows); X.to_csv(R+"EX_ART_unidades.csv.gz",index=False,compression="gzip")
def excesso(X):
    c=X[X.grupo=="ctrl"].groupby(["m0","uf"])[["est","s1","s2"]].sum(); c["r1"]=c.s1/c.est; c["r2"]=c.s2/c.est
    T=X[X.grupo=="trat"].merge(c[["r1","r2"]].reset_index(),on=["m0","uf"])
    est=T.est.sum(); b1=100*(T.s1.sum()-(T.r1*T.est).sum())/est; b2=100*(T.s2.sum()-(T.r2*T.est).sum())/est
    return b1,b1-b2,b2,est
def boot(X,B=2000,seed=20261123):
    rng=np.random.default_rng(seed); Tr=X[X.grupo=="trat"]; Ct=X[X.grupo=="ctrl"]; muns=Tr.mun.unique(); g={m:Tr[Tr.mun==m] for m in muns}; out=[]
    for _ in range(B):
        sm=rng.choice(muns,len(muns)); out.append(excesso(pd.concat([Ct]+[g[m] for m in sm]))[2])
    return np.percentile(out,[2.5,97.5])
def relata(X,nome):
    b,a,c,est=excesso(X); Tr=X[X.grupo=="trat"]
    lo,hi=boot(X) if Tr.mun.nunique()>1 else (np.nan,np.nan)
    ct=X[X.grupo=="ctrl"]; r3t=Tr.s2m.sum()/max(Tr.s2.sum(),1); r3c=ct.s2m.sum()/max(ct.s2.sum(),1)
    pan=Tr.dropna(subset=["estoque"]); r5=100*(pan.n_sai.sum()/pan.estoque.sum()-pan.s1.sum()/pan.est.sum())
    print(f"\n{nome}: unidades trat {Tr.CO_UNIDADE.nunique()} municipios {Tr.mun.nunique()} estoque trat {est} | controles {ct.CO_UNIDADE.nunique()}")
    print(f"  S1 trat {100*Tr.s1.sum()/est:.1f}% | S2 trat {100*Tr.s2.sum()/est:.1f}% | S1 ctrl {100*ct.s1.sum()/ct.est.sum():.1f}% | S2 ctrl {100*ct.s2.sum()/ct.est.sum():.1f}%")
    print(f"  excesso bruto {b:.2f} pp | excesso artefato (recodificacao) {a:.2f} pp ({a/b:.0%} do bruto) | excesso corrigido {c:.2f} pp IC95 [{lo:.2f}, {hi:.2f}]")
    print(f"  R-3 saidas reais com outro vinculo em t-1: trat {r3t:.1%} vs ctrl {r3c:.1%} | R-5 painel - S1 (trat): {r5:+.2f} pp ({r5/b:.0%} do bruto)")
    print("  CRITERIO:", "CUMPRIDO" if (a<0.5*b and lo>0) else "NAO CUMPRIDO")
    return dict(amostra=nome,unid=Tr.CO_UNIDADE.nunique(),mun=Tr.mun.nunique(),est=est,S1_trat=100*Tr.s1.sum()/est,S2_trat=100*Tr.s2.sum()/est,S1_ctrl=100*ct.s1.sum()/ct.est.sum(),S2_ctrl=100*ct.s2.sum()/ct.est.sum(),bruto=b,artefato=a,corrigido=c,ic_inf=lo,ic_sup=hi,r3_trat=r3t,r3_ctrl=r3c,r5=r5)
res=[relata(X,"TODOS os pares disponiveis" if len(PARES)>1 else "R-1 Porto Alegre 2023-03")]
if len(PARES)>1:
    res.append(relata(X[~((X.m0==24278)&(X.uf=="RS"))],"R-2 sem Porto Alegre 2023-03"))
    poa=X[(X.m0==24278)&(X.uf=="RS")]; res.append(relata(poa,"R-1 Porto Alegre 2023-03"))
pd.DataFrame(res).to_csv(R+f"EX_ART_resultado{'_poa' if len(PARES)==1 else ''}.csv",index=False,encoding="utf-8-sig")
