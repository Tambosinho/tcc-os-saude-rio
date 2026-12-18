"""00_PROTOCOLO_BLOCO2_CONDICOES.md: B2-a, B2-b, B2-c, B2-d."""
import os, sys, time, numpy as np, pandas as pd
from scipy.stats import spearmanr, t as tdist
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/03. Por que saem - bloco 2 condicoes/02. Resultados"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
M=f"{B}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro(); c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
ESF={"225142","223565"}; seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
G1=pd.read_csv(f"{B}/14. Rio - frentes de valor/01. Trocas sem perda e gerente/02. Resultados/G1_distribuicao_por_troca.csv").set_index("troca").excesso_pond
S0,S1=seq(201806),seq(202306); EV={};HT={};APU={}
for s in range(S0,S1+1):
    ym=ym_(s); f=pd.read_csv(f"{M}/pf_rio_{ym}.csv.gz",dtype=str,keep_default_na=False,usecols=["CNES","CPF_PROF","CBO","VINCULAC","HORAOUTR","HORAHOSP","HORA_AMB"])
    f["h"]=f[["HORAOUTR","HORAHOSP","HORA_AMB"]].apply(pd.to_numeric,errors="coerce").fillna(0).sum(axis=1)
    f["CNES_u"]=f.CNES.replace(REC); u=cesf[cesf.ano==str(ym//100)].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa; f["AP"]=f.CNES_u.map(u)
    e=f[f.AP.notna()&f.CBO.isin(ESF)&~f.VINCULAC.str[:2].eq("05")].sort_values("h",ascending=False).drop_duplicates(["CPF_PROF","CNES_u"])
    EV[s]={(q,v):(vi,h,a) for q,v,vi,h,a in zip(e.CPF_PROF,e.CNES_u,e.VINCULAC,e.h,e.AP)}
    HT[s]=f.groupby("CPF_PROF").h.sum().to_dict(); APU[s]=u.to_dict()
print("lido",round(time.time()-T0),flush=True)
def esfpos(s):
    d={}
    for (q,v),x in EV[s].items(): d.setdefault(q,[]).append((v,x))
    return d
emp=lambda v: v[:2]=="01"; naoemp=lambda v: v[:2] in ("02","03","04","09")
rowsA=[]; rowsP=[]
for _,t in TR.iterrows():
    s=t.s0; p=s-1; ap=t.AP
    stock={k:x for k,x in EV[p].items() if x[2]==ap}
    vm=pd.Series([x[0] for k,x in EV[s+3].items() if x[2]==ap]).mode().iloc[0]
    fic=[k for k in stock if k in EV[s+3]]; ch=[EV[p][k][0]!=EV[s+3][k][0] for k in fic]
    piora=[emp(EV[p][k][0]) and naoemp(EV[s+3][k][0]) for k in fic]; hred=[EV[s+3][k][1]<=EV[p][k][1]-4 for k in fic]
    dht=[HT[s+3].get(k[0],0)-HT[p].get(k[0],0) for k in fic]
    rowsA.append(dict(troca=t.troca,ano=int(t.m0[:4]),entra=t.entra,n_fic=len(fic),muda_vinc=np.mean(ch),piora_vinc=np.mean(piora),reduz_h=np.mean(hred),d_horas_total=np.mean(dht),vinc_modal_m3=vm,excesso=G1.get(t.troca)))
    for k,x in stock.items():
        sai=(k not in EV[s+2]) and (k not in EV[s+3]); rowsP.append(dict(troca=t.troca,sai=int(sai),desc=int(x[0]!=vm),vinc=x[0]))
A=pd.DataFrame(rowsA); A.to_csv(f"{OUT}/B2a_por_troca.csv",index=False,encoding="utf-8-sig")
print(A.round(3).to_string(index=False))
print("\n== B2-a Spearman com o excesso (todas / 2019-20 / 2021-22)")
res={}
for v in ["muda_vinc","piora_vinc","reduz_h","d_horas_total"]:
    out=[]
    for sub in [A, A[A.ano<=2020], A[A.ano>=2021]]:
        r=spearmanr(sub[v],sub.excesso).correlation if sub[v].nunique()>1 else np.nan; out.append(r)
    res[v]=out; print(f"{v:14s} {out[0]:+.2f} | {out[1]:+.2f} | {out[2]:+.2f}")
h2a=any(res[v][0]>=.4 and res[v][1]>0 and res[v][2]>0 for v in ["piora_vinc","reduz_h"])
print("REGRA B2-a:", "H2 SUPORTADA" if h2a else "NAO SUPORTADA")
P=pd.DataFrame(rowsP); P.to_csv(f"{OUT}/B2b_pessoas_agregado.csv",index=False) if False else None
def lpm(P):
    g=pd.factorize(P.troca)[0]; y=P.sai.values.astype(float); x=P.desc.values.astype(float)
    dm=lambda v: v-(np.bincount(g,weights=v)/np.bincount(g))[g]; yd,xd=dm(y),dm(x)
    if (xd**2).sum()==0: return np.nan,np.nan,0
    b=(xd*yd).sum()/(xd**2).sum(); e=yd-b*xd; G=g.max()+1; sg=np.bincount(g,weights=xd*e,minlength=G); N=len(y)
    se=np.sqrt((sg**2).sum())/(xd**2).sum()*np.sqrt(G/(G-1)*(N-1)/(N-1-G)); return b,se,G
b,se,G=lpm(P); p=2*tdist.sf(abs(b/se),G-1); rng=np.random.default_rng(20261123); bp=[]
for _ in range(1999):
    Q=P.copy(); Q["desc"]=Q.groupby("troca").desc.transform(lambda s: rng.permutation(s.values)); bp.append(lpm(Q)[0])
pp=(1+(np.abs(bp)>=abs(b)).sum())/2000
print(f"\n== B2-b descasamento de vinculo: {P.desc.mean():.1%} do estoque descasado | efeito na saida {100*b:+.1f} pp (ep {100*se:.1f}, p {p:.3f}, permutacao {pp:.3f})")
print("taxa de saida: descasados", f"{P[P.desc==1].sai.mean():.1%}", "| casados", f"{P[P.desc==0].sai.mean():.1%}")
print("REGRA B2-b:", "H2 SUPORTADA" if (b>=.05 and pp<.10) else "NAO SUPORTADA")
print("\n== B2-c preco de RH por equipe da OS que entra (R$ 2025, pasta 12) contra excesso")
pr={"2.2/2021":68380,"3.2/2021":67396,"5.2/2021":63812,"3.3/2021":49826,"5.3/2021":50458,"1.0/2022":79040,"4.0/2022":76712}
Cc=pd.DataFrame([(k,v,G1.get(k)) for k,v in pr.items()],columns=["troca","RH_eSF_R2025","excesso"]); print(Cc.to_string(index=False)); print("Spearman",round(spearmanr(Cc.RH_eSF_R2025,Cc.excesso).correlation,2),"(1.0 e 4.0/2022 em modelo de planilha diferente)")
print("\n== B2-d quem sai para outra unidade da ESF do Rio: horas totais no Rio (m+3 - m-1) e mudanca de vinculo")
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}
def movers(s,ap):
    p=s-1; pos=esfpos(s+3); out=[]
    for (q,u),x in EV[p].items():
        if x[2]!=ap or (q,u) in EV[s+2] or (q,u) in EV[s+3]: continue
        dest=[(v,y) for v,y in pos.get(q,[]) if v!=u]
        if dest: out.append((HT[s+3].get(q,0)-HT[p].get(q,0), dest[0][1][0]!=x[0]))
    return out
mt=[m for _,t in TR.iterrows() for m in movers(t.s0,t.AP)]
mb=[m for ap in trs for s in range(S0+1,S1-2) if all(not(s-3<=x<=s+5) for x in trs[ap]) for m in movers(s,ap)]
for nome,mm in [("troca",mt),("base",mb)]:
    d=np.array([a for a,_ in mm]); v=np.array([b for _,b in mm]); print(f"{nome}: n {len(d)} | delta horas media {d.mean():+.1f} | % ganha horas {100*(d>0).mean():.0f}% | % perde horas {100*(d<0).mean():.0f}% | % muda vinculo {100*v.mean():.0f}%")
dt=np.mean([a for a,_ in mt]); db=np.mean([a for a,_ in mb])
print("REGRA B2-d:", "INDICA BUSCA DE CONDICOES" if (dt>=2 and dt>db) else "NAO INDICA")
