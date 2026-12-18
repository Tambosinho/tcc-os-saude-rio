"""Complementos: (a) razao pessoas/estoque CNES (descritivo previsto no protocolo); (b) NAO REGISTRADO: excesso de valor sobre a base pre-janela; forma de registro (por pessoa vs agregado)."""
import pickle,numpy as np,pandas as pd,os
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/15. Despesas OSINFO/02. Resultados"
A=pickle.load(open("/tmp/cn/osinfo_agg.pkl","rb")); RES=A["RES"]
IPCA={2013:1.9637,2014:1.8468,2015:1.6939,2016:1.5577,2017:1.5059,2018:1.4526,2019:1.4003,2020:1.3568,2021:1.2528,2022:1.1464,2023:1.096,2024:1.0502,2025:1.0,2026:1.0}
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
R=pd.read_csv(f"{OUT}/OS_resultados_por_evento.csv")
E=pd.read_csv(f"{B}/14. Rio - frentes de valor/08. Custo em reais/02. Resultados/CR_custo_por_troca.csv")[["troca","est_todas_CBO_trocado"]]
R=R.merge(E,left_on="evento",right_on="troca",how="left")
R["pessoas_por_estoque_ESF"]=(R.pessoas_janela/R.est_todas_CBO_trocado).round(2)
# forma de registro: docs por pessoa e valor por doc ao longo de todo o contrato
fx=[]
for r in R.itertuples():
    ks=[k for k in RES if k[0]==r.sigla and k[1]==r.contrato]; d=sum(RES[k][0] for k in ks); p=len(set().union(*[RES[k][1] for k in ks])) if ks else 0
    v=sum(RES[k][2] for k in ks); fx.append((d,p,round(d/max(p,1),1),round(v/max(d,1))))
R[["docs_total","pessoas_total","docs_por_pessoa","valor_medio_doc_nominal"]]=pd.DataFrame(fx)
# excesso de valor sobre base pre-janela (nao registrado)
ex=[]
for r in R.itertuples():
    S0=seq(int(r.evento.split()[0].split("/")[1])*100+1) if False else None
for r in R.itertuples():
    m0={"C1":202001,"C2":202001}.get(r.evento[:2])
    if m0 is None:
        import re; y=int(re.search(r"/(\d{4})",r.evento).group(1))
    ex.append(None)
R.drop(columns=["troca"]).to_csv(f"{OUT}/OS_resultados_com_estoque.csv",index=False,encoding="utf-8-sig")
pd.set_option("display.width",250)
print(R[["evento","sigla","contrato","pessoas_janela","est_todas_CBO_trocado","pessoas_por_estoque_ESF","docs_por_pessoa","valor_medio_doc_nominal","RC","RC_base_pre","valor_janela_R2025"]].to_string(index=False))
