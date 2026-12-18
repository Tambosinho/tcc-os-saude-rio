"""00_PROTOCOLO_VIOLENCIA_TERRITORIO.md (md5 0858384a...): V1, V1b, V1c, V2, V3."""
import os, sys, time, pickle, numpy as np, pandas as pd
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); D=f"{B}/14. Rio - frentes de valor/05. Violencia"; OUT=f"{D}/02. Resultados"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
M=f"{B}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}
S0,S1=seq(201806),seq(202306); CACHE="/tmp/cn/viol_E.pkl"
if os.path.exists(CACHE): E,APU,ESFP=pickle.load(open(CACHE,"rb"))
else:
    c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro(); c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
    ESF={"225142","223565"}; E={};APU={};ESFP={}
    for s in range(S0,S1+1):
        ym=ym_(s); f=pd.read_csv(f"{M}/pf_rio_{ym}.csv.gz",dtype=str,keep_default_na=False,usecols=["CNES","CPF_PROF","CBO","VINCULAC"])
        f["CNES_u"]=f.CNES.replace(REC); u=cesf[cesf.ano==str(ym//100)].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa; f["AP"]=f.CNES_u.map(u)
        e=f[f.AP.notna()&f.CBO.isin(ESF)&~f.VINCULAC.str[:2].eq("05")].drop_duplicates(["CPF_PROF","CNES_u"])
        E[s]=e.groupby("CNES_u").CPF_PROF.apply(set).to_dict(); APU[s]=u.to_dict(); ESFP[s]=e.groupby("CPF_PROF").CNES_u.apply(set).to_dict()
    os.makedirs("/tmp/cn",exist_ok=True); pickle.dump((E,APU,ESFP),open(CACHE,"wb"))
print("lido",round(time.time()-T0),flush=True)
X=pd.read_csv(f"{OUT}/V_exposicao_unidade.csv",dtype={"CNES_u":str}).set_index("CNES_u")
for v in ["tx_lv","tx_mdip","lv_km2"]: X["p_"+v]=X[v].rank(pct=True)
X["terc"]=pd.cut(X.p_tx_lv,[0,1/3,2/3,1],labels=["T1 baixa","T2","T3 alta"])
# rotatividade de base por unidade
rows=[]
for s in range(S0+1,S1-2):
    p=s-1
    for u,st in E[p].items():
        ap=APU[p].get(u)
        if ap is None or any(s-3<=t<=s+5 for t in trs.get(ap,[])): continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); rows.append((u,len(st),len(st-fica)))
R=pd.DataFrame(rows,columns=["u","est","sai"]).groupby("u").sum(); X["rot_base"]=100*R.sai/R.est; X["est_base"]=R.est
# unidade x troca
ut=[]
for _,t in TR.iterrows():
    s=t.s0; p=s-1
    for u,st in E[p].items():
        if APU[p].get(u)!=t.AP or len(st)<3: continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); ut.append(dict(troca=t.troca,AP=t.AP,u=u,est=len(st),sai=len(st-fica)))
U=pd.DataFrame(ut); U["saida"]=100*U.sai/U.est; U=U.join(X,on="u"); U=U[U.rot_base.notna()&U.p_tx_lv.notna()].copy(); U["exc"]=U.saida-U.rot_base
print(f"unidade-troca: {len(U)} | trocas {U.troca.nunique()} | excesso medio ponderado {np.average(U.exc,weights=U.est):.1f} pp")
def slope(d,x,fe=True):
    w=d.est.values; y=d.exc.values; xx=d[x].values
    if fe:
        g=d.troca.values; df=pd.DataFrame(dict(g=g,w=w,y=y,x=xx,wy=w*y,wx=w*xx)); s=df.groupby("g")[["w","wy","wx"]].transform("sum")
        y=y-s.wy/s.w; xx=xx-s.wx/s.w
    else: xx=xx-np.average(xx,weights=w); y=y-np.average(y,weights=w)
    return float(np.sum(w*xx*y)/np.sum(w*xx*xx))
rng=np.random.default_rng(20261123); trocas=U.troca.unique(); G={k:U[U.troca==k] for k in trocas}
def boot(fun,n=2000):
    r=[]
    for i in range(n):
        sm=rng.choice(trocas,len(trocas)); d=pd.concat([G[k].assign(troca=f"{k}#{j}") for j,k in enumerate(sm)])
        try: r.append(fun(d))
        except ZeroDivisionError: pass
    return np.nanpercentile(r,[2.5,97.5])
res=[]
def teste(nome,x,d=None,fe=True,regra=True):
    d=U if d is None else d; b=slope(d,x,fe); lo,hi=boot(lambda z: slope(z if d is U else z[z.CISP!=1],x,fe)) if d is U or True else (np.nan,np.nan)
    v=("SUPORTADA" if (b>=6 and lo>0) else "SINAL SEM PRECISAO" if b>0 and lo<=0 and b>=6 else "NAO SUPORTADA") if regra else "-"
    print(f"{nome:42s} inclinacao {b:+6.2f} pp  IC95 [{lo:+.2f}, {hi:+.2f}]  {v}"); res.append(dict(teste=nome,inclinacao=round(b,2),ic_lo=round(lo,2),ic_hi=round(hi,2),veredito=v))
print("\n== V1 / V1b / V1c (excesso unidade-troca ~ percentil de violencia, peso estoque, bootstrap por troca)")
teste("V1 letalidade violenta (EF troca)","p_tx_lv")
teste("V1b mortes por intervencao do Estado (EF troca)","p_tx_mdip")
teste("V1c letalidade por km2 (EF troca)","p_lv_km2")
U1=U[U.CISP!=1]; b=slope(U1,"p_tx_lv"); print(f"{'V1c sem CISP 1 (EF troca)':42s} inclinacao {b:+6.2f} pp (n={len(U1)})"); res.append(dict(teste="V1c sem CISP 1",inclinacao=round(b,2)))
teste("[descritivo] V1 sem EF (confundido por zona)","p_tx_lv",fe=False,regra=False)
print("\n== Excesso por tercil (descritivo)")
U["exc_w"]=U.exc*U.est; tt=U.groupby("terc",observed=True).agg(unid_troca=("u","size"),estoque=("est","sum"),saida=("sai","sum"),exc_w=("exc_w","sum"))
tt["saida_%"]=100*tt.saida/tt.estoque; tt["excesso_pp"]=tt.exc_w/tt.estoque
# com EF de troca: excesso demeaned por troca + media geral
w=U.est; mu=np.average(U.exc,weights=w); U["exc_dm"]=U.exc-U.groupby("troca").exc_w.transform("sum")/U.groupby("troca").est.transform("sum")+mu
tt["excesso_dentro_troca_pp"]=U.groupby("terc",observed=True).apply(lambda d: np.average(d.exc_dm,weights=d.est))
base=X[X.est_base.notna()].groupby("terc",observed=True).apply(lambda d: 100*np.average(d.rot_base/100,weights=d.est_base)); tt["V3_rot_base_%"]=base
print(tt.drop(columns=["exc_w","saida"]).round(1)); tt.drop(columns=["exc_w"]).round(2).to_csv(f"{OUT}/V_resultados_tercis.csv",encoding="utf-8-sig")
print("\nTercil por AP (n unidades):"); print(pd.crosstab(X.AP_fixa,X.terc))
# V2 movimentos
mov=[]
for ap in trs:
    for s in range(S0+1,S1-3):
        is_tr=s in trs[ap]; clean=all(not(s-3<=t<=s+5) for t in trs[ap])
        if not(is_tr or clean): continue
        p=s-1
        for u,st in E[p].items():
            if APU[p].get(u)!=ap: continue
            fica=E[s+2].get(u,set())|E[s+3].get(u,set())
            for q in st-fica:
                vs=sorted(ESFP[s+3].get(q,set())-{u})
                if vs: mov.append(dict(grupo="troca" if is_tr else "base",troca=f"{ap}/{ym_(s)//100}" if is_tr else "",AP=ap,u=u,v=vs[0],AP_v=APU[s+3].get(vs[0])))
Mv=pd.DataFrame(mov)
C0=(-22.9035,-43.1763)  # aproximacao do Centro; d_dist_centro recalculado abaixo com coordenadas da unidade
def km(a1,o1,a2,o2): return 6371*2*np.arcsin(np.sqrt(np.sin(np.radians(a2-a1)/2)**2+np.cos(np.radians(a1))*np.cos(np.radians(a2))*np.sin(np.radians(o2-o1)/2)**2))
X["dc"]=km(X.lat,X.lon,*C0)
for a in ["p_tx_lv","p_tx_mdip","dc"]: Mv["d_"+a]=Mv.v.map(X[a])-Mv.u.map(X[a])
Mv["mesma_AP"]=Mv.AP_v==Mv.AP; Mv=Mv[Mv.d_p_tx_lv.notna()]
T=Mv[Mv.grupo=="troca"]; Bm=Mv[Mv.grupo=="base"]; tro=T.troca.unique(); GT={k:T[T.troca==k] for k in tro}
print(f"\n== V2 direcao dos movimentos (percentil destino - origem) | movimentos troca {len(T)} base {len(Bm)}")
for a,lab in [("d_p_tx_lv","letalidade (percentil)"),("d_p_tx_mdip","interv. do Estado (percentil)"),("d_dc","dist. ao Centro (km)")]:
    bt=[]
    for _ in range(2000):
        sm=rng.choice(tro,len(tro)); bt.append(pd.concat([GT[k] for k in sm])[a].mean()-Bm[a].mean())
    lo,hi=np.percentile(bt,[2.5,97.5]); dif=T[a].mean()-Bm[a].mean()
    v="" if a!="d_p_tx_lv" else ("  REGRA V-2: FUGA DA VIOLENCIA SUPORTADA" if (dif<=-0.05 and hi<0) else "  REGRA V-2: NAO SUPORTADA")
    print(f"  {lab:30s} troca {T[a].mean():+.3f} | base {Bm[a].mean():+.3f} | dif {dif:+.3f} IC [{lo:+.3f}, {hi:+.3f}]{v}")
    res.append(dict(teste="V2 "+lab,inclinacao=round(dif,3),ic_lo=round(lo,3),ic_hi=round(hi,3)))
for k,g in T.groupby("mesma_AP"): print(f"  troca mesma_AP={k}: n {len(g)} d_letal {g.d_p_tx_lv.mean():+.3f} | base {Bm[Bm.mesma_AP==k].d_p_tx_lv.mean():+.3f}")
Z=Mv.assign(tr=(Mv.grupo=="troca").astype(float))
def ols(y,cols):
    A=np.column_stack([np.ones(len(Z))]+[Z[c].values for c in cols]); return np.linalg.lstsq(A,Z[y].values,rcond=None)[0]
b0=ols("d_dc",["tr"]); b1=ols("d_dc",["tr","d_p_tx_lv"])
print(f"  desvio centripeto (troca-base, km): bruto {b0[1]:+.2f} | controlando d_letal {b1[1]:+.2f} (coef d_letal {b1[2]:+.2f} km por 1.0 de percentil)")
pd.DataFrame(res).to_csv(f"{OUT}/V_resultados_testes.csv",index=False,encoding="utf-8-sig")
print(round(time.time()-T0),"s")
