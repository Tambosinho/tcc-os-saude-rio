"""Diagnostico (nao registrado): regra estrita de substituicao A->B (raiz CNPJ diferente) entre t-3 e t+3."""
import pandas as pd, numpy as np, os
exec(open(os.path.join(os.path.dirname(__file__),"01_portao_rio.py")).read().split("t3=pd.read_csv")[0])
def raiz(sub,t): return frozenset(z[:8] for z in gset(sub,t))
def subst(sub,t): a=raiz(sub,t-3); b=raiz(sub,t+3); return bool(a) and bool(b) and bool(b-a) and bool(a-b)
t3=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv",dtype=str)
t3["d"]=pd.to_datetime(t3.data_inicio,dayfirst=True); t3["m0"]=t3.d.dt.year*12+t3.d.dt.month-1+(t3.d.dt.day>15).astype(int)
SUB={cn:r[r.CNES==cn] for cn in r.CNES.unique()}
rec=[]
for _,x in t3[t3.ano_troca.astype(int)>=2019].iterrows():
    un=u[(u.AP_fixa==x.AP)&(u.ano==str(x.d.year))].CNES.unique()
    sh=max(np.mean([cn in SUB and subst(SUB[cn],t) for cn in un]) for t in range(x.m0-2,x.m0+3))
    rec.append(dict(troca=f"{x.AP}/{x.ano_troca}",share_max=round(sh,2),captada=sh>=0.5))
rec=pd.DataFrame(rec); print(rec.to_string()); print("recall estrito",rec.captada.sum(),"/",len(rec))
m0s=t3.groupby("AP").m0.apply(list).to_dict(); det=[]
for ap in sorted(u.AP_fixa.unique()):
    for t in range(2019*12,2023*12):
        un=u[(u.AP_fixa==ap)&(u.ano==str(t//12))].CNES.unique()
        sh=np.mean([cn in SUB and subst(SUB[cn],t) for cn in un])
        if sh>=0.5: det.append((ap,t,any(abs(t-m)<=2 for m in m0s.get(ap,[]))))
# agrupa meses consecutivos em episodios
ep=[]
for ap in sorted(set(a for a,_,_ in det)):
    ts=sorted(t for a,t,_ in det if a==ap); run=[ts[0]]
    for t in ts[1:]+[None]:
        if t is not None and t==run[-1]+1: run.append(t); continue
        ep.append((ap,f"{run[0]//12}-{run[0]%12+1:02d}",len(run),any(abs(tt-m)<=2 for tt in run for m in m0s.get(ap,[]))))
        if t is not None: run=[t]
ep=pd.DataFrame(ep,columns=["AP","inicio","meses","bate"]); print(ep.to_string()); print("precisao por episodio",ep.bate.sum(),"/",len(ep))
rec.to_csv(f"{D}/03. Resultados/P0_diag_recall_regra_estrita.csv",index=False,encoding="utf-8-sig"); ep.to_csv(f"{D}/03. Resultados/P0_diag_episodios_regra_estrita.csv",index=False,encoding="utf-8-sig")
