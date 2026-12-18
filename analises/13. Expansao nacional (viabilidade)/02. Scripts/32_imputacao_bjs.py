"""12_PRE_REGISTRO_ESTIMADOR_IMPUTACAO: imputacao (Borusyak, Jaravel e Spiess). Uso: python3 32_imputacao_bjs.py TT|PT|TP|SFL"""
import sys,os,time,numpy as np,pandas as pd
T0=time.time(); here=os.path.dirname(os.path.abspath(__file__)); arg=sys.argv[1]
src=open(os.path.join(here,"25_extensao_testes.py")).read().split("regs=[")[0]; exec(src)
S=amostra("TT") if arg=="SFL" else amostra(arg)
if arg=="SFL": S=S[(S.gA=="SFL")&(S.gB=="SFL")]
X=painel(S).reset_index(drop=True); X["y"]=100*X.n_sai/X.estoque; X["w"]=X.estoque.astype(float)
TW={"TT":5.674,"PT":5.506,"TP":6.974,"SFL":6.910}[arg]
def fe(Om):
    ui=pd.factorize(Om.u)[0]; ti=pd.factorize(Om.t)[0]; y=Om.y.values; w=Om.w.values; a=np.zeros(ui.max()+1); l=np.zeros(ti.max()+1)
    sw_u=np.bincount(ui,weights=w); sw_t=np.bincount(ti,weights=w)
    for it in range(500):
        l_new=np.bincount(ti,weights=w*(y-a[ui]))/sw_t; a_new=np.bincount(ui,weights=w*(y-l_new[ti]))/sw_u
        d=max(np.abs(a_new-a).max(),np.abs(l_new-l).max()); a,l=a_new,l_new
        if d<1e-9: break
    return pd.Series(a,index=pd.factorize(Om.u)[1]),pd.Series(l,index=pd.factorize(Om.t)[1]),it
if os.environ.get("CHECK"):
    tr=X.k.notna(); Om=X[(~tr)|(X.k<=-4)]; a,l,it=fe(Om); r=Om.y-Om.u.map(a)-Om.t.map(l)
    print("VERIFICACAO iter",it,"max|soma w*res| por mes",round((Om.w*r).groupby(Om.t).sum().abs().max(),6),"por unidade",round((Om.w*r).groupby(Om.u).sum().abs().max(),6)); sys.exit()
def roda(incl_pos,nome,B=2000,seed=20261123):
    tr=X.k.notna(); om=(~tr)|(X.k<=-4)
    if incl_pos: om=om|(X.k>12)
    a,l,it=fe(X[om]); T=X[tr&(X.k>=-3)&(X.k<=12)].copy()
    T["a"]=T.u.map(a); T["l"]=T.t.map(l); sem=T[T.a.isna()].u.nunique(); T=T.dropna(subset=["a","l"])
    T["tau"]=T.y-T.a-T.l; T["jan"]=np.select([T.k.between(0,2),T.k.between(-3,-1),T.k.between(3,12)],["J","P3","Bp"],"x")
    agg=T.assign(wt=T.w*T.tau).groupby(["mun","jan"])[["wt","w"]].sum().unstack(fill_value=0)
    est={j:agg["wt"][j].sum()/agg["w"][j].sum() for j in ["J","P3","Bp"]}
    rng=np.random.default_rng(seed); muns=agg.index.values; bs={j:[] for j in est}
    for _ in range(B):
        s=rng.integers(0,len(muns),len(muns))
        for j in est: bs[j].append(agg["wt"][j].values[s].sum()/agg["w"][j].values[s].sum())
    ic={j:np.percentile(bs[j],[2.5,97.5]) for j in est}
    print(f"{nome}: iter {it} | tratadas sem linha em Omega0: {sem} | unidades {T.u.nunique()} municipios {len(muns)}")
    for j in ["J","P3","Bp"]: print(f"  {j}_imp {est[j]:+.2f} IC95 [{ic[j][0]:+.2f}, {ic[j][1]:+.2f}]")
    dif=(est['J']-TW)/TW; print(f"  J_TWFE {TW:+.2f} | diferenca {dif:+.0%}")
    return [dict(amostra=arg,omega=nome,janela=j,est=est[j],ic_inf=ic[j][0],ic_sup=ic[j][1],J_TWFE=TW,dif_pct=dif if j=="J" else np.nan,unidades=T.u.nunique(),municipios=len(muns),sem_omega0=sem) for j in est]
out=roda(False,"principal (Omega0 = controles + tratadas k<=-4)")
J=[r for r in out if r["janela"]=="J"][0]; print("CRITERIO",arg,"CUMPRIDO" if (J["est"]>0 and J["ic_inf"]>0) else "NAO CUMPRIDO", "| usar J_imp no texto" if abs(J["dif_pct"])>0.5 else "")
out+=roda(True,"secundario (Omega0 inclui tratadas k>12)")
pd.DataFrame(out).to_csv(R+f"EX_IMP_{arg}.csv",index=False,encoding="utf-8-sig"); print(round(time.time()-T0),"s")
