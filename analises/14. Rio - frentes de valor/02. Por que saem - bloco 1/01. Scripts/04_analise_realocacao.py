"""01_ADENDO_REALOCACAO_NA_REDE: excesso de saida para outra ESF e origem de entrantes, por tipo de AP."""
import os, numpy as np, pandas as pd
OUT=os.path.expanduser("~/mnt/TCC/03. Dados/14. Rio - frentes de valor/02. Por que saem - bloco 1/02. Resultados")
X=pd.read_csv(f"{OUT}/B1a_ap_mes_realocacao.csv").fillna(0); T=X[X.grupo=="troca"].reset_index(drop=True); Bs=X[X.grupo=="base"]
TIP=["mesmaAP","APcomTroca","APsemTroca"]
def tb(T_,num,den,cond=None):
    w=T_.groupby("AP")[den].sum(); b=(Bs if cond is None else Bs[Bs[cond]==1]).groupby("AP").sum(numeric_only=True)
    if num not in b: return 0.0
    return float(((b[num]/b[den]).reindex(w.index)*w).sum()/w.sum())
def calc(T_):
    o={}
    for h in (3,12):
        tot_exc=100*(T_.sai.sum()/T_.est.sum()-tb(T_,"sai","est"))
        for t in TIP:
            c=f"d{h}_outra_ESF_{t}"; tt=100*T_.get(c,pd.Series(0)).sum()/T_.est.sum(); bb=100*tb(T_,c,"est","h12_ok" if h==12 else None)
            o[f"h{h}_{t}"]=(tt,bb,tt-bb)
        o[f"h{h}_tot"]=tot_exc
    for t in TIP:
        c=f"o_ESF_outra_OS_{t}"; o[f"orig_{t}"]=(T_.get(c,pd.Series(0)).sum()/T_.entr.sum(),tb(T_,c,"entr"))
    return o
r=calc(T); rng=np.random.default_rng(20261123); bs=[calc(T.iloc[rng.integers(0,len(T),len(T))].reset_index(drop=True)) for _ in range(1000)]
for h in (3,12):
    print(f"\nDestino 'outra ESF' em m+{h} (por 100 de estoque); excesso total de saida {r[f'h{h}_tot']:.1f}")
    for t in TIP:
        tt,bb,ex=r[f"h{h}_{t}"]; lo,hi=np.percentile([b[f'h{h}_{t}'][2]/b[f'h{h}_tot'] for b in bs],[2.5,97.5])
        print(f"  {t:12s} troca {tt:5.1f} | base {bb:5.1f} | excesso {ex:5.1f} = {100*ex/r[f'h{h}_tot']:4.0f}% do excesso total [IC {100*lo:.0f}%, {100*hi:.0f}%]")
print("\nOrigem dos entrantes vindos da ESF de outra OS (% dos entrantes)")
for t in TIP: a,b=r[f"orig_{t}"]; print(f"  {t:12s} troca {100*a:5.1f}% | base {100*b:5.1f}%")
print("\nPor troca: % das saidas que vao para outra ESF (mesma AP / AP com troca / AP sem troca) em m+3")
for _,x in T.iterrows():
    s=x.sai; print(f"  {x.AP}/{str(int(x.ym))[:4]}: saidas {int(s)} | " + " | ".join(f"{t} {100*x.get(f'd3_outra_ESF_{t}',0)/s:4.0f}%" for t in TIP))
