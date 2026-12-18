"""Etapas 4.1 e 4.2: painel pessoa x unidade x dezembro e regras de contagem (20/11/2026).
Uma linha por vinculo de medico ou enfermeiro da ESF em dez/t (t = 2010..2024), com o destino em dez/t+1 e dez/t+2.

REGRAS (4.2)
R1 Pessoa = CPF_PROF codificado; unidade = CNES unificado (4 recadastramentos tratados como a mesma unidade); a categoria
   (medico/enfermeiro) e analisada em separado.
R2 Pessoa em duas unidades no mesmo ano: conta uma vez em cada unidade (medida por unidade); nas medidas por AP e por cidade,
   conta uma vez por AP / uma vez na cidade.
R3 Permanece na unidade: esta em dez/t+1 na mesma unidade, como profissional da ESF da mesma categoria OU com outra ocupacao
   (mudanca de CBO na mesma unidade conta como permanencia; e <1% dos casos, quase todos viram gerente da unidade, CBO 131210).
R4 Residentes (vinculo 05) em dez/t ficam fora da medida principal (denominador); entram so na variante "com residentes".
   No destino (t+1) qualquer vinculo conta.
R5 Saida e volta: quem some em t+1 e reaparece na mesma unidade em t+2 conta como SAIDA na medida principal; a marca
   volta_t2 permite a analise de sensibilidade.
R6 Unidade que perde todas as eSF em t+1: seus profissionais contam como saida; marca unidade_perde_esf.
"""
import os
import pandas as pd
from comum import *

t_ap = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype={"CNES": str})
rec = mapa_recadastro()
t_ap["CNES_u"] = t_ap.CNES.replace(rec)
esf_unid = {a: set(g[g.tem_esf].CNES_u) for a, g in t_ap.groupby("ano")}
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"CNES": str, "CNES_unificado": str})
b["residente"] = b.residente.astype(str) == "True"
qq = {}
for a in ANOS:  # qualquer vinculo no municipio, para R3 e para "segue no Rio"
    p = pf(a)[["CPF_PROF", "CNES"]]; p["CNES_u"] = p.CNES.replace(rec)
    qq[a] = (set(zip(p.CPF_PROF, p.CNES_u)), set(p.CPF_PROF))
partes = []
for t in range(2010, 2025):
    a = b[b.ano == t].copy()
    n1 = b[b.ano == t + 1]; n2 = b[b.ano == t + 2] if t + 2 <= 2025 else b.iloc[0:0]
    esf_t1_pair_cat = set(zip(n1.CPF_PROF, n1.CNES_unificado, n1.categoria))
    esf_t1_ap_cat = set(zip(n1.CPF_PROF, n1.AP, n1.categoria))
    esf_t1_cat = set(zip(n1.CPF_PROF, n1.categoria))
    esf_t2_pair = set(zip(n2.CPF_PROF, n2.CNES_unificado))
    pares_t1, pessoas_t1 = qq[t + 1]
    k = list(zip(a.CPF_PROF, a.CNES_unificado, a.categoria))
    a["fica_unidade_esf"] = [x in esf_t1_pair_cat for x in k]
    a["fica_unidade"] = a.fica_unidade_esf.to_numpy() | pd.Series([(c, u) in pares_t1 for c, u, _ in k]).to_numpy()          # R3
    a["fica_AP"] = [(c, ap, cat) in esf_t1_ap_cat for c, ap, cat in zip(a.CPF_PROF, a.AP, a.categoria)]
    a["fica_ESF_Rio"] = [(c, cat) in esf_t1_cat for c, cat in zip(a.CPF_PROF, a.categoria)]
    a["segue_no_cadastro_Rio"] = a.CPF_PROF.isin(pessoas_t1)
    a["volta_t2"] = (~a.fica_unidade) & [(c, u) in esf_t2_pair for c, u, _ in k] if t + 2 <= 2025 else False
    a["unidade_perde_esf"] = ~a.CNES_unificado.isin(esf_unid.get(t + 1, set()))
    a["de"] = t; a["para"] = t + 1
    partes.append(a)
p = pd.concat(partes, ignore_index=True)
cols = ["de", "para", "AP", "categoria", "CPF_PROF", "CNES_unificado", "tipo_vinculo", "residente", "fte", "fica_unidade",
        "fica_unidade_esf", "fica_AP", "fica_ESF_Rio", "segue_no_cadastro_Rio", "volta_t2", "unidade_perde_esf"]
p[cols].to_csv(os.path.join(APOIO, "painel_transicoes_esf.csv.gz"), index=False)
m = p[~p.residente]
print("linhas:", len(p), "| sem residentes:", len(m))
print(m.groupby("de")[["fica_unidade", "fica_unidade_esf", "fica_AP", "fica_ESF_Rio", "segue_no_cadastro_Rio", "volta_t2", "unidade_perde_esf"]].mean().mul(100).round(1).to_string())
