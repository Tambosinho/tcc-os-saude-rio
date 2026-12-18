"""00_PROTOCOLO_CUSTO_EM_REAIS.md (md5 d8b9681d...)."""
import os,sys,pickle,numpy as np,pandas as pd
B=os.path.expanduser("~/mnt/TCC/03. Dados"); D=f"{B}/14. Rio - frentes de valor/08. Custo em reais"; OUT=f"{D}/02. Resultados"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro(); c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
trs={ap:list(g.s0) for ap,g in TR.groupby("AP")}; clean=lambda ap,s: all(not(s-3<=t<=s+5) for t in trs.get(ap,[]))
IPCA=1.2528; ENC=1.23636
SAL={"225142":16505,"223565":6051,"322245":2384,"515105":1707}; TEN={"225142":8.1,"223565":8.4,"322245":8.5,"515105":32.7}
Dm={"5.2/2019":60,"5.1/2019":60,"4.0/2019":60,"1.0/2019":60,"5.2/2020":6,"5.1/2020":0,"2.1/2020":60,"3.1/2020":60,"4.0/2020":12,"5.3/2020":60,"2.2/2021":60,"2.1/2021":13,"3.1/2021":13,"3.3/2021":15,"5.2/2021":16,"5.1/2021":25,"5.3/2021":10,"3.2/2021":60,"4.0/2022":21,"1.0/2022":31}
# --- classificacao de unidades (R1) e excesso por unidade
E,APU,ESFP=pickle.load(open("/tmp/cn/viol_E.pkl","rb")); P=pickle.load(open("/tmp/cn/cs_tb.pkl","rb"))
S0,S1=seq(201806),seq(202306)
rows=[]
for s in range(S0+1,S1-2):
    for u,st in E[s-1].items():
        ap=APU[s-1].get(u)
        if ap is None or not clean(ap,s): continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); rows.append((u,len(st),len(st-fica)))
R=pd.DataFrame(rows,columns=["u","est","sai"]).groupby("u").sum(); rot=R.sai/R.est
def modal(s,ap): d=P[s]; d=d[d.AP==ap]; return d.groupby("u").emp.agg(lambda x:x.mode().iat[0])
# --- PF estoque por CBO em s-1
M=f"{B}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
EQ=pd.read_csv(f"{B}/06. Equipes mensais (A2)/03. Bases/equipes_esf_ap_mes.csv",dtype={"AP":str})
out=[]
for _,t in TR.iterrows():
    s=t.s0; pre=modal(s-1,t.AP); pos=modal(s+6,t.AP); mant={u for u in pre.index.intersection(pos.index) if pre[u]==pos[u]}
    f=pd.read_csv(f"{M}/pf_rio_{ym_(s-1)}.csv.gz",dtype=str,keep_default_na=False,usecols=["CNES","CPF_PROF","CBO","VINCULAC"]); f["u"]=f.CNES.replace(REC)
    apu=cesf[cesf.ano==str(ym_(s-1)//100)].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa; f=f[f.u.map(apu).eq(t.AP)&f.CBO.isin(SAL)&~f.VINCULAC.str[:2].eq("05")].drop_duplicates(["CPF_PROF","u","CBO"])
    f["troc"]=~f.u.isin(mant); est=f[f.troc].groupby("CBO").size().reindex(list(SAL),fill_value=0)
    d=Dm[t.troca]; folha=sum(est[k]*SAL[k] for k in SAL)
    c1b=sum(est[k]*SAL[k]*min(TEN[k],d) for k in SAL)*0.04*IPCA; c1a=sum(est[k]*SAL[k]*min(d,60) for k in SAL)*0.0706*IPCA
    # excesso (med+enf), unidades trocadas e mantidas
    exc_t=exc_m=st_t=0
    for u,x in E[s-1].items():
        if APU[s-1].get(u)!=t.AP or len(x)<3 or u not in rot.index: continue
        fica=E[s+2].get(u,set())|E[s+3].get(u,set()); ex=len(x-fica)-rot[u]*len(x)
        if u in mant: exc_m+=ex
        else: exc_t+=ex; st_t+=len(x)
    ndoc=est["225142"]; nenf=est["223565"]; pdoc=ndoc/max(ndoc+nenf,1)
    custo_exc=lambda m: (exc_t+exc_m)*(pdoc*SAL["225142"]+(1-pdoc)*SAL["223565"])*ENC*m*IPCA
    c2=0.056*3*ndoc*SAL["225142"]*ENC*IPCA
    neq=EQ[(EQ.AP==t.AP)&(EQ.ym==ym_(s-1))].n_eq.sum()
    out.append(dict(troca=t.troca,emp_trocado=st_t>0,est_med_enf_trocado=int(ndoc+nenf),est_todas_CBO_trocado=int(est.sum()),D=d,C1_baixo=c1b,C1_alto=c1a,C2=c2,C3_M1=custo_exc(1),C3_M3=custo_exc(3),C3_M6=custo_exc(6),saidas_excesso=exc_t+exc_m,exc_unid_trocadas=exc_t,equipes=neq,despesa_anual_AP=neq*2054e3))
T=pd.DataFrame(out)
# --- v: pedidos de demissao em meses sem troca (RAIS 2021)
r=pd.read_csv(f"{D}/00. Dados RAIS/rais2021_rio_cbo_saude.csv.gz",sep=";",encoding="latin-1",dtype=str); r.columns=[x.strip() for x in r.columns]
r=r[r["Natureza Jurídica"].isin(["3999","3069"])&r["CBO Ocupação 2002"].isin(["225142","223565"])&r["Mês Desligamento"].isin(["01","02","06","10","11","12"])]
v=(r["Motivo Desligamento"]=="21").mean(); nv=len(r)
print(f"v (pedidos de demissao / desligamentos, meses sem troca, RAIS 2021) = {v:.3f} (n={nv}); motivos: {r['Motivo Desligamento'].value_counts().to_dict()}")
for sname,s_ in [("s=0,585 (R1)",0.585),("s=0,815 (puros)",0.815)]:
    pass
mi=lambda x: x/1e6
cols=["C1_baixo","C1_alto","C2","C3_M1","C3_M3","C3_M6"]
print("\nPor troca (R$ milhoes de 2025):"); pd.set_option("display.width",250)
show=T[["troca","emp_trocado","D","est_todas_CBO_trocado","saidas_excesso"]+cols+["despesa_anual_AP"]].copy()
for k in cols+["despesa_anual_AP"]: show[k]=mi(show[k]).round(2)
show["saidas_excesso"]=show.saidas_excesso.round(0); print(show.to_string(index=False))
tot={k:T[k].sum() for k in cols}; trocado=T.emp_trocado
print("\nTOTAIS 20 trocas (R$ mi 2025):",{k:round(mi(v_),1) for k,v_ in tot.items()},"| saidas em excesso",round(T.saidas_excesso.sum()))
res=[]
for s_ in (0.585,0.815):
    for lab,c1,c3 in [("baixo",T.C1_baixo,T.C3_M1),("central",(T.C1_baixo+T.C1_alto)/2,T.C3_M3),("alto",T.C1_alto,T.C3_M6)]:
        total=c1+T.C2+c3; emp=c1+s_*(T.C2+c3)*trocado; evit=c1*v+s_*(T.C2+c3)*trocado
        res.append(dict(s=s_,cenario=lab,total=mi(total.sum()),parte_troca_empregador=mi(emp.sum()),evitavel_continuidade=mi(evit.sum()),desembolso_C1=mi(c1.sum()),pct_despesa_anual_APs=100*total.sum()/T.despesa_anual_AP.sum()))
Rz=pd.DataFrame(res).round(2); print("\nRESUMO (R$ milhoes de 2025, soma das 20 trocas):"); print(Rz.to_string(index=False))
T.round(0).to_csv(f"{OUT}/CR_custo_por_troca.csv",index=False,encoding="utf-8-sig"); Rz.to_csv(f"{OUT}/CR_resumo.csv",index=False,encoding="utf-8-sig")
# validacao 2020 Viva Rio
for ap,doc in [("2.1",20.9),("3.1",44.9),("3.3",45.0)]:
    x=T[T.troca==f"{ap}/2020"]
    if len(x): print(f"validacao {ap}/2020: C1 alto {mi(x.C1_alto.iat[0]):.1f} mi vs repasse final documentado {doc} mi (inclui pessoal fora da ESF/UPA)")
    else: print(f"validacao {ap}/2020: sem troca na lista (3.3 entrou por resilicao em fev/2020); repasse documentado {doc} mi")
