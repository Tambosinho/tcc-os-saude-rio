"""Diagnostico (nao registrado): o que muda nos falsos positivos e nas trocas nao captadas."""
import pandas as pd, numpy as np, glob, os, collections
exec(open(os.path.join(os.path.dirname(__file__),"01_portao_rio.py")).read().split("t3=pd.read_csv")[0])
def mid(s): y,m=map(int,s.split("-")); return y*12+m-1
det=pd.read_csv(f"{D}/03. Resultados/P0_eventos_detectados_2019_2022.csv",dtype={"AP":str})
rows=[]
for _,x in det.iterrows():
    t=mid(x.mes); un=u[(u.AP_fixa==x.AP)&(u.ano==str(t//12))].CNES.unique()
    c=collections.Counter()
    for cn in un:
        if t in ch.get(cn,()):
            sub=r[r.CNES==cn]; a=gset(sub,t-1); b=gset(sub,t)
            ra=frozenset(z[:8] for z in a); rb=frozenset(z[:8] for z in b)
            tipo="vazio->cheio" if not a else "cheio->vazio" if not b else "mesma raiz (filial)" if ra==rb else "sobreposicao (A->A+B ou A+B->B)" if (a&b) else "troca de raiz"
            c[tipo]+=1
    rows.append(dict(AP=x.AP,mes=x.mes,bate=x.bate,**c))
o=pd.DataFrame(rows).fillna(0); print(o.to_string())
o.to_csv(f"{D}/03. Resultados/P0_diagnostico_tipos_de_mudanca.csv",index=False,encoding="utf-8-sig")
for cn_ap,mes in [("2.1","2021-04"),("4.0","2020-08"),("4.0","2022-05"),("5.1","2021-08")]:
    t=mid(mes); un=u[(u.AP_fixa==cn_ap)&(u.ano==str(t//12))].CNES.unique()
    cnt=collections.Counter()
    for cn in un:
        sub=r[r.CNES==cn]; cnt[(tuple(sorted(z[:8] for z in gset(sub,t-3))),tuple(sorted(z[:8] for z in gset(sub,t+3))))]+=1
    print(cn_ap,mes,dict(cnt))
