"""NAO REGISTRADO: sensibilidades descritivas do M1 (sem bootstrap)."""
import os,numpy as np,pandas as pd,importlib.util,sys
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/07. RioSaude empregador estavel/02. Resultados"
seq=lambda ym:(ym//100)*12+ym%100-1
C0=pd.read_csv(f"{OUT}/F4_celulas.csv.gz",dtype={"u":str,"AP":str}); C0["rs"]=(C0.cls=="RS").astype(float)
def demean(v,cs,w):
    v=v.astype(float).copy()
    for _ in range(300):
        mx=0
        for c in cs: m=np.bincount(c,w*v)/np.bincount(c,w); v-=m[c]; mx=max(mx,np.abs(m).max())
        if mx<1e-9: break
    return v
def b(d,y,fe=("AP","s")):
    cs=[pd.factorize(d[c].astype(str))[0] for c in fe]; w=d.n.values.astype(float); x=demean(d.rs.values,cs,w); yy=demean((100*d[y]/d.n).values,cs,w); return np.sum(w*x*yy)/np.sum(w*x*x)
out=[]
def rep(nome,d):
    r=dict(variante=nome,b_y1=round(b(d,"y1"),2),b_y2=round(b(d,"y2"),2),pm_RS=int(d[d.rs==1].n.sum())); out.append(r); print(r)
rep("principal",C0)
rep("RS so no periodo de gestao (ate 2021-08)",C0[~((C0.rs==1)&(C0.s>seq(202108)))])
for ap in ["2.1","3.1","3.3","5.1","5.2"]: rep(f"sem AP {ap}",C0[C0.AP!=ap])
rep("sem 2020 (pandemia, 1o ano)",C0[(C0.s<seq(202003))|(C0.s>seq(202012))])
print("\nTaxas brutas no periodo de gestao RS (2019-07..2021-08), meses limpos:")
P=C0[(C0.s>=seq(201907))&(C0.s<=seq(202108))]; g=P.groupby("cls")[["n","y1","y2"]].sum(); g["y1_%"]=100*g.y1/g.n; g["y2_%"]=100*g.y2/g.n; g["mudou_unid_ficou_rede_%"]=g["y1_%"]-g["y2_%"]; print(g.round(1))
pd.DataFrame(out).to_csv(f"{OUT}/F4_sensibilidades_nao_registradas.csv",index=False,encoding="utf-8-sig"); g.round(2).to_csv(f"{OUT}/F4_taxas_brutas_periodo_RS.csv",encoding="utf-8-sig")
