import os,pickle,numpy as np,pandas as pd
from scipy.stats import spearmanr
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/11. Ordem da transicao/02. Resultados"
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
P=pickle.load(open("/tmp/cn/cs_tb.pkl","rb")); RES=pickle.load(open("/tmp/cn/osinfo_agg.pkl","rb"))["RES"]
EV=[("2.1/2020",202003,"viva","019/2014"),("3.1/2020",202003,"viva","030/2014"),("4.0/2020",202008,"fas","002/2020"),("2.2/2021",202103,"instituto_gnosis","007/2015"),
("2.1/2021",202104,"riosaude","013/2020"),("3.1/2021",202104,"riosaude","017/2020"),("3.3/2021",202105,"riosaude","016/2020"),("5.2/2021",202105,"riosaude","061/2019"),
("5.1/2021",202108,"riosaude","062/2019"),("5.3/2021",202108,"fas","007/2020"),("4.0/2022",202205,"instituto_gnosis","008/2020")]
EXC=pd.read_csv(f"{B}/14. Rio - frentes de valor/06. Custo de sair (rescisao)/02. Resultados/RE_osinfo_por_troca.csv").set_index("troca").excesso
rows=[]
for tr,m0,s,c in EV:
    ap=tr.split("/")[0]; S=seq(m0); d0=P[S-1]; d0=d0[d0.AP==ap]; old=d0.emp.mode().iat[0]; ids=set(d0.p); A=None; sh={}
    for k in range(-1,7):
        d=P[S+k]; d=d[d.p.isin(ids)&(d.AP==ap)]; sh[k]=round(100*(d.emp==old).mean())
        if A is None and sh[k]<50: A=k
    pr={k:len(RES.get((s,c,ym_(S+k)),(0,set(),0))[1]) for k in range(-3,7)}; Rk=max(pr,key=pr.get)
    rows.append(dict(troca=tr,OS_sai=s,A=A,Rk=Rk,pico=pr[Rk],L=Rk-A,excesso=EXC.get(tr,np.nan),pct_antigo_k=sh))
T=pd.DataFrame(rows); pd.set_option("display.width",250); print(T.drop(columns="pct_antigo_k").to_string(index=False))
T["grupo"]=np.where(T.L>=2,"L>=2",np.where(T.L==1,"L=1","L<=0"))
print("\nexcesso medio por grupo:",T.groupby("grupo").excesso.agg(["count","mean"]).round(1).to_dict())
r,p=spearmanr(T.L,T.excesso); print(f"Spearman L x excesso: {r:.2f} (p={p:.3f}, n={len(T)})")
R=T[T.OS_sai=="riosaude"]; print("dentro da RioSaude:",R[["troca","L","excesso"]].to_dict("records"))
T.to_csv(f"{OUT}/ORDEM_por_troca.csv",index=False,encoding="utf-8-sig")
