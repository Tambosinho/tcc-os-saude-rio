"""00_PROTOCOLO_RAIS_2022.md (md5 1f8114ae...)."""
import pandas as pd,numpy as np,os
from scipy.stats import poisson
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/10. RAIS 2022 rescisao/02. Resultados"
r=pd.read_csv(f"{B}/14. Rio - frentes de valor/08. Custo em reais/00. Dados RAIS/rais2022_rio_cbo_saude.csv.gz",sep=";",encoding="latin-1",dtype=str); r.columns=[c.strip() for c in r.columns]
for c in ["Mês Desligamento","Motivo Desligamento","CBO Ocupação 2002","Natureza Jurídica","CNAE 2.0 Subclasse"]: r[c]=r[c].str.strip()
r["ten"]=pd.to_numeric(r["Tempo Emprego"].str.strip().str.replace(",",".",regex=False),errors="coerce")
OS=r["Natureza Jurídica"].isin(["3999","3069"]); JAN=["04","05","06","07"]; BASE=["01","02","03","08","09","10","11","12"]
def serie(m,mot): d=r[m&(r["Motivo Desligamento"]==mot)]; return d["Mês Desligamento"].value_counts().reindex([f"{i:02d}" for i in range(1,13)],fill_value=0)
def avalia(nome,m,regra=False):
    s11=serie(m,"11"); s21=serie(m,"21"); w=s11[JAN].sum(); b=s11[BASE].mean(); p=poisson.sf(w-1,max(b,1e-9)*4)
    w21=s21[JAN].sum(); b21=s21[BASE].mean()
    out=dict(universo=nome,mot11_janela=int(w),mot11_base_media=round(b,2),razao_medias=round((w/4)/b,1) if b>0 else np.inf,p_poisson=p,mot21_janela=int(w21),mot21_base_media=round(b21,2),razao21=round((w21/4)/b21,2) if b21>0 else np.inf)
    if regra:
        c1=(w/4)>=5*b; c2=w>=115; c3=p<0.01; out["veredito"]="SUPORTADA" if (c1 and c2 and c3) else ("PARCIAL" if (c1 or c2 or c3) else "NAO SUPORTADA"); out["criterios"]=f"5x:{c1} >=115:{c2} p<0.01:{c3}"
    print(out); print("   mes a mes motivo 11:",s11.to_dict()); print("   mes a mes motivo 21:",s21.to_dict()); return out
res=[]
res.append(avalia("PRINCIPAL: OS, medico+enfermeiro ESF",OS&r["CBO Ocupação 2002"].isin(["225142","223565"]),True))
d=r[OS&r["CBO Ocupação 2002"].isin(["225142","223565"])&(r["Motivo Desligamento"]=="11")&r["Mês Desligamento"].isin(JAN)]
print("S3 tempo de emprego (meses) dos demitidos s/ justa causa na janela: mediana",d.ten.median(),"media",round(d.ten.mean(),1),"n",len(d))
res.append(avalia("S4: OS, med+enf+tecnico+ACS ESF",OS&r["CBO Ocupação 2002"].isin(["225142","223565","322245","515105"])))
res.append(avalia("S5: OS, CBO genericas com CNAE 8630599",OS&r["CBO Ocupação 2002"].isin(["225125","223505"])&(r["CNAE 2.0 Subclasse"]=="8630599")))
pd.DataFrame(res).to_csv(f"{OUT}/RAIS22_resultados.csv",index=False,encoding="utf-8-sig")
