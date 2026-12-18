"""Item 7: tradução do efeito em número de profissionais.
Saídas atribuíveis à troca em cada transição com troca = vínculos em dez/t × efeito do grupo (p.p./100), com os efeitos
do modelo de três grupos (C1_tres_grupos.csv): trocas de 2019 com corte −22,01; emergencial sem corte −6,15; demais −5,54.
Faixa: com os limites do IC de 95% de cada grupo (EP agrupado, t de 9 g.l.). Divisão entre médicos e enfermeiros
proporcional à composição da transição (etapa 4.3). Parcela que deixa a ESF: 79% (C2: (3,83 + 2,68) / 8,24).
Amostra: as 23 transições com troca e ≥ 30 vínculos (fora as duas de 2011 com menos de 30)."""
import os, pandas as pd
from comum import RES
import est_fase5 as E5
T975 = 2.262
g = pd.read_csv(os.path.join(RES, "C1_tres_grupos.csv")).set_index("regressor")
d = E5.painel(); d = d[d.troca == 1].copy()
CORTE19 = {("4.0", 2019), ("5.1", 2019), ("5.2", 2019)}; EMERG = {("4.0", 2020), ("5.3", 2020)}
d["grupo"] = ["troca_corte_2019" if (a, y) in CORTE19 else "troca_emergencial_sem_corte" if (a, y) in EMERG else "troca_demais" for a, y in zip(d.AP, d.ano)]
for c, f in [("efeito", 0), ("ef_inf", -T975), ("ef_sup", T975)]:
    d[c] = [-(g.loc[k, "coef"] + f * g.loc[k, "ep"]) / 100 for k in d.grupo]   # positivo = saida adicional
d["saidas"] = d.vinculos_t * d.efeito; d["saidas_inf"] = d.vinculos_t * d.ef_sup.clip(lower=0) ; d["saidas_sup"] = d.vinculos_t * d.ef_inf
cat = pd.read_csv(os.path.join(RES, "4.3_permanencia_ap_transicao.csv"), dtype={"AP": str})
cat = cat[cat.variante.str.startswith("principal") & cat.categoria.isin(["medico", "enfermeiro"])].pivot_table(index=["AP", "para"], columns="categoria", values="vinculos_t").reset_index().rename(columns={"para": "ano"})
d = d.merge(cat, on=["AP", "ano"], how="left"); d["pct_medico"] = d.medico / (d.medico + d.enfermeiro)
d["saidas_medicos"] = d.saidas * d.pct_medico; d["saidas_enfermeiros"] = d.saidas * (1 - d.pct_medico)
cols = ["AP", "ano", "grupo", "vinculos_t", "saidas", "saidas_inf", "saidas_sup", "saidas_medicos", "saidas_enfermeiros"]
d[cols].round(1).to_csv(os.path.join(RES, "B6_profissionais_perdidos_por_troca.csv"), index=False, encoding="utf-8-sig")
pd.set_option("display.width", 200); print(d[cols].round(0).to_string(index=False))
r = d.groupby("grupo").agg(trocas=("AP", "size"), vinculos_medios=("vinculos_t", "mean"), saidas_media=("saidas", "mean"),
                           saidas_inf=("saidas_inf", "mean"), saidas_sup=("saidas_sup", "mean"), saidas_total=("saidas", "sum"),
                           medicos_total=("saidas_medicos", "sum"), enfermeiros_total=("saidas_enfermeiros", "sum"))
print("\n", r.round(1).to_string())
tot = d[["saidas", "saidas_inf", "saidas_sup", "saidas_medicos", "saidas_enfermeiros"]].sum()
print("\nTotal 23 trocas:", tot.round(0).to_dict(), "| deixam a ESF (79%):", round(0.79 * tot.saidas))
r.to_csv(os.path.join(RES, "B6_profissionais_perdidos_resumo.csv"), encoding="utf-8-sig")
