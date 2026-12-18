"""01_ADENDO_DESTINO_OS_QUE_SAI.md: destino de quem sai na troca (OS que sai continua gerindo outra AP?)."""
import os, sys, time, numpy as np, pandas as pd
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/01. Trocas sem perda e gerente/02. Resultados"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
M=f"{B}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); c=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
REC=mapa_recadastro(); ESF={"225142","223565"}; GER={"131210","131205","1312C1"}
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str)
TR["AP"]=TR.troca.str.split("/").str[0]; TR["m0"]=TR.m0.astype(int)
def seq(ym): return (ym//100)*12+ym%100-1
def ym_(s): return (s//12)*100+s%12+1
meses=[ym_(s) for s in range(seq(201806),seq(202306)+1)]
E={};G={};ALL={};MED={}
for ym in meses:
    f=pd.read_csv(f"{M}/pf_rio_{ym}.csv.gz",dtype=str,keep_default_na=False,usecols=["CNES","CPF_PROF","CBO","VINCULAC"])
    u=c[c.ano==str(ym//100)][["CNES","AP_fixa"]]; f=f.merge(u,on="CNES"); f["CNES_u"]=f.CNES.replace(REC)
    e=f[f.CBO.isin(ESF)&~f.VINCULAC.str[:2].eq("05")].drop_duplicates(["CPF_PROF","CNES_u"])
    E[ym]=e.groupby("CNES_u").CPF_PROF.apply(set).to_dict(); MED[ym]=e[e.CBO=="225142"].groupby("CNES_u").CPF_PROF.apply(set).to_dict()
    G[ym]=f[f.CBO.isin(GER)].groupby("CNES_u").CPF_PROF.apply(set).to_dict()
    ALL[ym]=f.groupby("CNES_u").CPF_PROF.apply(set).to_dict()

apmap={ym:c[c.ano==str(ym//100)].assign(CNES_u=lambda d:d.CNES.replace(REC)).drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa.to_dict() for ym in meses}
tok=lambda n: {x.strip() for x in str(n).replace("(2 contratos)","").split("+")}
TRs=TR.assign(s0=TR.m0.map(seq)).sort_values("s0")
def os_at(ap,s):
    g=TRs[TRs.AP==ap]
    if g.empty: return set()
    if s<g.s0.iloc[0]: return tok(g.sai.iloc[0])
    return tok(g[g.s0<=s].entra.iloc[-1])
def decompoe(ap,s,os_origem):
    p=ym_(s-1); a2=ym_(s+2); a3=ym_(s+3); cnt=dict(n=0,mesma_os_outra_AP=0,mesma_AP_outra_unid=0,outra_AP=0,fora_ESF_Rio=0)
    loc={}
    for u,st in E[a3].items():
        for q in st: loc.setdefault(q,[]).append(u)
    for u,st in E[p].items():
        if apmap[p].get(u)!=ap: continue
        fica=E[a2].get(u,set())|E[a3].get(u,set())
        for q in st-fica:
            cnt["n"]+=1; us=[v for v in loc.get(q,[]) if v!=u]
            if not us: cnt["fora_ESF_Rio"]+=1; continue
            aps={apmap[a3].get(v) for v in us}
            if any(a!=ap and os_at(a,s+3)&os_origem for a in aps): cnt["mesma_os_outra_AP"]+=1
            elif ap in aps: cnt["mesma_AP_outra_unid"]+=1
            else: cnt["outra_AP"]+=1
    return cnt
rows=[]
for _,t in TRs.iterrows():
    s0=t.s0; o=tok(t.sai); continua=any(a!=t.AP and os_at(a,s0+3)&o for a in TRs.AP.unique())
    r=decompoe(t.AP,s0,o); r.update(troca=t.troca,sai_os=t.sai,os_sai_continua_outra_AP=continua,grupo="troca"); rows.append(r)
tr_s={ap:list(g.s0) for ap,g in TRs.groupby("AP")}
for ap in TRs.AP.unique():
    for s in range(seq(201807),seq(202303)-3):
        if any(s-3<=x<=s+5 for x in tr_s[ap]): continue
        o=os_at(ap,s); r=decompoe(ap,s,o); r.update(troca=f"base {ap}",sai_os="+".join(sorted(o)),os_sai_continua_outra_AP=any(a!=ap and os_at(a,s+3)&o for a in TRs.AP.unique()),grupo="base"); rows.append(r)
R=pd.DataFrame(rows); R.to_csv(f"{OUT}/G3_destino_por_troca.csv",index=False,encoding="utf-8-sig")
cols=["mesma_os_outra_AP","mesma_AP_outra_unid","outra_AP","fora_ESF_Rio"]
T=R[R.grupo=="troca"].copy()
for c_ in cols: T[c_+"_%"]=(100*T[c_]/T.n).round(1)
print(T[["troca","sai_os","os_sai_continua_outra_AP","n"]+[c_+"_%" for c_ in cols]].to_string(index=False))
for gname,g in [("TROCAS (OS que sai continua em outra AP)",R[(R.grupo=="troca")&R.os_sai_continua_outra_AP]),("TROCAS (OS que sai nao continua)",R[(R.grupo=="troca")&~R.os_sai_continua_outra_AP]),("BASE (meses sem troca)",R[R.grupo=="base"])]:
    tot=g[cols].sum(); print(f"\n{gname}: saidas {int(g.n.sum())} |", {k:f"{100*v/g.n.sum():.1f}%" for k,v in tot.items()})
