"""Funcoes dos testes de objecoes pre-registrados (07. Objecoes (pre-registradas)/00_PRE_REGISTRO.md)."""
import os, numpy as np, pandas as pd
from comum import APOIO, RES, trocas_variante
import est_fase5 as E5
OUT = os.path.join(os.path.dirname(RES), "07. Objecoes (pre-registradas)")
CORTE19 = {("4.0", 2019), ("5.1", 2019), ("5.2", 2019)}
EMERG = {("4.0", 2020), ("5.3", 2020)}
TRO = trocas_variante("base")
_p = pd.read_csv(os.path.join(APOIO, "painel_transicoes_esf.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
for c in ["fica_unidade", "volta_t2", "residente"]: _p[c] = _p[c].astype(str) == "True"
_b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"AP": str})
_b["residente"] = _b.residente.astype(str) == "True"
def painel_filtrado(excluir_vinc=(), categoria=None, ate=None, perm_ajustada=False):
    """Painel AP x transicao recalculado com filtros; var_estoque com o mesmo filtro em t e t+1."""
    p = _p[~_p.residente & ~_p.tipo_vinculo.isin(excluir_vinc)]
    b = _b[~_b.residente & ~_b.tipo_vinculo.isin(excluir_vinc)]
    if categoria: p = p[p.categoria == categoria]; b = b[b.categoria == categoria]
    if ate: p = p[p.para <= ate]
    p = p.assign(y=(p.fica_unidade | p.volta_t2) if perm_ajustada else p.fica_unidade)
    g = p.groupby(["AP", "para"]).agg(vinculos_t=("y", "size"), perm_unidade=("y", lambda s: 100 * s.mean()),
                                      sai_e_volta=("volta_t2", lambda s: 100 * s.mean())).reset_index().rename(columns={"para": "ano"})
    st = b.drop_duplicates(["ano", "CPF_PROF", "CNES_unificado", "categoria"]).groupby(["AP", "ano"]).size().rename("vinculos_t1").reset_index()
    g = g.merge(st, on=["AP", "ano"], how="left")
    g["var_estoque"] = 100 * (g.vinculos_t1 - g.vinculos_t) / g.vinculos_t
    g = g[g.vinculos_t >= 30].copy()
    g["troca"] = [float(y in TRO.get(a, [])) for a, y in zip(g.AP, g.ano)]
    g["troca_corte_2019"] = [float(t == 1 and (a, y) in CORTE19) for t, a, y in zip(g.troca, g.AP, g.ano)]
    g["troca_emergencial_sem_corte"] = [float(t == 1 and (a, y) in EMERG) for t, a, y in zip(g.troca, g.AP, g.ano)]
    g["troca_demais"] = g.troca - g.troca_corte_2019 - g.troca_emergencial_sem_corte
    return g.sort_values(["AP", "ano"]).reset_index(drop=True)
TRES = ["troca_corte_2019", "troca_emergencial_sem_corte", "troca_demais"]
