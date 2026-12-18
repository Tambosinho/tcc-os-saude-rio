"""Consolidacao da Fase 2: base de medicos e enfermeiros da ESF, pessoa x unidade x ano (2010-2025), sem nome nem CNS.
Aplica: D2-b, CBO de 2010, AP fixa, unificacao dos 4 recadastramentos, tipo de vinculo e marca de residente.
Tambem grava a etapa 2.3 (unidades com eSF ativa por AP e ano)."""
import os
import pandas as pd
from comum import *
t = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype={"CNES": str})
b = pd.concat([profissionais_esf(a, t) for a in ANOS], ignore_index=True)
b.to_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), index=False)
print(b.groupby(["ano", "categoria"]).agg(pessoas=("CPF_PROF", "nunique"), residentes=("residente", "sum")).unstack().to_string())
print(pd.crosstab(b.ano, b.tipo_vinculo).to_string())
u = t[t.tem_esf].groupby(["ano", "AP_fixa"]).agg(unidades_esf=("CNES", "nunique"), equipes_esf=("n_equipes_esf", "sum")).reset_index()
u.rename(columns={"AP_fixa": "AP"}).to_csv(os.path.join(RES, "2.3_unidades_e_equipes_esf_ap_ano.csv"), index=False, encoding="utf-8-sig")
print(u.pivot(index="AP_fixa", columns="ano", values="unidades_esf").to_string())
