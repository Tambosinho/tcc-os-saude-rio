"""Item 3 (blindagem da afirmacao B): a perda de permanencia nas trocas vem do corte de equipes ou da transicao?
Cada vinculo de medico/enfermeiro da ESF em dez/t (sem residentes) e classificado pela unidade em que estava:
  - manteve ou ampliou o numero de equipes de Saude da Familia entre dez/t e dez/t+1;
  - reduziu equipes (mas manteve alguma);
  - perdeu todas as equipes.
Equipes: definicao harmonizada da A2 (tipos 01, 02, 03, 04, 10, 11, 33, 34, 35, 36, 37, 38 ate abr/2020; tipo 70 depois),
CNES-EP de dezembro (cache ~/work/ep; dez/2025 da tabela de apoio 04/ep_esf_rio_2025, tipo 70). Recadastramentos unificados.
Teste: mesmo modelo M2 da Fase 5, com a permanencia calculada SO nos vinculos de unidades que mantiveram ou ampliaram
as equipes. Se o efeito das trocas de 2019 continuar grande ali, a perda nao e so mecanica do corte."""
import os, numpy as np, pandas as pd
from comum import APOIO, RES, mapa_recadastro, trocas_variante
import est_fase5 as E5
HARM = ['01', '02', '03', '04', '10', '11', '33', '34', '35', '36', '37', '38']
rec = mapa_recadastro()
def equipes_dez(ano):
    if ano <= 2024:
        e = pd.read_csv(os.path.expanduser(f"~/work/ep/ep_rio_{ano}12.csv.gz"), dtype=str, keep_default_na=False)
        ym = ano * 100 + 12; d = pd.to_numeric(e.DT_DESAT, errors="coerce"); e = e[(d > ym) | (d == 900001)]
        e = e[e.TIPO_EQP.isin(HARM)] if ano < 2020 else e[e.TIPO_EQP == "70"]
    else:
        e = pd.read_csv(os.path.join(APOIO, f"ep_esf_rio_{ano}.csv.gz"), dtype=str, keep_default_na=False)
    e["CNES_u"] = e.CNES.replace(rec)
    return e.groupby("CNES_u").size().to_dict()
EQ = {a: equipes_dez(a) for a in range(2010, 2026)}
p = pd.read_csv(os.path.join(APOIO, "painel_transicoes_esf.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
for c in ["fica_unidade", "residente"]: p[c] = p[c].astype(str) == "True"
p = p[~p.residente].copy()
p["eq_t"] = [EQ[a].get(u, 0) for a, u in zip(p.de, p.CNES_unificado)]
p["eq_t1"] = [EQ[a + 1].get(u, 0) for a, u in zip(p.de, p.CNES_unificado)]
p["status_unidade"] = np.select([p.eq_t1 == 0, p.eq_t1 < p.eq_t], ["perdeu todas", "reduziu"], "manteve ou ampliou")
TRO = trocas_variante("base")
CORTE19 = {("4.0", 2019), ("5.1", 2019), ("5.2", 2019)}
p["grupo"] = [("troca 2019 com corte" if (a, b) in CORTE19 else "demais trocas") if b in TRO.get(a, []) else "sem troca"
              for a, b in zip(p.AP, p.para)]
pd.set_option("display.width", 200)
print("Unidades com eq_t = 0 (profissional ESF em unidade sem equipe harmonizada em dez/t):", int((p.eq_t == 0).sum()), "de", len(p))
print("\n% dos vinculos por situacao da unidade:")
print(pd.crosstab(p.grupo, p.status_unidade, normalize="index").mul(100).round(1).to_string())
print("\nPermanencia na unidade (%) por situacao da unidade:")
print(p.pivot_table(index="grupo", columns="status_unidade", values="fica_unidade", aggfunc="mean").mul(100).round(1).to_string())
print("\nTrocas de 2019 com corte, por AP:")
x = p[p.grupo == "troca 2019 com corte"]
print(x.pivot_table(index="AP", columns="status_unidade", values="fica_unidade", aggfunc=["mean", "size"]).round(3).to_string())
# modelo restrito as unidades que mantiveram ou ampliaram equipes
est = p[p.status_unidade == "manteve ou ampliou"]
g = est.groupby(["AP", "para"]).agg(vinculos_t=("fica_unidade", "size"), perm_unidade=("fica_unidade", lambda s: 100 * s.mean())).reset_index().rename(columns={"para": "ano"})
base = E5.painel()[["AP", "ano", "troca", "var_estoque"]]
s = base.merge(g, on=["AP", "ano"]); s = s[s.vinculos_t >= 30].copy()
s["troca_corte_2019"] = [float(t == 1 and (a, y) in CORTE19) for t, a, y in zip(s.troca, s.AP, s.ano)]
s["troca_demais"] = s.troca - s.troca_corte_2019
res = []
for r in E5.estimar(s, "perm_unidade", ["troca"], ["var_estoque"], testar=["troca"]):
    r["modelo"] = "so unidades que mantiveram equipes: troca"; res.append(r)
for r in E5.estimar(s, "perm_unidade", ["troca_corte_2019", "troca_demais"], ["var_estoque"]):
    r["modelo"] = "so unidades que mantiveram equipes: dois grupos"; res.append(r)
for r in res: print(f"{r['modelo']:48s} {r['regressor']:18s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}")
out = pd.DataFrame(res); out.to_csv(os.path.join(RES, "B3_corte_vs_transicao.csv"), index=False, encoding="utf-8-sig")
p.groupby(["grupo", "status_unidade"]).agg(vinculos=("fica_unidade", "size"), perm=("fica_unidade", "mean")).reset_index().to_csv(
    os.path.join(RES, "B3_permanencia_por_situacao_da_unidade.csv"), index=False, encoding="utf-8-sig")
