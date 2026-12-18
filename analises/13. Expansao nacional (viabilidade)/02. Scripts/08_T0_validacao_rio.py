"""T0 do 03_PRE_REGISTRO_BATERIA_NACIONAL.md: mesmo codigo no Rio, com as trocas documentadas."""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(__file__)); from fe_nac import fe_ols
B=os.path.expanduser("~/mnt/TCC/03. Dados"); D=f"{B}/13. Expansao nacional (viabilidade)"
P=pd.read_csv(f"{D}/05. Painel nacional/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str}); P=P[P.mun=="330455"].copy()
u=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/04. Tabelas de apoio (unidades e equipes)/cnes_ap_ano.csv.gz",dtype=str)
P["CNES"]=P.CO_UNIDADE.str[6:13]; P["ano"]=(P.t//12).astype(str)
P=P.merge(u[u.tem_esf=="True"][["ano","CNES","AP_fixa"]],on=["ano","CNES"],how="inner")
t3=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv",dtype=str)
t3["d"]=pd.to_datetime(t3.data_inicio,dayfirst=True); t3["m0"]=t3.d.dt.year*12+t3.d.dt.month-1+(t3.d.dt.day>15).astype(int)
ev=t3[t3.ano_troca.astype(int)>=2019].groupby("AP").m0.apply(list).to_dict()
def ind(r):
    ks=[r.t-m for m in ev.get(r.AP_fixa,[])]
    J=any(0<=k<=2 for k in ks); P3=(not J) and any(-3<=k<=-1 for k in ks); Bp=(not J and not P3) and any(3<=k<=12 for k in ks); Bm=(not (J or P3 or Bp)) and any(-12<=k<=-4 for k in ks)
    return pd.Series([J,P3,Bm,Bp]).astype(float)
P[["J","P3","Bm","Bp"]]=P.apply(ind,axis=1)
P["y1"]=100*P.n_sai/P.estoque
w=P.estoque.values.astype(float); gs=[pd.factorize(P.u)[0],pd.factorize(P.t)[0]]
r,G=fe_ols(P.y1.values,P[["J","P3","Bm","Bp"]].values,w,gs,P.AP_fixa.values,["J","P3","Bm","Bp"])
print("N",len(P),"unidades",P.u.nunique(),"clusters(AP)",G); print(r.round(3).to_string())
print("base y1 media ponderada fora das janelas:",round(np.average(P.y1[(P.J+P.P3+P.Bm+P.Bp)==0],weights=P.estoque[(P.J+P.P3+P.Bm+P.Bp)==0]),2))
ok=r.loc["J","coef"]>0 and r.loc["J","p"]<0.10; print("T0:", "REPRODUZ" if ok else "NAO REPRODUZ")
r.to_csv(f"{D}/03. Resultados/B_T0_validacao_rio.csv",encoding="utf-8-sig")
