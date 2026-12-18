"""01_ADENDO_REALOCACAO_NA_REDE.md: igual ao 01, com outra_ESF e ESF_outra_OS divididos (mesma AP / AP com troca na janela / AP sem troca)."""
import os, sys, time, numpy as np, pandas as pd
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/02. Por que saem - bloco 1/02. Resultados"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro, st
M=f"{B}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro()
c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
ESF={"225142","223565"}
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str)
TR["AP"]=TR.troca.str.split("/").str[0]; seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR["s0"]=TR.m0.astype(int).map(seq); TR=TR.sort_values("s0")
tok=lambda n:{x.strip() for x in str(n).replace("(2 contratos)","").split("+")}
def os_at(ap,s):
    g=TR[TR.AP==ap]
    return tok(g.sai.iloc[0]) if s<g.s0.iloc[0] else tok(g[g.s0<=s].entra.iloc[-1])
S0,S1=seq(201806),seq(202306); NAT={}
for a in range(2018,2024):
    x=st(a); NAT[a]=x.drop_duplicates("CNES").set_index("CNES").NAT_JUR.to_dict()
E={};ANYU={};ESFP={};RES={};PUB={};PRIV={};ALLP={};APU={}
for s in range(S0,S1+1):
    ym=ym_(s); f=pd.read_csv(f"{M}/pf_rio_{ym}.csv.gz",dtype=str,keep_default_na=False,usecols=["CNES","CPF_PROF","CBO","VINCULAC"])
    f["CNES_u"]=f.CNES.replace(REC); u=cesf[cesf.ano==str(ym//100)].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa
    f["AP"]=f.CNES_u.map(u); res=f.VINCULAC.str[:2].eq("05"); esfu=f.AP.notna()
    e=f[esfu&f.CBO.isin(ESF)&~res]
    E[s]=e.groupby("CNES_u").CPF_PROF.apply(set).to_dict(); APU[s]=u.to_dict()
    ESFP[s]=e.groupby("CPF_PROF").CNES_u.apply(set).to_dict()
    ANYU[s]=set(zip(f.CPF_PROF,f.CNES_u)); RES[s]=set(f[res].CPF_PROF)
    nat=f.CNES.map(NAT[ym//100]).fillna("")
    PUB[s]=set(f[~esfu & nat.str[:1].eq("1")].CPF_PROF); PRIV[s]=set(f[~esfu & nat.str[:1].isin(["2","3","4"])].CPF_PROF); ALLP[s]=set(f.CPF_PROF)
print("lido",round(time.time()-T0),flush=True)
def destino(q,u,s):
    if (q,u) in ANYU[s]: return "mesma_unidade"
    if q in ESFP[s] and ESFP[s][q]-{u}: return "outra_ESF_"+tipo_ap({APU[s].get(v) for v in ESFP[s][q]-{u}},AP0,S0_)
    if q in RES[s]: return "residencia"
    if q in PUB[s]: return "publico_sem_ESF"
    if q in PRIV[s]: return "privado"
    if q in ALLP[s]: return "outra_situacao"
    return "fora_cadastro_Rio"
def origem(q,u,s,os_ent):
    if q in ESFP[s]:
        us=ESFP[s][q]-{u}
        if us:
            if any(APU[s].get(v) and os_at(APU[s][v],s)&os_ent for v in us): return "rede_OS_entrante"
            return "ESF_outra_OS_"+tipo_ap({APU[s].get(v) for v in us},AP0,S0_)
    if q in RES[s]: return "residencia"
    if q in PUB[s]: return "publico_sem_ESF"
    if q in PRIV[s]: return "privado"
    if q in ALLP[s]: return "outra_situacao"
    return "novo_cadastro_Rio"
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}
def tipo_ap(aps,ap0,s0):
    if ap0 in aps: return "mesmaAP"
    if any(a and any(s0-2<=t<=s0+2 for t in trs.get(a,[])) for a in aps): return "APcomTroca"
    return "APsemTroca"
AP0=None;S0_=None
rows=[]
for ap in sorted(trs):
    for s in range(S0+1,S1-2):
        is_tr=s in trs[ap]; clean=all(not(s-3<=t<=s+5) for t in trs[ap])
        if not (is_tr or clean): continue
        p=s-1; os_ent=os_at(ap,s+2); AP0=ap; S0_=s
        r=dict(AP=ap,s=s,ym=ym_(s),grupo="troca" if is_tr else "base",est=0,sai=0,entr=0,fic=0,sai_tardia=0)
        for b in ["t<6","t6_11","t12+"]: r[f"est_{b}"]=0; r[f"sai_{b}"]=0
        for u,stk in E[p].items():
            if APU[p].get(u)!=ap: continue
            fica=E.get(s+2,{}).get(u,set())|E.get(s+3,{}).get(u,set())
            for q in stk:
                ten=0; k=p
                while k>=S0 and q in E[k].get(u,set()) and ten<12: ten+=1; k-=1
                b="t<6" if ten<6 else ("t6_11" if ten<12 else "t12+")
                r["est"]+=1; r[f"est_{b}"]+=1
                if q not in fica:
                    r["sai"]+=1; r[f"sai_{b}"]+=1
                    for h in (3,6,12):
                        if s+h<=S1: d=destino(q,u,s+h); r[f"d{h}_{d}"]=r.get(f"d{h}_{d}",0)+1
                elif q in E.get(s+2,{}).get(u,set()) and q in E.get(s+3,{}).get(u,set()) and s+7<=S1:
                    r["fic"]+=1
                    if q not in E[s+6].get(u,set()) and q not in E[s+7].get(u,set()): r["sai_tardia"]+=1
            for q in E.get(s+2,{}).get(u,set())-stk:
                r["entr"]+=1; o=origem(q,u,p,os_ent); r[f"o_{o}"]=r.get(f"o_{o}",0)+1
        r["h12_ok"]=int(s+12<=S1); r["tardia_ok"]=int(s+7<=S1); rows.append(r)
X=pd.DataFrame(rows).fillna(0); X.to_csv(f"{OUT}/B1a_ap_mes_realocacao.csv",index=False,encoding="utf-8-sig"); print("AP-meses",len(X),X.groupby("grupo").size().to_dict(),round(time.time()-T0))
