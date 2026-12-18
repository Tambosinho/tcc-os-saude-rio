"""Caches: (1) tbCargaHoraria ESF Rio 2019-03..2024-12 (pessoa, unidade, AP, empregador); (2) conjunto de pessoas em todo o PF Rio por mes."""
import os, sys, pickle, time, pandas as pd
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro(); c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
anos=sorted(cesf.ano.unique()); seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
what=sys.argv[1]
if what=="tb":
    H=f"{B}/13. Expansao nacional (viabilidade)/04. tbCargaHoraria ESF mensal"; P={}
    for s in range(seq(201903),seq(202412)+1):
        ym=ym_(s); d=pd.read_csv(f"{H}/esf_{ym}.csv.gz",sep=";",dtype=str); d=d[d.CO_UNIDADE.str.startswith("330455")&d.CO_CBO.isin({"225142","223565"})&~d.IND_VINCULACAO.fillna("").str[:2].eq("05")].copy()
        d["u"]=d.CO_UNIDADE.str[6:].replace(REC); a=str(ym//100) if str(ym//100) in anos else anos[-1]
        ap=cesf[cesf.ano==a].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa; d["AP"]=d.u.map(ap); d=d[d.AP.notna()]
        d["emp"]=d.EMP_RAIZ.fillna("PUBLICO"); P[s]=d[["CO_PROFISSIONAL_SUS","u","AP","emp"]].drop_duplicates(["CO_PROFISSIONAL_SUS","u"]).rename(columns={"CO_PROFISSIONAL_SUS":"p"})
    pickle.dump(P,open("/tmp/cn/cs_tb.pkl","wb"))
else:
    M=f"{B}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"; A={}
    for s in range(seq(201806),seq(202306)+1):
        A[s]=set(pd.read_csv(f"{M}/pf_rio_{ym_(s)}.csv.gz",dtype=str,usecols=["CPF_PROF"]).CPF_PROF)
    pickle.dump(A,open("/tmp/cn/cs_all.pkl","wb"))
print(what,"ok",round(time.time()-T0),"s")
