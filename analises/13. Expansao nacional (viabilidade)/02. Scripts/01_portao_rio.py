"""00_PRE_REGISTRO_PORTAO.md: o registro rlAdmGerenciaCnes capta as trocas documentadas do Rio?"""
import pandas as pd, numpy as np, glob, os
B=os.path.expanduser("~/mnt/TCC/03. Dados"); D=f"{B}/13. Expansao nacional (viabilidade)"
fr=[]
for f in sorted(glob.glob(f"{D}/01. Snapshots/*.csv")):
    x=pd.read_csv(f,sep=";",dtype=str,encoding="latin1"); x=x.iloc[:,:4]; x.columns=["cnpj","unid","ini","fim"]; x["snap"]=f[-10:-4]; fr.append(x)
r=pd.concat(fr); r=r[r.unid.str[:6]=="330455"].copy()
r["CNES"]=r.unid.str[6:13]
for c in ["ini","fim"]: r[c+"_d"]=pd.to_datetime(r[c],dayfirst=True,errors="coerce")
# uniao sem duplicatas (cnpj, unidade, inicio); se o mesmo registro tem fins diferentes entre snapshots, fica o do snapshot mais recente
r=r.sort_values("snap").drop_duplicates(["cnpj","unid","ini"],keep="last")
mi=lambda d: d.dt.year*12+d.dt.month-1
r["i"]=mi(r.ini_d); r["f"]=mi(r.fim_d)
u=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/04. Tabelas de apoio (unidades e equipes)/cnes_ap_ano.csv.gz",dtype=str)
u=u[u.tem_esf=="True"]
T=range(2009*12, 2026*12+10)
def gset(sub,t): return frozenset(sub[(sub.i<=t)&(sub.f.isna()|(sub.f>=t))].cnpj)
ch={}  # CNES -> set of months with change
for cn,sub in r.groupby("CNES"):
    prev=gset(sub,T[0]); s=set()
    lo=int(sub.i.min())-1
    for t in range(max(T[0],lo),T[-1]+1):
        g=gset(sub,t)
        if g!=prev: s.add(t)
        prev=g
    ch[cn]=s
t3=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv",dtype=str)
t3["d"]=pd.to_datetime(t3.data_inicio,dayfirst=True); t3["m0"]=t3.d.dt.year*12+t3.d.dt.month-1+(t3.d.dt.day>15).astype(int)
rows=[]
for _,x in t3.iterrows():
    un=u[(u.AP_fixa==x.AP)&(u.ano==str(x.d.year))].CNES.unique()
    nreg=sum(1 for c in un if c in ch)
    hit=[c for c in un if any(x.m0-2<=t<=x.m0+2 for t in ch.get(c,()))]
    mods=[t for c in un for t in ch.get(c,()) if abs(t-x.m0)<=6]
    mod=pd.Series(mods).mode().iloc[0]-x.m0 if mods else np.nan
    rows.append(dict(troca=f"{x.AP}/{x.ano_troca}",gestor_saida=x.gestor_saida,gestor_entrada=x.gestor_entrada,m0=f"{x.m0//12}-{x.m0%12+1:02d}",
        n_unid_esf=len(un),n_no_registro=nreg,n_mudanca_janela=len(hit),share=round(len(hit)/max(len(un),1),3),
        captada=len(hit)/max(len(un),1)>=0.5,captada_frouxa=len(hit)>=1,erro_modal_meses=mod,amostra=("2019-2022" if int(x.ano_troca)>=2019 else "2011-2015")))
res=pd.DataFrame(rows); res.to_csv(f"{D}/03. Resultados/P0_captura_por_troca.csv",index=False,encoding="utf-8-sig")
pd.set_option("display.width",250); print(res.to_string())
for a,g in res.groupby("amostra"): print(a,"recall",g.captada.sum(),"/",len(g),round(g.captada.mean(),3),"| frouxa",g.captada_frouxa.sum(),"| erro modal mediano",g.loc[g.captada,"erro_modal_meses"].median())
# falsos positivos 2019-2022
m0s=t3.groupby("AP_fixa" if "AP_fixa" in t3 else "AP").m0.apply(list).to_dict()
det=[]
for ap in sorted(u.AP_fixa.unique()):
    for t in range(2019*12,2023*12):
        un=u[(u.AP_fixa==ap)&(u.ano==str(t//12))].CNES.unique()
        if len(un)==0: continue
        sh=np.mean([t in ch.get(c,()) for c in un])
        if sh>=0.5: det.append(dict(AP=ap,mes=f"{t//12}-{t%12+1:02d}",share=round(sh,3),bate=any(abs(t-m)<=2 for m in m0s.get(ap,[]))))
det=pd.DataFrame(det); det.to_csv(f"{D}/03. Resultados/P0_eventos_detectados_2019_2022.csv",index=False,encoding="utf-8-sig")
print(det.to_string()); 
if len(det): print("precisao (meses-AP):",det.bate.sum(),"/",len(det),round(det.bate.mean(),3))
esf=u[u.ano.isin(["2019","2020","2021","2022"])].CNES.unique(); print("cobertura ESF 2019-22 no registro:",round(np.mean([c in ch for c in esf]),3),len(esf))
print("registros Rio:",len(r),"unidades:",r.CNES.nunique())
