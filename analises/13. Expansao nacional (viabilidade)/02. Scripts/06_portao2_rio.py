"""02_PRE_REGISTRO_PORTAO2_EMPREGADOR.md: a mudanca do empregador principal dos vinculos de ESF capta as trocas do Rio?"""
import pandas as pd, numpy as np, glob, os
B=os.path.expanduser("~/mnt/TCC/03. Dados"); D=f"{B}/13. Expansao nacional (viabilidade)"
modo={}
for f in sorted(glob.glob(f"{D}/04. tbCargaHoraria ESF mensal/esf_*.csv.gz")):
    ym=f[-13:-7]; t=int(ym[:4])*12+int(ym[4:])-1
    x=pd.read_csv(f,sep=";",dtype=str); x=x[x.CO_UNIDADE.str.startswith("330455")]
    x["emp"]=np.where(x.EMP_RAIZ.notna()&(x.EMP_RAIZ!="00394544"),x.EMP_RAIZ,"PROPRIO")
    x["CNES"]=x.CO_UNIDADE.str[6:13]
    c=x.groupby(["CNES","emp"]).size().reset_index(name="n").sort_values(["CNES","n","emp"],ascending=[True,False,True])
    modo[t]=c.drop_duplicates("CNES").set_index("CNES").emp.to_dict()
T=sorted(modo); print("meses:",len(T),f"{T[0]//12}-{T[0]%12+1:02d} a {T[-1]//12}-{T[-1]%12+1:02d}")
u=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/04. Tabelas de apoio (unidades e equipes)/cnes_ap_ano.csv.gz",dtype=str); u=u[u.tem_esf=="True"]
def share(ap,t):
    if t-2 not in modo or t+2 not in modo: return np.nan,0
    un=[c for c in u[(u.AP_fixa==ap)&(u.ano==str(t//12))].CNES.unique() if c in modo[t-2] and c in modo[t+2]]
    if not un: return np.nan,0
    return np.mean([modo[t-2][c]!=modo[t+2][c] for c in un]),len(un)
t3=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv",dtype=str)
t3["d"]=pd.to_datetime(t3.data_inicio,dayfirst=True); t3["m0"]=t3.d.dt.year*12+t3.d.dt.month-1+(t3.d.dt.day>15).astype(int)
rows=[]
for _,x in t3[t3.ano_troca.astype(int)>=2019].iterrows():
    s=[(share(x.AP,t),t) for t in range(x.m0-2,x.m0+3)]
    best=max(s,key=lambda z: -1 if np.isnan(z[0][0]) else z[0][0])
    rows.append(dict(troca=f"{x.AP}/{x.ano_troca}",tipo=x.tipo,m0=f"{x.m0//12}-{x.m0%12+1:02d}",share_max=round(best[0][0],3),n_unid=best[0][1],erro=best[1]-x.m0,captada=best[0][0]>=0.5))
r=pd.DataFrame(rows); pd.set_option("display.width",220); print(r.to_string())
print("RECALL:",r.captada.sum(),"/",len(r),round(r.captada.mean(),3),"| erro mediano (captadas):",r[r.captada].erro.median(),"| share medio captadas:",round(r[r.captada].share_max.mean(),3))
r["grupo"]=np.where(r.tipo.str.contains("empresa publica"),"OS<->RioSaude","OS->OS"); print(r.groupby("grupo").captada.agg(["sum","size"]).to_string())
m0s=t3.groupby("AP").m0.apply(list).to_dict(); det=[]
for ap in sorted(u.AP_fixa.unique()):
    for t in range(2019*12+4,2022*12+8):
        sh,n=share(ap,t)
        if not np.isnan(sh) and sh>=0.5: det.append((ap,t,round(sh,2)))
ep=[]
for ap in sorted(set(a for a,_,_ in det)):
    ts=sorted(t for a,t,_ in det if a==ap); run=[ts[0]]
    for t in ts[1:]+[None]:
        if t is not None and t==run[-1]+1: run.append(t); continue
        ep.append(dict(AP=ap,inicio=f"{run[0]//12}-{run[0]%12+1:02d}",fim=f"{run[-1]//12}-{run[-1]%12+1:02d}",meses=len(run),share_max=max(s for a,tt,s in det if a==ap and tt in run),verdadeiro=any(abs(tt-m)<=2 for tt in run for m in m0s.get(ap,[]))))
        if t is not None: run=[t]
ep=pd.DataFrame(ep); print(ep.to_string()); print("PRECISAO:",ep.verdadeiro.sum(),"/",len(ep),round(ep.verdadeiro.mean(),3))
O=f"{D}/03. Resultados/"; r.to_csv(O+"P2_captura_por_troca.csv",index=False,encoding="utf-8-sig"); ep.to_csv(O+"P2_episodios_detectados.csv",index=False,encoding="utf-8-sig")
print("PORTAO:", "CUMPRIDO" if r.captada.mean()>=0.7 and ep.verdadeiro.mean()>=0.7 else "NAO CUMPRIDO")
