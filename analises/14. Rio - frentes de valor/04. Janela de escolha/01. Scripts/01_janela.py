"""00_PROTOCOLO_JANELA_DE_ESCOLHA.md: J1-J4."""
import os, sys, time, numpy as np, pandas as pd
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/04. Janela de escolha/02. Resultados"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
M=f"{B}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro(); c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
ESF={"225142","223565"}; seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}
# coordenadas por CEP
cn=pd.read_csv(os.path.expanduser("~/mnt/Downloads/TCC_dados_AP/cnefe_cep_setor.csv"),dtype={"CEP":str}); cn["CEP"]=cn.CEP.str.zfill(8)
g8=cn.groupby("CEP").apply(lambda d: pd.Series(dict(lat=np.average(d.lat,weights=d.n),lon=np.average(d.lon,weights=d.n))))
cn["c5"]=cn.CEP.str[:5]; g5=cn.groupby("c5").apply(lambda d: pd.Series(dict(lat=np.average(d.lat,weights=d.n),lon=np.average(d.lon,weights=d.n))))
uc=cesf.sort_values("ano").drop_duplicates("CNES_u",keep="last")[["CNES_u","COD_CEP","AP_fixa"]].copy(); uc["CEP"]=uc.COD_CEP.fillna("").str.zfill(8)
uc=uc.join(g8,on="CEP"); m5=uc.lat.isna(); uc.loc[m5,["lat","lon"]]=uc.loc[m5,"CEP"].str[:5].map(lambda k: g5.loc[k].values if k in g5.index else [np.nan,np.nan]).tolist()
uc=uc.set_index("CNES_u"); C0=g8.loc["20010000"]
def km(a1,o1,a2,o2): return 6371*2*np.arcsin(np.sqrt(np.sin(np.radians(a2-a1)/2)**2+np.cos(np.radians(a1))*np.cos(np.radians(a2))*np.sin(np.radians(o2-o1)/2)**2))
uc["dist_centro"]=km(uc.lat,uc.lon,C0.lat,C0.lon); print("unidades com coordenada",uc.lat.notna().mean().round(3))
ZONA={"1.0":"Centro-Sul","2.1":"Centro-Sul","2.2":"Centro-Sul","3.1":"Norte","3.2":"Norte","3.3":"Norte","4.0":"Oeste","5.1":"Oeste","5.2":"Oeste","5.3":"Oeste"}
S0,S1=seq(201806),seq(202306); E={};APU={};ESFP={}
for s in range(S0,S1+1):
    ym=ym_(s); f=pd.read_csv(f"{M}/pf_rio_{ym}.csv.gz",dtype=str,keep_default_na=False,usecols=["CNES","CPF_PROF","CBO","VINCULAC"])
    f["CNES_u"]=f.CNES.replace(REC); u=cesf[cesf.ano==str(ym//100)].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa; f["AP"]=f.CNES_u.map(u)
    e=f[f.AP.notna()&f.CBO.isin(ESF)&~f.VINCULAC.str[:2].eq("05")].drop_duplicates(["CPF_PROF","CNES_u"])
    E[s]=e.groupby("CNES_u").CPF_PROF.apply(set).to_dict(); APU[s]=u.to_dict(); ESFP[s]=e.groupby("CPF_PROF").CNES_u.apply(set).to_dict()
print("lido",round(time.time()-T0),flush=True)
# rotatividade de base por unidade
rows=[]
for s in range(S0+1,S1-2):
    p=s-1
    for u,st in E[p].items():
        ap=APU[p].get(u); 
        if ap is None or any(s-3<=t<=s+5 for t in trs.get(ap,[])): continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); rows.append((u,len(st),len(st-fica)))
R=pd.DataFrame(rows,columns=["u","est","sai"]).groupby("u").sum(); uc["rot_base"]=100*R.sai/R.est
mov=[]
for ap in trs:
    for s in range(S0+1,S1-3):
        is_tr=s in trs[ap]; clean=all(not(s-3<=t<=s+5) for t in trs[ap])
        if not(is_tr or clean): continue
        p=s-1
        for u,st in E[p].items():
            if APU[p].get(u)!=ap: continue
            fica=E[s+2].get(u,set())|E[s+3].get(u,set())
            for q in st-fica:
                vs=sorted(ESFP[s+3].get(q,set())-{u})
                if vs: v=vs[0]; mov.append(dict(grupo="troca" if is_tr else "base",AP=ap,s=s,troca=f"{ap}/{ym_(s)//100}" if is_tr else "",u=u,v=v,AP_v=APU[s+3].get(v),est_u=len(st),est_v=len(E[p].get(v,set()))))
Mv=pd.DataFrame(mov)
for a in ["rot_base","dist_centro"]:
    Mv[a+"_u"]=Mv.u.map(uc[a]); Mv[a+"_v"]=Mv.v.map(uc[a]); Mv["d_"+a]=Mv[a+"_v"]-Mv[a+"_u"]
Mv["d_tam"]=Mv.est_v-Mv.est_u; Mv["mesma_AP"]=Mv.AP_v==Mv.AP
Mv["dist_uv"]=km(Mv.u.map(uc.lat),Mv.u.map(uc.lon),Mv.v.map(uc.lat),Mv.v.map(uc.lon))
Mv["zona_u"]=Mv.AP.map(ZONA); Mv["zona_v"]=Mv.AP_v.map(ZONA)
pair=set(zip(Mv.AP,Mv.s,Mv.u,Mv.v)); Mv["reciproco"]=[(a,s,v,u) in pair for a,s,u,v in zip(Mv.AP,Mv.s,Mv.u,Mv.v)]
Mv.drop(columns=["u","v"]).to_csv(f"{OUT}/J_movimentos_agregaveis.csv",index=False,encoding="utf-8-sig")
T=Mv[Mv.grupo=="troca"]; Bm=Mv[Mv.grupo=="base"]
print(f"\nmovimentos: troca {len(T)} | base {len(Bm)} | % mesma AP: troca {100*T.mesma_AP.mean():.0f}% base {100*Bm.mesma_AP.mean():.0f}%")
print("\n== J1 direcao (destino - origem), media")
rng=np.random.default_rng(20261123); trocas=T.troca.unique()
for a,lab in [("d_rot_base","rotatividade de base (pp)"),("d_dist_centro","distancia ao Centro (km)"),("d_tam","tamanho (vinculos)")]:
    bt=[]; 
    for _ in range(1000):
        sm=rng.choice(trocas,len(trocas)); z=pd.concat([T[T.troca==k] for k in sm]); bt.append(z[a].mean()-Bm[a].mean())
    lo,hi=np.nanpercentile(bt,[2.5,97.5]); print(f"{lab:28s} troca {T[a].mean():+.2f} | base {Bm[a].mean():+.2f} | dif {T[a].mean()-Bm[a].mean():+.2f} IC [{lo:+.2f}, {hi:+.2f}]")
    if a=="d_rot_base": e1=(T[a].mean()<=-2) and (T[a].mean()-Bm[a].mean()<=-2) and hi<0
print("REGRA E-1:", "ESCOLHA DIRIGIDA SUPORTADA" if e1 else "NAO SUPORTADA")
print("\nPor subgrupo (troca): mesma AP / outra AP")
for k,g in T.groupby("mesma_AP"): print(f"  mesma_AP={k}: n {len(g)} | d_rot_base {g.d_rot_base.mean():+.2f} | d_dist_centro {g.d_dist_centro.mean():+.2f} km | dist u-v mediana {g.dist_uv.median():.1f} km")
for k,g in Bm.groupby("mesma_AP"): print(f"  [base] mesma_AP={k}: n {len(g)} | d_rot_base {g.d_rot_base.mean():+.2f} | d_dist_centro {g.d_dist_centro.mean():+.2f} km | dist u-v mediana {g.dist_uv.median():.1f} km")
print("\n== J2 proximidade: distancia origem-destino (km)")
for n,g in [("troca",T),("base",Bm)]: print(f"  {n}: mediana {g.dist_uv.median():.1f} | % ate 3 km {100*(g.dist_uv<=3).mean():.0f}%")
print("\n== J3 reciprocidade dentro da AP (mesma janela)")
rt=T[T.mesma_AP].reciproco.mean(); rb=Bm[Bm.mesma_AP].reciproco.mean(); print(f"  troca {100*rt:.1f}% | base {100*rb:.1f}%")
print("REGRA R-1:", "REORGANIZACAO INDICADA" if (rt>=.20 and rt>=2*rb) else "NAO INDICADA")
print("\n== J4 quem deixa a AP: matriz zona origem -> zona destino (troca) e base")
print(pd.crosstab(T[~T.mesma_AP].zona_u,T[~T.mesma_AP].zona_v,normalize="index").round(2))
print(pd.crosstab(Bm[~Bm.mesma_AP].zona_u,Bm[~Bm.mesma_AP].zona_v,normalize="index").round(2))
print(round(time.time()-T0),"s")
