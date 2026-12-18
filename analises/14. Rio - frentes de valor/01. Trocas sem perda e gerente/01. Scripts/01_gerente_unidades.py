"""00_PROTOCOLO_EXPLORATORIO_GERENTE.md: excesso de saida por unidade em cada troca e papel do gerente (Rio, 2019-2022)."""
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
print("lido",round(time.time()-T0),flush=True)
apmap={}
for ym in meses:
    apmap[ym]=c[c.ano==str(ym//100)].assign(CNES_u=lambda d:d.CNES.replace(REC)).drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa.to_dict()
rows=[]
for i in range(1,len(meses)-3):
    m=meses[i]; p=meses[i-1]; a2=meses[i+2]; a3=meses[i+3]
    for u,st in E[p].items():
        fica=E[a2].get(u,set())|E[a3].get(u,set()); s=len(st-fica)
        rows.append((u,apmap[p].get(u),seq(m),len(st),s))
S=pd.DataFrame(rows,columns=["CNES_u","AP","s","est","sai"]); S["S"]=100*S.sai/S.est
tr_s={ap:[seq(x) for x in g.m0] for ap,g in TR.groupby("AP")}
S["limpo"]=[all(not (s-3<=t<=s+5) for t in tr_s.get(ap,[])) for ap,s in zip(S.AP,S.s)]
base=S[S.limpo].groupby("CNES_u").apply(lambda g: np.average(g.S,weights=g.est)).rename("base")
U=[]
for _,t in TR.iterrows():
    m0=t.m0; s0=seq(m0); p=ym_(s0-1); a2=ym_(s0+2); m13=ym_(s0-13)
    x=S[(S.s==s0)&(S.AP==t.AP)].merge(base,left_on="CNES_u",right_index=True,how="left")
    for _,r in x.iterrows():
        u=r.CNES_u; g=G[p].get(u,set())
        if not g: st="G_sem"
        else: st="G_fica" if g & ALL[a2].get(u,set()) else "G_sai"
        g_antes = bool(g) and not (g & ALL[ym_(s0)].get(u,set()))
        e=E[p][u]; vet=len(e & E[m13].get(u,set()))/len(e) if m13 in E else np.nan
        U.append(dict(troca=t.troca,sai_os=t.sai,entra_os=t.entra,AP=t.AP,m0=m0,CNES_u=u,est=r.est,S=r.S,base=r.base,excesso=r.S-r.base,gerente=st,ger_saiu_ja_em_m0=g_antes,
                      prop_med=len(MED[p].get(u,set()))/len(e),prop_vet12=vet))
U=pd.DataFrame(U); U.to_csv(f"{OUT}/G_unidades_trocas.csv",index=False,encoding="utf-8-sig"); print("unidades-troca",len(U),"sem base",U.base.isna().sum(),round(time.time()-T0))
