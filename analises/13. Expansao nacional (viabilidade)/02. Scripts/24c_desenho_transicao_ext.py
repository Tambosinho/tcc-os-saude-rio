"""09 R5 (codigo do 24, janela estendida). 07_PRE_REGISTRO_MECANISMOS.md: M3 (exposicao D0, entrante conhecido D1, convivencia D2)."""
import pandas as pd, numpy as np, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.argv=[sys.argv[0],"none"]; exec(open("23b_mecanismos_testes_ext.py").read().split("T=sys.argv[1]")[0])
MS="00394544"
C=pd.read_csv(f"{D}/05b. Painel nacional estendido/celulas_grupo.csv.gz",dtype={"CO_UNIDADE":str,"emp":str}); C.loc[C.emp==MS,"emp"]="PROPRIO"
C=C.groupby(["CO_UNIDADE","emp","t"],as_index=False).est.sum(); C["mun"]=C.CO_UNIDADE.str[:6]
S=pd.concat([amostra(t) for t in ["TT","PT","TP"]]).sort_values("m0").drop_duplicates("u")
c0=C.merge(S[["CO_UNIDADE","m0"]],left_on=["CO_UNIDADE","t"],right_on=["CO_UNIDADE","m0"])
tot=c0.groupby("CO_UNIDADE").est.sum()
S=S.set_index("CO_UNIDADE")
S["D0"]=[c0[(c0.CO_UNIDADE==cu)&(c0.emp==r.A)].est.sum()/tot.get(cu,np.nan) for cu,r in S.iterrows()]
S["D2"]=[float(c0[(c0.CO_UNIDADE==cu)&(c0.emp==r.B)].est.sum()>0) for cu,r in S.iterrows()]
Cm=C.set_index(["mun","emp","t"]).sort_index(); presm=C.groupby(["mun","emp","t"]).CO_UNIDADE.apply(set)
def d1(cu,r):
    s=presm.get((cu[:6],r.B,r.m0),set()); return float(len(s-{cu})>0)
S["D1"]=[d1(cu,r) for cu,r in S.iterrows()]; S=S.reset_index()
print(S.groupby("tipo")[["D0","D1","D2"]].agg(["mean","count"]).round(3).to_string())
S[["u","CO_UNIDADE","tipo","A","B","m0","D0","D1","D2"]].to_csv(R+"MC_EXT_M3_variaveis.csv",index=False)
Pp=P.copy(); out=[]
def roda(Ss,porTipo,inter,nome):
    X=painel(Ss,Pp).merge(Ss[["u","tipo","D0","D1","D2"]],on="u",how="left")
    regs=["Bm","Bp"]
    if porTipo:
        for t in ["TT","PT","TP"]:
            for c in ["J","P3"]: X[f"{c}_{t}"]=X[c]*(X.tipo==t); regs.append(f"{c}_{t}")
    else: regs=["J","P3"]+regs
    for d in inter:
        mu=Ss[d].mean(); X[f"JxD{d[1]}"]=X.J*(X[d].fillna(mu)-mu); regs.append(f"JxD{d[1]}")
    X=X[X.k.isna()|X.D0.notna()]
    return est(X,100*X.n_sai/X.estoque,regs,nome)
TT=S[S.tipo=="TT"]
for inter,lab in [(["D0"],"D0"),(["D1"],"D1"),(["D2"],"D2"),(["D0","D1","D2"],"conjunto")]:
    out.append(roda(TT,False,inter,f"M3 TT {lab} (interacoes centradas na media)"))
    out.append(roda(S,True,inter,f"M3 tres tipos {lab} (interacoes centradas, comuns)"))
pd.concat(out).to_csv(R+"MC_EXT_M3.csv",encoding="utf-8-sig")
