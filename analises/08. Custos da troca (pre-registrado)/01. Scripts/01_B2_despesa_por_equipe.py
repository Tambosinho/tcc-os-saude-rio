"""B2 (00_PRE_REGISTRO_CUSTOS.md, 21/11/2026 12:20 UTC): despesa dos contratos de APS por equipe, AP-ano, 2012-2025.
Despesa = despesa do contrato - despesa em unidades fora da APS (UPA, CAPS, policlinicas etc.), em R$ mil de 2025 (IPCA, fatores da serie do texto).
Equipes = media anual de equipes harmonizadas (A2). Modelo: EF AP e ano; troca e renovacao; CR1 por AP; WCR Webb 9.999."""
import os, sys, numpy as np, pandas as pd
BASE = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, os.path.join(BASE, "04. CNES Profissionais (H1)", "01. Scripts"))
import est_fase5 as E5
from comum import trocas_variante
OUT = os.path.join(BASE, "08. Custos da troca (pre-registrado)", "02. Resultados")
F = {2012:2.0856,2013:1.9637,2014:1.8468,2015:1.6939,2016:1.5577,2017:1.5058,2018:1.4526,2019:1.4003,2020:1.3568,2021:1.2528,2022:1.1464,2023:1.0960,2024:1.0502,2025:1.0}
d = pd.read_csv(os.path.join(BASE, "01. Contas Transparentes", "despesa_contratos_aps_2012_2025.csv"), sep=";", dtype={"AP": str})
d = d[~d.contrato.isin(["002/2021 Pessoal", "023/2020"])].copy()
d["aps"] = (d["despesa_R$_mil_nominal"] - d["despesa_em_unidades_fora_APS_R$_mil"]) * d.ano.map(F)
eq = pd.read_csv(os.path.join(BASE, "06. Equipes mensais (A2)", "03. Bases", "equipes_esf_ap_mes.csv"), dtype={"AP": str})
eq = eq.groupby(["AP", "ano"]).n_eq.mean().rename("equipes").reset_index()
# rateio do 013/2020 (2.1/5.1) proporcional as equipes de 2.1 e 5.1 no ano (regra registrada)
m = d.AP == "2.1/5.1"; partes = []
for _, r in d[m].iterrows():
    e = eq[(eq.ano == r.ano) & eq.AP.isin(["2.1", "5.1"])].set_index("AP").equipes
    for ap in ["2.1", "5.1"]:
        partes.append(dict(AP=ap, ano=r.ano, aps=r.aps * e[ap] / e.sum()))
d = pd.concat([d[~m][["AP", "ano", "aps"]], pd.DataFrame(partes)])
g = d.groupby(["AP", "ano"]).aps.sum().reset_index().merge(eq, on=["AP", "ano"])
g = g[g.ano.between(2012, 2025)].copy()
g["desp_eq"] = g.aps / g.equipes  # R$ mil de 2025 por equipe-ano
TRO = trocas_variante("base"); REN = {("2.1",2014),("3.1",2014),("3.3",2014),("5.3",2014),("3.2",2015),("4.0",2015),("5.1",2015),("5.2",2015)}
g["troca"] = [float(y in TRO.get(a, [])) for a, y in zip(g.AP, g.ano)]
g["renovacao"] = [float((a, y) in REN) for a, y in zip(g.AP, g.ano)]
g["troca_ou_ren"] = g.troca + g.renovacao
for k in (-1, 1):
    g[f"troca_k{'m' if k<0 else 'p'}1"] = [float((y - k) in TRO.get(a, [])) for a, y in zip(g.AP, g.ano)]
g.to_csv(os.path.join(OUT, "B2_base_ap_ano.csv"), index=False, encoding="utf-8-sig")
print("AP-anos:", len(g), "trocas:", int(g.troca.sum()), "renovacoes:", int(g.renovacao.sum()))
print("media desp/equipe sem troca:", round(g[g.troca == 0].desp_eq.mean(), 1), "com troca:", round(g[g.troca == 1].desp_eq.mean(), 1))
res = []
def roda(s, nome, xs, testar=None):
    for r in E5.estimar(s, "desp_eq", xs, testar=testar, B=9999):
        r.update(especificacao=nome, dmd80=3.15 * r["ep"]); res.append(r)
        print(f"{nome:45s} {r['regressor']:14s} {r['coef']:8.1f} ({r['ep']:.1f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
roda(g, "principal", ["troca", "renovacao"])
roda(g, "principal: diferenca troca - renovacao", ["troca", "troca_ou_ren"], testar=["troca"])
roda(g, "descritivo: event study k-1,0,+1", ["troca_km1", "troca", "troca_kp1", "renovacao"])
s = g[~g.set_index(["AP", "ano"]).index.isin([("4.0",2019),("5.1",2019),("5.2",2019)])]
roda(s, "sens: sem trocas de 2019 com corte", ["troca", "renovacao"])
s = g[~g.set_index(["AP", "ano"]).index.isin([("2.1",2020),("5.1",2020)])]
roda(s, "sens: sem 2.1/2020 e 5.1/2020 (rateio)", ["troca", "renovacao"])
o = pd.DataFrame(res); o.to_csv(os.path.join(OUT, "B2_resultados.csv"), index=False, encoding="utf-8-sig")
mq = g[g.troca == 1].equipes.mean()
c = o[(o.especificacao == "principal") & (o.regressor == "troca")].coef.iloc[0]
print(f"magnitude: coef x media de equipes nas APs-ano com troca ({mq:.0f}) = R$ {c*mq/1000:.1f} mi de 2025 por troca")
