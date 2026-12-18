"""NAO REGISTRADO (sensibilidade declarada do R1)."""
"""00_PROTOCOLO_CUSTO_DE_SAIR.md (md5 65c3c76d...): R1-R4."""
import os, pickle, numpy as np, pandas as pd, time
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/06. Custo de sair (rescisao)/02. Resultados"
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}
E,APU,ESFP=pickle.load(open("/tmp/cn/viol_E.pkl","rb")); A=pickle.load(open("/tmp/cn/cs_all.pkl","rb")); P=pickle.load(open("/tmp/cn/cs_tb.pkl","rb"))
S0,S1=seq(201806),seq(202306); rng=np.random.default_rng(20261123); RES=[]
clean=lambda ap,s: all(not(s-3<=t<=s+5) for t in trs.get(ap,[]))


rows=[]
for s in range(S0+1,S1-2):
    for u,st in E[s-1].items():
        ap=APU[s-1].get(u)
        if ap is None or not clean(ap,s): continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); rows.append((u,len(st),len(st-fica)))
R=pd.DataFrame(rows,columns=["u","est","sai"]).groupby("u").sum(); rot=100*R.sai/R.est
def modal(s,ap): d=P[s]; d=d[d.AP==ap]; return d.groupby("u").emp.agg(lambda x:x.mode().iat[0])
ut=[]
for _,t in TR.iterrows():
    s=t.s0; pre=modal(s-1,t.AP); pos=modal(s+6,t.AP)
    for u,st in E[s-1].items():
        if APU[s-1].get(u)!=t.AP or len(st)<3 or u not in rot.index or u not in pre.index or u not in pos.index: continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); ut.append(dict(troca=t.troca,u=u,est=len(st),sai=len(st-fica),rot=rot[u],mantido=pre[u]==pos[u],pre=pre[u],pos=pos[u]))

U=pd.DataFrame(ut); U["exc"]=100*U.sai/U.est-U.rot
w=lambda d: np.average(d.exc,weights=d.est) if len(d) else np.nan
def run(nome,d):
    G={k:g for k,g in d.groupby("troca")}; ks=list(G); D=w(d[~d.mantido])-w(d[d.mantido]); bt=[]
    for _ in range(2000):
        z=pd.concat([G[k] for k in rng.choice(ks,len(ks))]); bt.append(w(z[~z.mantido])-w(z[z.mantido]))
    lo,hi=np.nanpercentile(bt,[2.5,97.5]); print(f"{nome:52s} mantido n={d.mantido.sum():3d} exc_trocado {w(d[~d.mantido]):+5.1f} exc_mantido {w(d[d.mantido]):+5.1f} dif {D:+5.1f} IC [{lo:+.1f}, {hi:+.1f}]")
    return D
def fe(d):
    both=[k for k,g in d.groupby("troca") if g.mantido.any() and (~g.mantido).any()]; F=d[d.troca.isin(both)].copy()
    F["wexc"]=F.exc*F.est; F["wm"]=F.mantido*F.est; y=F.exc-F.groupby("troca").wexc.transform("sum")/F.groupby("troca").est.transform("sum"); x=F.mantido-F.groupby("troca").wm.transform("sum")/F.groupby("troca").est.transform("sum")
    return -np.sum(F.est*x*y)/np.sum(F.est*x*x), both
print("tipos de mantido:", U[U.mantido].pre.map(lambda e: "PUBLICO" if e=="PUBLICO" else "raiz CNPJ").value_counts().to_dict())
run("S1 principal (replica)",U)
run("S2 sem mantidos PUBLICO->PUBLICO",U[~(U.mantido&(U.pre=="PUBLICO"))])
run("S3 sem 5.1/2020",U[U.troca!="5.1/2020"])
run("S4 so mantidos com raiz CNPJ, sem 5.1/2020",U[(U.troca!="5.1/2020")&~(U.mantido&(U.pre=="PUBLICO"))])
b,both=fe(U); G={k:g for k,g in U[U.troca.isin(both)].groupby("troca")}; bt=[]
for _ in range(2000):
    sm=rng.choice(both,len(both)); z=pd.concat([G[k].assign(troca=f"{k}#{j}") for j,k in enumerate(sm)])
    try: bt.append(fe(z)[0])
    except Exception: pass
lo,hi=np.nanpercentile(bt,[2.5,97.5]); print(f"S5 EF troca (dentro do evento): {b:+.1f} pp IC [{lo:+.1f}, {hi:+.1f}] ({len(both)} trocas)")
print("S6 deixa-uma-troca-fora (dif):")
for k in U.troca.unique(): print(f"   sem {k:9s} {w(U[(U.troca!=k)&~U.mantido])-w(U[(U.troca!=k)&U.mantido]):+5.1f}")
print("S7 5.1/2020 (todas mantidas): excesso",round(w(U[U.troca=="5.1/2020"]),1),"| excesso medio das outras 19 trocas (unidades trocadas)",round(w(U[(U.troca!="5.1/2020")&~U.mantido]),1))

