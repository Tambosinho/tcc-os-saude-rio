"""Etapa 2.4 (versao final, 20/11): profissionais da ESF por equipe, AP x ano, a partir de profissionais_esf_ano.csv.gz.
Medida principal: SEM residentes (vinculo 05). Robustez: com residentes. FTE = horas (amb.+outras, teto 40)/40."""
import os
import numpy as np
import pandas as pd
from comum import *
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"CNES": str, "CNES_unificado": str})
eq = pd.read_csv(os.path.join(RES, "2.3_unidades_e_equipes_esf_ap_ano.csv"))
def tab(df, suf):
    g = df.groupby(["ano", "AP", "categoria"]).agg(pessoas=("CPF_PROF", "nunique"), fte=("fte", "sum")).unstack("categoria")
    g.columns = [f"{c}_{m}{suf}" for m, c in g.columns]; return g
v = eq.set_index(["ano", "AP"]).join(tab(b[~b.residente], "")).join(tab(b, "_com_resid")).reset_index()
for c in ["medico", "enfermeiro"]:
    v[f"{c}_fte_por_equipe"] = (v[f"{c}_fte"] / v.equipes_esf).round(2)
    v[f"{c}_fte_por_equipe_com_resid"] = (v[f"{c}_fte_com_resid"] / v.equipes_esf).round(2)
fora = lambda s: (s < 0.8) | (s > 1.3)
v["alerta"] = np.select([fora(v.medico_fte_por_equipe) & fora(v.enfermeiro_fte_por_equipe), fora(v.medico_fte_por_equipe),
                         fora(v.enfermeiro_fte_por_equipe)], ["medico e enfermeiro fora de 0,8-1,3", "medico fora de 0,8-1,3",
                         "enfermeiro fora de 0,8-1,3"], "")
v.round(2).to_csv(os.path.join(RES, "2.4_validacao_profissionais_por_equipe_ap_ano.csv"), index=False, encoding="utf-8-sig")
m = v.groupby("ano")[["equipes_esf", "medico_fte", "enfermeiro_fte", "medico_fte_com_resid", "enfermeiro_fte_com_resid"]].sum()
for c in ["medico_fte", "enfermeiro_fte", "medico_fte_com_resid", "enfermeiro_fte_com_resid"]:
    m[c.replace("_fte", "") + "/eq"] = (m[c] / m.equipes_esf).round(2)
print(m[["equipes_esf", "medico/eq", "enfermeiro/eq", "medico_com_resid/eq", "enfermeiro_com_resid/eq"]].to_string())
for c in ["medico", "enfermeiro"]:
    print(f"\n{c} FTE por equipe SEM residentes (medida principal):")
    print(v.pivot(index="AP", columns="ano", values=f"{c}_fte_por_equipe").to_string())
a = v[v.alerta != ""]; print("\nAP-anos com alerta:", len(a), "de", len(v)); print(a[["ano", "AP", "medico_fte_por_equipe", "enfermeiro_fte_por_equipe", "alerta"]].to_string(index=False))
