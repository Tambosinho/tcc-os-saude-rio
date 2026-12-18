"""00_PROTOCOLO_CUSTO_DE_SAIR.md: R2 (tbCargaHoraria Rio)."""
import os, pickle, numpy as np, pandas as pd
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/06. Custo de sair (rescisao)/02. Resultados"
seq=lambda ym:(ym//100)*12+ym%100-1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}; clean=lambda ap,s: all(not(s-3<=t<=s+5) for t in trs.get(ap,[]))
P=pickle.load(open("/tmp/cn/cs_tb.pkl","rb")); ss=sorted(P)
EMP={s:P[s].drop_duplicates("p").set_index("p").emp.to_dict() for s in ss}; UN={s:P[s].groupby("u").p.apply(set).to_dict() for s in ss}; APu={s:P[s].drop_duplicates("u").set_index("u").AP.to_dict() for s in ss}
te={};tn={}; prev_e={};prev_n={}
for s in ss:
    ce={};cn={}
    for p,e in EMP[s].items():
        cn[p]=prev_n.get(p,0)+1; ce[p]=prev_e.get(p,0)+1 if EMP.get(s-1,{}).get(p)==e else 1
    te[s]=ce;tn[s]=cn;prev_e=ce;prev_n=cn
fx=lambda n:"0-5" if n<=6 else ("6-11" if n<=12 else "12+")
def coorte(ap,s):
    r=[]
    for u,x in UN[s-1].items():
        if APu[s-1].get(u)!=ap: continue
        fica=UN.get(s+2,{}).get(u,set())|UN.get(s+3,{}).get(u,set())
        for p in x: r.append((fx(te[s-1][p]),fx(tn[s-1][p]),p not in fica))
    return r
LO,HI=seq(202003),seq(202303)
bl=[]
for ap in trs:
    for s in range(LO,HI+1):
        if clean(ap,s): bl+= [(ap,)+x for x in coorte(ap,s)]
Bs=pd.DataFrame(bl,columns=["AP","fe","fn","sai"])
TT=TR[TR.s0>=LO]; tl=[]
for _,t in TT.iterrows(): tl+= [(t.troca,t.AP)+x for x in coorte(t.AP,t.s0)]
T=pd.DataFrame(tl,columns=["troca","AP","fe","fn","sai"])
for k in ["fe","fn"]:
    br=Bs.groupby(["AP",k]).sai.mean(); T["esp_"+k]=[br.get((a,b),np.nan) for a,b in zip(T.AP,T[k])]
bfe2=Bs.groupby(["AP","fe","fn"]).sai.mean(); T["esp_2"]=[bfe2.get((a,b,c),np.nan) for a,b,c in zip(T.AP,T.fe,T.fn)]
def tab(d,k,e):
    g=d.groupby(k).agg(n=("sai","size"),sai=("sai","sum"),esp=(e,"sum")); g["saida_%"]=100*g.sai/g.n; g["base_%"]=100*g.esp/g.n; g["RR"]=g.sai/g.esp; g["exc_pp"]=g["saida_%"]-g["base_%"]; return g
print(f"== R2  coortes troca: {len(T)} pessoas em {T.troca.nunique()} trocas | base: {len(Bs)} pessoa-meses")
print("\nPor tempo no EMPREGADOR:"); t1=tab(T,"fe","esp_fe").loc[["0-5","6-11","12+"]]; print(t1.round(2))
print("\nPor tempo na REDE:"); t2=tab(T,"fn","esp_fn").loc[["0-5","6-11","12+"]]; print(t2.round(2))
G={k:g for k,g in T.groupby("troca")}; ks=list(G); rng=np.random.default_rng(20261123); bt=[]
def ratio(d):
    g=d.groupby("fe").agg(s=("sai","sum"),e=("esp_fe","sum")); return (g.s["12+"]/g.e["12+"])/(g.s["0-5"]/g.e["0-5"])
for _ in range(2000):
    d=pd.concat([G[k] for k in rng.choice(ks,len(ks))])
    try: bt.append(ratio(d))
    except Exception: pass
r=ratio(T); lo,hi=np.nanpercentile(bt,[2.5,97.5])
N=T[T.fn=="12+"].copy(); N["fe2"]=np.where(N.fe=="12+","12+","<12"); g=N.groupby("fe2").agg(n=("sai","size"),s=("sai","sum"),e=("esp_2","sum")); g["RR"]=g.s/g.e; g["saida_%"]=100*g.s/g.n; g["base_%"]=100*g.e/g.n
print(f"\nRR(12+)/RR(0-5) no empregador = {r:.2f} IC [{lo:.2f}, {hi:.2f}]")
print("Entre 12+ meses na rede: RR por tempo no empregador (base da mesma AP x faixa emp x faixa rede)"); print(g.round(2))
c2=g.RR.get("12+",np.nan)>g.RR.get("<12",np.nan); ok=(r>=1.3) and (lo>1) and c2
print("REGRA R-2:", "SUPORTADA" if ok else "NAO SUPORTADA")
pd.concat({"empregador":t1,"rede":t2}).round(3).to_csv(f"{OUT}/CS_R2_tempo_de_casa.csv",encoding="utf-8-sig"); g.round(3).to_csv(f"{OUT}/CS_R2_rede12_por_empregador.csv",encoding="utf-8-sig")
pd.DataFrame([dict(teste="R2 RR12+/RR0-5 empregador",valor=round(r,3),ic_lo=round(lo,3),ic_hi=round(hi,3),veredito="SUPORTADA" if ok else "NAO SUPORTADA")]).to_csv(f"{OUT}/CS_resultados_R2.csv",index=False,encoding="utf-8-sig")
