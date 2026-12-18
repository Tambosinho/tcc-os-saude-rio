"""Etapa 4.3: medidas de permanencia por AP e transicao dez/t -> dez/t+1, para medicos, enfermeiros e os dois juntos.
Variante principal: sem residentes em t. Variante de robustez: com residentes.
- perm_unidade (%): vinculos pessoa-unidade de t que seguem na mesma unidade em t+1 (MEDIDA PRINCIPAL)
- perm_AP (%): pessoas da AP em t que seguem na ESF da mesma AP em t+1
- perm_ESF_Rio (%): pessoas da AP em t que seguem na ESF do municipio em t+1
- saiu_do_cadastro_Rio (%): pessoas da AP em t sem nenhum vinculo no municipio em t+1
- entrada_unidade (%): vinculos de t+1 que nao existiam em t, sobre o estoque de t+1
- rotatividade (%): media de saidas e entradas de vinculos pessoa-unidade sobre o estoque medio
A coluna troca usa a lista base de 25 trocas: a transicao (t -> t+1) e marcada quando houve troca no ano t+1."""
import os
import numpy as np
import pandas as pd
from comum import *

p = pd.read_csv(os.path.join(APOIO, "painel_transicoes_esf.csv.gz"), dtype={"CNES_unificado": str, "AP": str})
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"CNES_unificado": str, "AP": str})
for d in (p, b):
    d["residente"] = d.residente.astype(str) == "True"
TRO = {v: trocas_variante(v) for v in ["base", "R1", "R2", "R3"]}
linhas = []
for var, sem_res in [("principal (sem residentes)", True), ("com residentes", False)]:
    pp = p[~p.residente] if sem_res else p
    bb = b[~b.residente] if sem_res else b
    for cat in ["medico", "enfermeiro", "ambos"]:
        q = pp if cat == "ambos" else pp[pp.categoria == cat]
        bq = bb if cat == "ambos" else bb[bb.categoria == cat]
        for (ap, t), g in q.groupby(["AP", "de"]):
            pes = g.groupby("CPF_PROF")[["fica_AP", "fica_ESF_Rio", "segue_no_cadastro_Rio"]].max()
            n_t = len(g); fica = int(g.fica_unidade.sum())
            nxt = bq[(bq.ano == t + 1) & (bq.AP == ap)]; prv = bq[(bq.ano == t) & (bq.AP == ap)]
            pares_prv = set(zip(prv.CPF_PROF, prv.CNES_unificado, prv.categoria))
            novos = sum((c, u, k) not in pares_prv for c, u, k in zip(nxt.CPF_PROF, nxt.CNES_unificado, nxt.categoria))
            n_t1 = len(nxt)
            linhas.append({"variante": var, "categoria": cat, "AP": ap, "de": t, "para": t + 1,
                           "troca": t + 1 in TRO["base"].get(ap, []), "troca_R1": t + 1 in TRO["R1"].get(ap, []),
                           "troca_R2": t + 1 in TRO["R2"].get(ap, []), "troca_R3": t + 1 in TRO["R3"].get(ap, []),
                           "vinculos_t": n_t, "pessoas_t": len(pes), "vinculos_t1": n_t1,
                           "perm_unidade": round(100 * fica / n_t, 1),
                           "perm_AP": round(100 * pes.fica_AP.mean(), 1), "perm_ESF_Rio": round(100 * pes.fica_ESF_Rio.mean(), 1),
                           "saiu_do_cadastro_Rio": round(100 * (1 - pes.segue_no_cadastro_Rio.mean()), 1),
                           "entrada_unidade": round(100 * novos / n_t1, 1) if n_t1 else np.nan,
                           "rotatividade": round(100 * ((n_t - fica) + novos) / 2 / ((n_t + n_t1) / 2), 1) if (n_t + n_t1) else np.nan,
                           "volta_t2": round(100 * g.volta_t2.astype(str).eq("True").mean(), 1),
                           "unidade_perde_esf": round(100 * g.unidade_perde_esf.astype(str).eq("True").mean(), 1)})
r = pd.DataFrame(linhas)
r.to_csv(os.path.join(RES, "4.3_permanencia_ap_transicao.csv"), index=False, encoding="utf-8-sig")
m = r[(r.variante.str.startswith("principal")) & (r.categoria == "ambos")]
pd.set_option("display.width", 250)
print("Permanencia na unidade (%), medicos + enfermeiros, sem residentes:")
print(m.pivot(index="AP", columns="para", values="perm_unidade").to_string())
for cat in ["medico", "enfermeiro"]:
    mm = r[(r.variante.str.startswith("principal")) & (r.categoria == cat)]
    print(f"\n{cat}: perm_unidade por transicao (media das APs ponderada):",
          mm.groupby("para").apply(lambda g: round((g.perm_unidade * g.vinculos_t).sum() / g.vinculos_t.sum(), 1)).to_dict())
print("\nMedia com x sem troca (ambos, principal):")
print(m.groupby("troca")[["perm_unidade", "perm_AP", "perm_ESF_Rio", "saiu_do_cadastro_Rio", "entrada_unidade", "rotatividade"]].mean().round(1).to_string()); print(m[m.troca][["AP","para","vinculos_t","perm_unidade","perm_AP","perm_ESF_Rio","saiu_do_cadastro_Rio","entrada_unidade"]].to_string(index=False)); print(m[m.vinculos_t<20][["AP","para","vinculos_t"]].to_string(index=False))
