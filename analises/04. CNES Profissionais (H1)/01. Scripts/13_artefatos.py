"""Etapa 4.4: sinais de artefato de cadastro nas medidas de permanencia (medida principal, medicos + enfermeiros).
a) amostra pequena (menos de 30 vinculos em t);
b) saida e volta (volta_t2 > 5%): registro que some um ano e volta;
c) corte de estoque: parte das saidas e forcada pela reducao de vinculos (estoque t+1 < t); calcula-se a permanencia
   'esperada so pelo corte' (= estoque t+1 / estoque t, teto 100) para separar corte de rotatividade;
d) realocacao dentro da AP: perm_AP - perm_unidade > 12 p.p. (pessoas que mudam de unidade sem sair da AP);
e) enfermeiros 'sem equipe': enfermeiros alem do numero de equipes em t (etapa 2.4) e sua permanencia em t+1."""
import os
import pandas as pd
from comum import *

r = pd.read_csv(os.path.join(RES, "4.3_permanencia_ap_transicao.csv"), dtype={"AP": str})
m = r[(r.variante.str.startswith("principal")) & (r.categoria == "ambos")].copy()
m["variacao_estoque_%"] = (100 * (m.vinculos_t1 / m.vinculos_t - 1)).round(1)
m["perm_maxima_se_so_corte"] = (100 * (m.vinculos_t1 / m.vinculos_t).clip(upper=1)).round(1)
m["realocacao_na_AP_pp"] = (m.perm_AP - m.perm_unidade).round(1)
f = []
for _, x in m.iterrows():
    s = []
    if x.vinculos_t < 30: s.append("a) amostra pequena")
    if x.volta_t2 > 5: s.append("b) saida e volta")
    if x["variacao_estoque_%"] <= -15: s.append("c) corte de estoque")
    if x.realocacao_na_AP_pp > 12: s.append("d) realocacao na AP")
    f.append("; ".join(s))
m["sinais"] = f
v = pd.read_csv(os.path.join(RES, "2.4_validacao_profissionais_por_equipe_ap_ano.csv"), dtype={"AP": str})
e = r[(r.variante.str.startswith("principal")) & (r.categoria == "enfermeiro")][["AP", "de", "perm_unidade"]].rename(columns={"perm_unidade": "perm_enf"})
e = e.merge(v[["ano", "AP", "equipes_esf", "enfermeiro_pessoas"]].rename(columns={"ano": "de"}), on=["AP", "de"])
e["enf_alem_das_equipes"] = (e.enfermeiro_pessoas - e.equipes_esf).clip(lower=0)
e["enf_por_equipe"] = (e.enfermeiro_pessoas / e.equipes_esf).round(2)
m = m.merge(e[["AP", "de", "enf_por_equipe", "enf_alem_das_equipes", "perm_enf"]], on=["AP", "de"], how="left")
m.loc[m.enf_por_equipe >= 1.35, "sinais"] = m.sinais.where(m.sinais == "", m.sinais + "; ") + "e) enfermeiros sem equipe"
cols = ["AP", "de", "para", "troca", "vinculos_t", "vinculos_t1", "variacao_estoque_%", "perm_unidade", "perm_maxima_se_so_corte",
        "perm_AP", "realocacao_na_AP_pp", "volta_t2", "enf_por_equipe", "perm_enf", "sinais"]
m[cols].to_csv(os.path.join(RES, "4.4_sinais_de_artefato.csv"), index=False, encoding="utf-8-sig")
pd.set_option("display.width", 250)
s = m[m.sinais != ""]
print(f"AP-transicoes com algum sinal: {len(s)} de {len(m)}")
print(s[cols].to_string(index=False))
print("\nContagem por sinal:", {k: int(m.sinais.str.contains(k, regex=False).sum()) for k in ["a)", "b)", "c)", "d)", "e)"]})
