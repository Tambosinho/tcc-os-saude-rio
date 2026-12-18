"""03_PRE_REGISTRO_PERFIL_TROCAS.md: perfil descritivo das 20 trocas de 2019-2022 por excesso de saida."""
import pandas as pd, numpy as np, re
B="."
t=pd.read_csv(f"{B}/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv",dtype=str)
d=pd.read_csv(f"{B}/07. Transicoes - classificacao documental/04. Resultados/D3_codificacao_25_trocas.csv",dtype=str)
ex=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/AB_excesso_por_troca_exploratorio.csv",dtype={"troca":str})
pm=pd.read_csv(f"{B}/09. CNES-PF mensal (trocas)/03. Resultados/painel_ap_mes.csv",dtype={"AP":str})
def norm(g):
    g=re.sub(r"\(.*?\)","",g); g=g.replace("RioSaude + FIOTEC","RioSaude").strip()
    return {"CEPP + Gnosis":["CEP 28","Gnosis"],"CEPP":["CEP 28"],"Viva Rio + FIOTEC":["Viva Rio"]}.get(g,[g])
t["data"]=pd.to_datetime(t.data_inicio,dayfirst=True); t["troca"]=t.AP+"/"+t.ano_troca
def gestor(ap,dt):
    s=t[t.AP==ap].sort_values("data"); a=s[s.data<dt]
    return norm(a.iloc[-1].gestor_entrada) if len(a) else norm(s.iloc[0].gestor_saida)
APS=sorted(t.AP.unique())
rows=[]
for _,r in t.iterrows():
    if r.troca not in set(ex.troca): continue
    ent=norm(r.gestor_entrada); outras=set(sum([gestor(a,r["data"]) for a in APS if a!=r.AP],[]))
    rows.append(dict(troca=r.troca,sai=r.gestor_saida,entra=r.gestor_entrada,
        F1_entra_publica=int("RioSaude" in r.gestor_entrada),F1_sai_publica=int(r.gestor_saida.startswith("RioSaude")),
        F2_entra_ja_na_rede=int(any(e in outras for e in ent)),F3_retorno=int(r.retorno_gestor_anterior=="sim"),
        F4_emerg_corte2019=int(r.troca in {"4.0/2019","5.1/2019","5.2/2019"}),corte_dez=int(r.perto_do_corte_dez=="sim")))
f=pd.DataFrame(rows).merge(d[["troca","V1_termino","V2_selecao","V3_vigencia_meses","V4_intervalo_dias"]],on="troca",how="left").merge(ex,on="troca")
f["V1_antecipado"]=(f.V1_termino=="antecipado").astype(int)
f["V3_vigencia_meses"]=pd.to_numeric(f.V3_vigencia_meses); f["V4_intervalo_dias"]=pd.to_numeric(f.V4_intervalo_dias)
est=pm.groupby("AP").estoque.mean(); f["F7_estoque"]=f.troca.str[:3].map(est).round(0)
f["F6_y3"]=f.y3_J; f["F7_base"]=f.base_AP
f=f.sort_values("excesso").reset_index(drop=True); f["tercil"]=pd.qcut(f.excesso.rank(method="first"),3,labels=["baixo","medio","alto"])
cols=["F1_entra_publica","F1_sai_publica","F2_entra_ja_na_rede","F3_retorno","F4_emerg_corte2019","corte_dez","V1_antecipado","V3_vigencia_meses","V4_intervalo_dias","F6_y3","F7_estoque","F7_base"]
O=f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/"
f.to_csv(O+"PF_perfil_20_trocas.csv",index=False,encoding="utf-8-sig")
pd.set_option("display.width",250)
print(f[["troca","sai","entra","excesso","tercil","V2_selecao"]+cols].to_string())
g=f.groupby("tercil",observed=True)[cols+["excesso"]].agg(lambda x: round(x.median(),1) if x.name in ["V3_vigencia_meses","V4_intervalo_dias","F6_y3","F7_estoque","F7_base","excesso"] else round(x.mean(),2)).T
print(g)
sp=pd.Series({c:round(f[c].rank().corr(f.excesso.rank()),2) for c in cols}); print(sp.to_string())
g.to_csv(O+"PF_tercis.csv",encoding="utf-8-sig"); sp.rename("spearman_com_excesso").to_csv(O+"PF_spearman.csv",encoding="utf-8-sig")
