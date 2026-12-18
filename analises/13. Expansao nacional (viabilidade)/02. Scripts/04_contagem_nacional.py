"""01_DEFINICAO_CONTAGEM_NACIONAL.md: conta trocas estritas (raiz A->B entre t-3 e t+3) em unidades de APS (TP_UNIDADE 01/02)."""
import pandas as pd, numpy as np, glob, os
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)")
fr=[]
for f in sorted(glob.glob(f"{D}/01. Snapshots/rlAdmGerenciaCnes*.csv")):
    x=pd.read_csv(f,sep=";",dtype=str,encoding="latin1").iloc[:,:4]; x.columns=["cnpj","unid","ini","fim"]; x["snap"]=f[-10:-4]; fr.append(x)
r=pd.concat(fr).sort_values("snap").drop_duplicates(["cnpj","unid","ini"],keep="last")
e=pd.read_csv(f"{D}/01. Snapshots/tbEstabelecimento202610.csv",sep=";",dtype=str,encoding="latin1",usecols=["CO_UNIDADE","CO_CNES","TP_UNIDADE","CO_MUNICIPIO_GESTOR","NO_FANTASIA"])
aps=e[e.TP_UNIDADE.isin(["01","02"])]
print("registros:",len(r),"unidades no registro:",r.unid.nunique(),"| no registro e APS:",r.unid.isin(aps.CO_UNIDADE).sum(),r[r.unid.isin(aps.CO_UNIDADE)].unid.nunique(),"| unidades do registro fora do tbEst:",(~r.unid.drop_duplicates().isin(e.CO_UNIDADE)).sum())
r=r[r.unid.isin(aps.CO_UNIDADE)].copy()
for c in ["ini","fim"]: d=pd.to_datetime(r[c],dayfirst=True,errors="coerce"); r[c[0]]=d.dt.year*12+d.dt.month-1
r["raiz"]=r.cnpj.str[:8]
T0,T1=2019*12+3,2025*12+8
ev=[]
for un,sub in r.groupby("unid"):
    if sub.raiz.nunique()<2: continue
    def rz(t): return frozenset(sub[(sub.i<=t)&(sub.f.isna()|(sub.f>=t))].raiz)
    hits=[t for t in range(T0,T1+1) if (lambda a,b: a and b and (a-b) and (b-a))(rz(t-3),rz(t+3))]
    if not hits: continue
    runs=[[hits[0]]]
    for t in hits[1:]:
        if t==runs[-1][-1]+1: runs[-1].append(t)
        else: runs.append([t])
    for run in runs:
        t=run[len(run)//2]; a=rz(t-3); b=rz(t+3)
        ev.append(dict(unid=un,mun=un[:6],t=t,ano=t//12,mes=f"{t//12}-{t%12+1:02d}",de="|".join(sorted(a-b)),para="|".join(sorted(b-a)),meses_episodio=len(run)))
ev=pd.DataFrame(ev)
O=f"{D}/03. Resultados/"
ev.to_csv(O+"N0_eventos_estritos_unidade.csv",index=False,encoding="utf-8-sig")
print("episodios:",len(ev),"unidades:",ev.unid.nunique(),"municipios:",ev.mun.nunique(),"| fora do Rio: unidades",ev[ev.mun!="330455"].unid.nunique(),"municipios",ev[ev.mun!="330455"].mun.nunique())
print(ev.groupby("ano").size().to_string())
m=ev.groupby("mun").agg(episodios=("unid","size"),unidades=("unid","nunique"),meses_distintos=("mes","nunique")).sort_values("unidades",ascending=False)
print(m.head(25).to_string()); m.to_csv(O+"N0_por_municipio.csv",encoding="utf-8-sig")
b=ev.groupby(["mun","mes","de","para"]).size().rename("unidades").reset_index().sort_values("unidades",ascending=False)
b.to_csv(O+"N0_blocos_municipio_mes.csv",index=False,encoding="utf-8-sig")
print("blocos municipio-mes-par:",len(b),"| com >=3 unidades:",(b.unidades>=3).sum()); print(b.head(30).to_string())
