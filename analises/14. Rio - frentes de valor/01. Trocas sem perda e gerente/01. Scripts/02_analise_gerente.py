"""00_PROTOCOLO_EXPLORATORIO_GERENTE.md: analises 1-5."""
import os, numpy as np, pandas as pd
from scipy.stats import t as tdist
OUT=os.path.expanduser("~/mnt/TCC/03. Dados/14. Rio - frentes de valor/01. Trocas sem perda e gerente/02. Resultados")
U=pd.read_csv(f"{OUT}/G_unidades_trocas.csv"); U=U[U.est>0]
wm=lambda g,c="excesso": np.average(g[c],weights=g.est)
print("== 1. Distribuicao do excesso por unidade (pp em 3 meses), por troca")
d=U.groupby("troca").apply(lambda g: pd.Series(dict(unid=len(g),excesso_pond=wm(g),p25=g.excesso.quantile(.25),mediana=g.excesso.median(),p75=g.excesso.quantile(.75),pct_sem_excesso=100*(g.excesso<=0).mean()))).sort_values("excesso_pond")
print(d.round(1).to_string()); d.to_csv(f"{OUT}/G1_distribuicao_por_troca.csv",encoding="utf-8-sig")
print(f"\nTodas: unidades-troca {len(U)}; excesso ponderado {wm(U):.1f}; mediana {U.excesso.median():.1f}; % sem excesso {100*(U.excesso<=0).mean():.0f}%")
print("\n== 2. Por status do gerente")
g=U.groupby("gerente").apply(lambda g: pd.Series(dict(n=len(g),estoque=g.est.sum(),excesso_pond=wm(g),S=wm(g,"S"),base=wm(g,"base"),mediana=g.excesso.median()))); print(g.round(1).to_string())
def reg(df):
    X=pd.get_dummies(df.gerente)[["G_sai","G_sem"]].astype(float).values; y=df.excesso.values; w=df.est.values.astype(float); tr=pd.factorize(df.troca)[0]
    def dm(v): 
        v=v.astype(float).copy()
        sw=np.bincount(tr,weights=w)
        if v.ndim==1: return v-(np.bincount(tr,weights=w*v)/sw)[tr]
        return np.column_stack([dm(v[:,j]) for j in range(v.shape[1])])
    Xd,yd=dm(X),dm(y); A=np.linalg.inv(Xd.T@(Xd*w[:,None])); b=A@(Xd*w[:,None]).T@yd; e=yd-Xd@b
    G=tr.max()+1; Sg=np.column_stack([np.bincount(tr,weights=Xd[:,j]*w*e,minlength=G) for j in range(2)]); N=len(y)
    V=A@(Sg.T@Sg)@A*G/(G-1)*(N-1)/(N-2-G); se=np.sqrt(np.diag(V)); return b,se,G
b,se,G=reg(U); p=2*tdist.sf(np.abs(b/se),G-1)
rng=np.random.default_rng(20261123); bp=[]
for _ in range(1999):
    V=U.copy(); V["gerente"]=V.groupby("troca").gerente.transform(lambda s: rng.permutation(s.values)); bp.append(reg(V)[0][0])
pperm=(1+(np.abs(bp)>=abs(b[0])).sum())/2000
print(f"\nRegressao (ref = G_fica; EF de troca; peso estoque): G_sai {b[0]:+.2f} (ep {se[0]:.2f}, p t(19) {p[0]:.3f}, p permutacao {pperm:.3f}) | G_sem {b[1]:+.2f} (ep {se[1]:.2f}, p {p[1]:.3f})")
print("REGRA DE ENFOQUE:", "CANDIDATA" if (b[0]>=3 and pperm<0.10) else "SEM SINAL SUFICIENTE")
print("\n== 3. Endogeneidade: entre G_sai, gerente ja ausente em m0:", f"{100*U[U.gerente=='G_sai'].ger_saiu_ja_em_m0.mean():.0f}%", "de", (U.gerente=='G_sai').sum())
print("\n== 4. Excesso por OS (media simples por troca do excesso ponderado)")
T=U.groupby(["troca","entra_os","sai_os"]).apply(wm).rename("exc").reset_index()
print("ENTRA:", T.groupby("entra_os").exc.agg(["count","mean"]).round(1).sort_values("mean").to_dict("index"))
print("SAI:", T.groupby("sai_os").exc.agg(["count","mean"]).round(1).sort_values("mean").to_dict("index"))
print("\n== 5. Covariaveis (correlacao com excesso, ponderada, unidades-troca)")
for cv in ["est","prop_med","prop_vet12"]:
    z=U.dropna(subset=[cv]); m=lambda v: np.average(v,weights=z.est); cx=z[cv]-m(z[cv]); cy=z.excesso-m(z.excesso)
    print(cv, round(m(cx*cy)/np.sqrt(m(cx**2)*m(cy**2)),3))
q=U.assign(tam=pd.qcut(U.est,3,labels=["pequena","media","grande"])).groupby("tam").apply(wm); print("por tercil de tamanho:",q.round(1).to_dict())
pd.DataFrame(dict(coef=b,ep=se,p=p,p_perm=[pperm,np.nan]),index=["G_sai","G_sem"]).to_csv(f"{OUT}/G2_regressao_gerente.csv",encoding="utf-8-sig"); g.to_csv(f"{OUT}/G2_por_status.csv",encoding="utf-8-sig")
