"""00_PROTOCOLO_CUSTO_DE_SAIR.md (md5 65c3c76d...): R1-R4."""
import os, pickle, numpy as np, pandas as pd, time
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/06. Custo de sair (rescisao)/02. Resultados"
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}
E,APU,ESFP=pickle.load(open("/tmp/cn/viol_E.pkl","rb")); A=pickle.load(open("/tmp/cn/cs_all.pkl","rb")); P=pickle.load(open("/tmp/cn/cs_tb.pkl","rb"))
S0,S1=seq(201806),seq(202306); rng=np.random.default_rng(20261123); RES=[]
clean=lambda ap,s: all(not(s-3<=t<=s+5) for t in trs.get(ap,[]))
# ---------- R1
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
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); ut.append(dict(troca=t.troca,u=u,est=len(st),sai=len(st-fica),rot=rot[u],mantido=pre[u]==pos[u]))
U=pd.DataFrame(ut); U["exc"]=100*U.sai/U.est-U.rot
w=lambda d: np.average(d.exc,weights=d.est) if len(d) else np.nan
G={k:g for k,g in U.groupby("troca")}; trocas=list(G)
def dif(d): return w(d[~d.mantido])-w(d[d.mantido])
bt=[]; 
for _ in range(2000):
    d=pd.concat([G[k] for k in rng.choice(trocas,len(trocas))]); bt.append(dif(d))
lo,hi=np.nanpercentile(bt,[2.5,97.5]); em,et=w(U[U.mantido]),w(U[~U.mantido]); D=et-em
print(f"== R1  unidade-troca: {len(U)} (mantido {U.mantido.sum()} unid / estoque {U[U.mantido].est.sum()})")
print(f"  excesso: trocado {et:+.1f} pp | mantido {em:+.1f} pp | dif {D:+.1f} IC [{lo:+.1f}, {hi:+.1f}]")
r1=(D>=6) and (lo>0) and (em<0.5*et); print("  REGRA R-1:", "SUPORTADA" if r1 else "NAO SUPORTADA")
print(U.groupby(["troca","mantido"]).apply(lambda d: pd.Series(dict(unid=len(d),est=d.est.sum(),exc=round(w(d),1)))).query("unid>0").reset_index().pivot(index="troca",columns="mantido",values=["unid","exc"]).dropna(subset=[("unid",True)]))
both=[k for k,g in G.items() if g.mantido.any() and (~g.mantido).any()]; F=U[U.troca.isin(both)].copy()
F["wexc"]=F.exc*F.est; F["wm"]=F.mantido*F.est
y=F.exc-F.groupby("troca").wexc.transform("sum")/F.groupby("troca").est.transform("sum"); x=F.mantido-F.groupby("troca").wm.transform("sum")/F.groupby("troca").est.transform("sum")
bfe=-np.sum(F.est*x*y)/np.sum(F.est*x*x); print(f"  (b) EF troca, {len(both)} trocas com os dois grupos, {F.mantido.sum()} unid mantidas: trocado - mantido = {bfe:+.1f} pp")
RES+= [dict(teste="R1 dif trocado-mantido",valor=round(D,2),ic_lo=round(lo,2),ic_hi=round(hi,2),extra=f"trocado {et:.1f}; mantido {em:.1f}; EF {bfe:.1f}",veredito="SUPORTADA" if r1 else "NAO SUPORTADA")]
U.groupby(["troca","mantido"]).agg(unid=("u","size"),est=("est","sum"),sai=("sai","sum")).to_csv(f"{OUT}/CS_R1_unidades_por_troca.csv",encoding="utf-8-sig")
# ---------- R3 espera
trocado_tr=U.groupby("troca").apply(lambda d:(d.est*~d.mantido).sum()/d.est.sum()); TT=TR[TR.troca.map(trocado_tr)>=.5]
def taxa_ap(ap,s):  # coorte em s-1, saida = ausente em s+2 e s+3
    st=sa=0
    for u,x in E[s-1].items():
        if APU[s-1].get(u)!=ap: continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); st+=len(x); sa+=len(x-fica)
    return st,sa
base={ap:np.array([taxa_ap(ap,s) for s in range(S0+1,S1-2) if clean(ap,s)]).sum(0) for ap in trs}
pre=[]
for _,t in TT.iterrows():
    z=np.array([taxa_ap(t.AP,t.s0+k) for k in (-6,-5,-4)]).sum(0); b=base[t.AP]
    pre.append(dict(troca=t.troca,est=z[0],taxa=100*z[1]/z[0],base=100*b[1]/b[0]))
PR=pd.DataFrame(pre); PR["d"]=PR.taxa-PR.base; dm=np.average(PR.d,weights=PR.est)
bt=[np.average(PR.d.values[i],weights=PR.est.values[i]) for i in [rng.integers(0,len(PR),len(PR)) for _ in range(2000)]]; lo,hi=np.percentile(bt,[2.5,97.5])
v="ESPERA SUPORTADA" if (dm<=-2 and hi<0) else ("INDICIO DE H4 (INCERTEZA)" if (dm>=2 and lo>0) else "NAO SUPORTADA")
print(f"\n== R3 espera (k=-6..-4, {len(PR)} trocas com empregador trocado): pre {np.average(PR.taxa,weights=PR.est):.1f}% | base {np.average(PR.base,weights=PR.est):.1f}% | dif {dm:+.1f} pp IC [{lo:+.1f}, {hi:+.1f}]  {v}")
RES.append(dict(teste="R3 pre-troca menos base",valor=round(dm,2),ic_lo=round(lo,2),ic_hi=round(hi,2),veredito=v)); PR.round(2).to_csv(f"{OUT}/CS_R3_pre_troca.csv",index=False,encoding="utf-8-sig")
# ---------- R4 pausa paga
SMAX=seq(202206)
def ret(ap,s):
    out=[]
    for u,x in E[s-1].items():
        if APU[s-1].get(u)!=ap: continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set())
        for q in x-fica:
            if q in A[s+3]: continue
            m=next((k for k in range(4,13) if q in A[s+k]),None); out.append(m)
    return out
rb={ap:sum([ret(ap,s) for s in range(S0+1,SMAX+1) if clean(ap,s)],[]) for ap in trs}
rt=[]
for _,t in TR.iterrows():
    r=ret(t.AP,t.s0); b=rb[t.AP]; rt.append(dict(troca=t.troca,n=len(r),ret=np.mean([m is not None for m in r]) if r else np.nan,base=np.mean([m is not None for m in b]),meses=[m for m in r if m]))
RT=pd.DataFrame(rt); RT=RT[RT.n>0]; RT["d"]=100*(RT.ret-RT.base); dm=np.average(RT.d,weights=RT.n)
bt=[np.average(RT.d.values[i],weights=RT.n.values[i]) for i in [rng.integers(0,len(RT),len(RT)) for _ in range(2000)]]; lo,hi=np.percentile(bt,[2.5,97.5])
v="PAUSA PAGA SUPORTADA" if (dm>=5 and lo>0) else "NAO SUPORTADA"
allb=sum(rb.values(),[]); print(f"\n== R4 retorno ao cadastro do Rio em s+4..s+12 entre quem sumiu do PF: troca {100*np.average(RT.ret,weights=RT.n):.1f}% (n={RT.n.sum()}) | base padronizada {100*np.average(RT.base,weights=RT.n):.1f}% (n base={len(allb)}) | dif {dm:+.1f} pp IC [{lo:+.1f}, {hi:+.1f}]  {v}")
mt=pd.Series(sum(RT.meses,[])).value_counts(normalize=True).sort_index(); mb=pd.Series([m for m in allb if m]).value_counts(normalize=True).sort_index()
print("  mes do retorno (k apos troca), distribuicao entre os que voltam: troca",mt.round(2).to_dict()," | base",mb.round(2).to_dict())
RES.append(dict(teste="R4 retorno troca-base",valor=round(dm,2),ic_lo=round(lo,2),ic_hi=round(hi,2),veredito=v)); RT.drop(columns="meses").round(3).to_csv(f"{OUT}/CS_R4_retorno.csv",index=False,encoding="utf-8-sig")
pd.DataFrame(RES).to_csv(f"{OUT}/CS_resultados_R1_R3_R4.csv",index=False,encoding="utf-8-sig"); print(round(time.time()-T0),"s")
