"""Etapa 3.2 (revista): o CNES registra as trocas? Como o CNPJ da mantenedora nao identifica a OS (etapa 0.1), usa-se a
composicao do tipo de vinculo (VINCULAC, 6 digitos) dos medicos e enfermeiros da ESF (sem residentes) em cada AP.
Mede-se a mudanca entre dez/(t-1) e dez/t pela distancia de variacao total (0 = mesma composicao; 1 = composicao
totalmente diferente) e compara-se transicoes com e sem troca de gestor (tabela 3.1, 25 trocas)."""
import os
import pandas as pd
from comum import *

b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype=str)
b = b[b.residente == "False"]; b["ano"] = b.ano.astype(int)
comp = b.groupby(["AP", "ano"]).VINCULAC.value_counts(normalize=True).rename("p").reset_index()
tro = trocas(); tro["ano_troca"] = tro.ano_troca.astype(int)
linhas = []
for ap in sorted(b.AP.unique()):
    for t in range(2011, 2026):
        a = comp[(comp.AP == ap) & (comp.ano == t - 1)].set_index("VINCULAC").p
        c = comp[(comp.AP == ap) & (comp.ano == t)].set_index("VINCULAC").p
        tvd = 0.5 * (a.reindex(a.index.union(c.index), fill_value=0) - c.reindex(a.index.union(c.index), fill_value=0)).abs().sum()
        tr = tro[(tro.AP == ap) & (tro.ano_troca == t)]
        linhas.append({"AP": ap, "de": t - 1, "para": t, "troca": len(tr) > 0,
                       "gestor_entrada": "; ".join(tr.gestor_entrada), "mudanca_vinculo_tvd": round(tvd, 2),
                       "vinculo_dominante_t": c.idxmax() if len(c) else "", "pct_dominante_t": round(100 * c.max(), 0) if len(c) else None})
r = pd.DataFrame(linhas)
r.to_csv(os.path.join(BASE, "05. Trocas de gestor (Fase 3)", "3.2_assinatura_vinculo_por_transicao.csv"), index=False, encoding="utf-8-sig")
pd.set_option("display.width", 220)
print(r.groupby("troca").mudanca_vinculo_tvd.describe().round(2))
print("\nTransicoes com troca:"); print(r[r.troca].sort_values(["para", "AP"]).to_string(index=False))
print("\nMaiores mudancas SEM troca:"); print(r[~r.troca].sort_values("mudanca_vinculo_tvd", ascending=False).head(12).to_string(index=False))
print("\nMudanca media por ano (todas as APs):"); print(r.groupby("para").mudanca_vinculo_tvd.mean().round(2).to_dict())
