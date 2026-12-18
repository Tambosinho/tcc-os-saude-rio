"""00_PROTOCOLO_IC_EXCESSO: IC 95% por bootstrap de trocas para o excesso de saida em tres meses."""
import os, numpy as np, pandas as pd
B=os.path.expanduser("~/mnt/TCC/03. Dados/14. Rio - frentes de valor")
OUT=os.path.expanduser("~/mnt/TCC/03. Dados/16. Revisao 4.0 (IC do excesso)/02. Resultados")
X=pd.read_csv(f"{B}/02. Por que saem - bloco 1/02. Resultados/B1_ap_mes.csv"); T=X[X.grupo=="troca"].reset_index(drop=True); Bs=X[X.grupo=="base"]
baseAP=Bs.groupby("AP").sum(numeric_only=True); rb=(baseAP["sai"]/baseAP["est"])
def e1(T_):
    w=T_.groupby("AP")["est"].sum(); base=float((rb.reindex(w.index)*w).sum()/w.sum())
    return 100*T_.sai.sum()/T_.est.sum()-100*base, 100*T_.sai.sum()/T_.est.sum(), 100*base
U=pd.read_csv(f"{B}/01. Trocas sem perda e gerente/02. Resultados/G_unidades_trocas.csv")
def e2(U_): return float(np.average(U_.excesso, weights=U_.est))
trocas=U.troca.unique(); assert len(T)==20 and len(trocas)==20, (len(T),len(trocas))
rng=np.random.default_rng(20261123); R=9999
b1=[]; b2=[]
grp={t:U[U.troca==t] for t in trocas}
for _ in range(R):
    i=rng.integers(0,20,20); b1.append(e1(T.iloc[i].reset_index(drop=True))[0])
    j=rng.integers(0,20,20); b2.append(e2(pd.concat([grp[trocas[k]] for k in j])))
p1=e1(T); p2=e2(U)
res=pd.DataFrame([
 {"medida":"E1 excesso agregado (bloco 1)","ponto":p1[0],"saida_troca":p1[1],"saida_base":p1[2],"ic_inf":np.percentile(b1,2.5),"ic_sup":np.percentile(b1,97.5),"replicas":R,"trocas":20},
 {"medida":"E2 excesso por unidade-troca ponderado (frente 1)","ponto":p2,"saida_troca":np.nan,"saida_base":np.nan,"ic_inf":np.percentile(b2,2.5),"ic_sup":np.percentile(b2,97.5),"replicas":R,"trocas":20}])
res.to_csv(f"{OUT}/IC_excesso.csv",index=False,encoding="utf-8-sig"); print(res.round(2).to_string())
