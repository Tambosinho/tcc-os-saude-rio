"""09 R4: magnitude nacional na janela estendida. Mesma formula do item 3 do RELATORIO_PERDA_E_MAGNITUDE:
saidas excedentes = J/100 x 3 x estoque em k-1 (estoque do painel em t=m0), somado sobre os eventos (blocos>=3, fora do Rio; e cenario com todos os eventos);
por ano = total / (meses entre o 1o e o ultimo m0 + 1) x 12; sem voltar = excedentes x parte permanente aos 12 meses (R3)."""
import pandas as pd, os
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); R=f"{D}/03. Resultados/"; O=f"{D}/05b. Painel nacional estendido"
P=pd.read_csv(f"{O}/painel_unidade_mes.csv.gz",dtype={"CO_UNIDADE":str,"mun":str},usecols=["u","t","estoque","mun"])
E=pd.read_csv(f"{O}/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str}); E=E[E.mun!="330455"]
E=E.merge(P[["u","t","estoque"]].rename(columns={"t":"m0"}),on=["u","m0"],how="left")
PP=pd.concat([pd.read_csv(R+f) for f in ["EX_PP_perda_permanente_TT_SFL.csv","EX_PP_perda_permanente_PT_TP.csv"]])
rows=[]
for tipo in ["TT","PT","TP"]:
    j=pd.read_csv(R+f"ES_J_EXT_{tipo}.csv",index_col=0).loc["J"]
    q=PP[PP.tipo==tipo].set_index("medida").J; parte=q["fora12"]/(q["fora12"]+q["esf12"])
    for nome,S in [("blocos>=3",E[(E.tipo==tipo)&(E.tam_bloco>=3)]),("todos os eventos (extrapolacao)",E[E.tipo==tipo])]:
        est=S.estoque.sum(); meses=S.m0.max()-S.m0.min()+1
        for cen,v in [("ponto",j.coef),("ic_inf",j.ic_inf),("ic_sup",j.ic_sup)]:
            exc=v/100*3*est; rows.append(dict(amostra=nome,tipo=tipo,eventos=len(S),unidades=S.u.nunique(),estoque_m_1=int(est),meses_janela=meses,cenario=cen,J=round(v,2),saidas_excedentes=round(exc),por_ano=round(exc/meses*12),parte_fora12=round(parte,3),sem_voltar_ESF_12m=round(exc*parte)))
M=pd.DataFrame(rows); M.to_csv(R+"EX_MG_magnitude_nacional.csv",index=False,encoding="utf-8-sig")
print(M.to_string(index=False))
for nome in M.amostra.unique():
    z=M[(M.amostra==nome)&(M.cenario=="ponto")]; print(nome,"TOTAL excedentes",z.saidas_excedentes.sum(),"por ano",z.por_ano.sum(),"sem voltar",z.sem_voltar_ESF_12m.sum())
print("faltando estoque:",E.estoque.isna().sum())
