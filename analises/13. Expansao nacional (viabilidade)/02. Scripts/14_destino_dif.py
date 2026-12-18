"""Verificacao nao registrada: a maior parte do efeito sai da ESF do municipio? Outcome = (fora do municipio + fora da ESF) - (outra unidade no municipio)."""
import sys,os,pandas as pd,numpy as np
sys.argv=[sys.argv[0],"x"]; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"12_verificacao.py")).read().split("m=sys.argv[1]")[0])
out=[]
for tipo in ["TT","PT","TP"]:
    X,S=monta(P0[P0.mun!="330455"],E0[E0.mun!="330455"],tipo)
    y=(100*(X.n_out+X.n_fora-X.n_mun)/X.estoque).values; w=X.estoque.values.astype(float)
    r,G=fe_ols(y,X[["J","P3","Bm","Bp"]].values,w,[pd.factorize(X.u)[0],pd.factorize(X.t)[0]],X.mun.values,["J","P3","Bm","Bp"])
    print(tipo,"J (sai do municipio - fica no municipio):",round(r.loc["J","coef"],2),"ep",round(r.loc["J","ep"],2),"p",round(r.loc["J","p"],4),flush=True)
    out.append(dict(tipo=tipo,J_dif=r.loc["J","coef"],ep=r.loc["J","ep"],p=r.loc["J","p"]))
pd.DataFrame(out).to_csv(os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)/03. Resultados/V_destino_dif.csv"),index=False,encoding="utf-8-sig")
