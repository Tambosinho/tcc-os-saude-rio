"""00_PROTOCOLO_RIOSAUDE_EMPREGADOR.md (md5 d5d91264...): monta celulas unidade x mes x classe (sem pessoas)."""
import os,sys,numpy as np,pandas as pd
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/07. RioSaude empregador estavel/02. Resultados"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro(); c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]; anos=sorted(cesf.ano.unique())
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
ev={ap:list(g.s0) for ap,g in TR.groupby("AP")}; ev["3.3"]=sorted(ev.get("3.3",[])+[seq(202002)])
H=f"{B}/13. Expansao nacional (viabilidade)/04. tbCargaHoraria ESF mensal"; UN={};NET={};COH={}
for s in range(seq(201903),seq(202412)+1):
    ym=ym_(s); d=pd.read_csv(f"{H}/esf_{ym}.csv.gz",sep=";",dtype=str); d=d[d.CO_UNIDADE.str.startswith("330455")&d.CO_CBO.isin({"225142","223565"})&~d.IND_VINCULACAO.fillna("").str[:2].eq("05")].copy()
    d["u"]=d.CO_UNIDADE.str[6:].replace(REC); a=str(ym//100) if str(ym//100) in anos else anos[-1]; ap=cesf[cesf.ano==a].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa; d["AP"]=d.u.map(ap); d=d[d.AP.notna()]
    rs=d.EMP_RAIZ.eq("19402975")|(d.EMP_RAIZ.isna()&d.IND_VINCULACAO.fillna("").str[:4].eq("0102")); os_=d.EMP_RAIZ.notna()&~d.EMP_RAIZ.eq("19402975")
    d["cls"]=np.where(rs,"RS",np.where(os_,"OS",None))
    UN[s]=d.groupby("u").CO_PROFISSIONAL_SUS.apply(set).to_dict(); NET[s]=set(d.CO_PROFISSIONAL_SUS)
    COH[s]=d[d.cls.notna()].drop_duplicates(["CO_PROFISSIONAL_SUS","u"])[["CO_PROFISSIONAL_SUS","u","AP","cls"]]
clean=lambda ap,s: all(not(s-3<=t<=s+5) for t in ev.get(ap,[]))
def desde(ap,s):
    t=[x for x in ev.get(ap,[]) if x<=s]
    if not t: return "desconhecido"
    k=s-max(t); return "0-11" if k<12 else ("12-23" if k<24 else "24+")
rows=[]
for s in range(seq(201904),seq(202409)+1):
    d=COH[s-1]
    for (u,ap,cl),g in d.groupby(["u","AP","cls"]):
        if not clean(ap,s): continue
        ps=set(g.CO_PROFISSIONAL_SUS); fica=UN.get(s+2,{}).get(u,set())|UN.get(s+3,{}).get(u,set()); rede=NET[s+2]|NET[s+3]
        rows.append(dict(u=u,AP=ap,s=s,cls=cl,n=len(ps),y1=len(ps-fica),y2=len(ps-rede),desde=desde(ap,s)))
C=pd.DataFrame(rows); C.to_csv(f"{OUT}/F4_celulas.csv.gz",index=False)
print("celulas",len(C),"| pessoa-meses",C.n.sum(),"| RS pessoa-meses",C[C.cls=="RS"].n.sum(),"| unidades",C.u.nunique())
print(C[C.cls=="RS"].groupby("AP").agg(meses=("s","nunique"),pm=("n","sum")))
