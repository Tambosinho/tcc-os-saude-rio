"""EXPLORATORIO, NAO pre-registrado: destino das saidas segundo D1/D2 (tres tipos)."""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.argv=[sys.argv[0],"none"]; exec(open("23_mecanismos_testes.py").read().split("T=sys.argv[1]")[0])
P=pd.read_csv(f"{D}/05. Painel nacional/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str},usecols=["u","estoque","n_sai","n_mun","n_out","n_fora","t","CO_UNIDADE","mun"]); P=P[P.mun!="330455"]
V=pd.read_csv(R+"MC_M3_variaveis.csv"); out=[]
for d in ["D1","D2"]:
    X=painel(V,P).merge(V[["u","tipo",d]],on="u",how="left"); regs=["Bm","Bp"]
    for t in ["TT","PT","TP"]:
        for c in ["J","P3"]: X[f"{c}_{t}"]=X[c]*(X.tipo==t); regs.append(f"{c}_{t}")
    mu=V[d].mean(); X["JxD"]=X.J*(X[d].fillna(mu)-mu); regs.append("JxD")
    for yv in ["n_mun","n_out","n_fora"]:
        out.append(est(X,100*X[yv]/X.estoque,regs,f"EXPL {d} destino {yv}").loc[["J_TT","J_PT","JxD"]])
pd.concat(out).to_csv(R+"MC_M3b_destino_exploratorio.csv",encoding="utf-8-sig")
