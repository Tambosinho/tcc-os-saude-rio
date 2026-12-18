"""01_REANALISE_RESCISAO_OSINFO.md (declarada, nao confirmatoria)."""
import os,pickle,numpy as np,pandas as pd
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/06. Custo de sair (rescisao)/02. Resultados"
seq=lambda ym:(ym//100)*12+ym%100-1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}; clean=lambda ap,s: all(not(s-3<=t<=s+5) for t in trs.get(ap,[]))
O=pd.read_csv(f"{B}/15. Despesas OSINFO/02. Resultados/OS_resultados_com_estoque.csv")
MED={"viva","instituto_gnosis","fas","riosaude"}
cls={}
for r in O.itertuples():
    if r.evento not in set(TR.troca): continue
    if r.sigla not in MED: continue
    cls[r.evento]="COM" if (r.pessoas_janela/r.est_todas_CBO_trocado)>=0.5 else "SEM"
cls["5.1/2020"]="SEM"
print("classificacao:",cls)
E,APU,ESFP=pickle.load(open("/tmp/cn/viol_E.pkl","rb")); S0,S1=seq(201806),seq(202306)
rows=[]
for s in range(S0+1,S1-2):
    for u,st in E[s-1].items():
        ap=APU[s-1].get(u)
        if ap is None or not clean(ap,s): continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); rows.append((u,len(st),len(st-fica)))
R=pd.DataFrame(rows,columns=["u","est","sai"]).groupby("u").sum(); rot=100*R.sai/R.est
ut=[]
for _,t in TR.iterrows():
    if t.troca not in cls: continue
    s=t.s0
    for u,st in E[s-1].items():
        if APU[s-1].get(u)!=t.AP or len(st)<3 or u not in rot.index: continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); ut.append(dict(troca=t.troca,AP=t.AP,grupo=cls[t.troca],est=len(st),exc=100*len(st-fica)/len(st)-rot[u]))
U=pd.DataFrame(ut); w=lambda d: np.average(d.exc,weights=d.est)
G={k:g for k,g in U.groupby("troca")}; rng=np.random.default_rng(20261123); com=[k for k in G if cls[k]=="COM"]; sem=[k for k in G if cls[k]=="SEM"]; bt=[]
for _ in range(2000):
    a=pd.concat([G[k] for k in rng.choice(com,len(com))]); b=pd.concat([G[k] for k in rng.choice(sem,len(sem))]); bt.append(w(a)-w(b))
lo,hi=np.percentile(bt,[2.5,97.5]); dc,ds=w(U[U.grupo=="COM"]),w(U[U.grupo=="SEM"])
print(f"\nCOM rescisao coletiva: {len(com)} trocas, {int((U.grupo=='COM').sum())} unid, excesso {dc:+.1f} pp")
print(f"SEM rescisao coletiva: {len(sem)} trocas, {int((U.grupo=='SEM').sum())} unid, excesso {ds:+.1f} pp")
print(f"Diferenca COM - SEM: {dc-ds:+.1f} pp  IC95 (bootstrap por troca, estratificado) [{lo:+.1f}, {hi:+.1f}]")
T=U.groupby(["troca","grupo"]).apply(lambda d: pd.Series(dict(unid=len(d),est=d.est.sum(),excesso=round(w(d),1)))).reset_index()
T=T.merge(O[["evento","sigla","pessoas_janela","est_todas_CBO_trocado"]],left_on="troca",right_on="evento",how="left").drop(columns="evento")
print("\nPor troca:"); print(T.sort_values(["grupo","troca"]).to_string(index=False))
print("\nPares na mesma AP:")
for ap,g in T.assign(AP=T.troca.str.split("/").str[0]).groupby("AP"):
    if g.grupo.nunique()==2: print(" ",ap,g[["troca","grupo","excesso"]].to_dict("records"))
T.to_csv(f"{OUT}/RE_osinfo_por_troca.csv",index=False,encoding="utf-8-sig")
pd.DataFrame([dict(COM=dc,SEM=ds,dif=dc-ds,ic_lo=lo,ic_hi=hi,n_com=len(com),n_sem=len(sem))]).round(2).to_csv(f"{OUT}/RE_osinfo_resumo.csv",index=False)
