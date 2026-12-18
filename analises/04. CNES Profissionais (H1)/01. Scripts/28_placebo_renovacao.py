"""Item 1 (blindagem da afirmacao A): contrato novo com o MESMO gestor (renovacao sem troca) reduz a permanencia?
Se nao reduz, o custo das trocas vem da mudanca de empregador e nao do fim de ciclo contratual.
Renovacoes (claude/contratos_gestao_aps_por_ap.md, pagina da CTGOS/SMS-Rio):
  2014: 2.1 Viva Rio CG 019/2014, 3.1 Viva Rio CG 030/2014 e FIOTEC CG 032/2014, 3.3 Viva Rio CG 146/2014
        (as tres da Viva Rio sucedem contratos da Viva Comunidade, "sucessora por incorporacao"), 5.3 SPDM CG 020/2014;
  2015: 3.2 SPDM CG 025/2015 (anterior vigente ate 31/08/2015), 4.0 IABAS CG 016/2015, 5.1 IABAS CG 014/2015,
        5.2 IABAS CG 007/2015.
O mes de inicio nao foi conferido nos PDFs: a renovacao e marcada na transicao que termina no ano do contrato e,
como robustez, tambem na seguinte. Mesmo modelo M2 da Fase 5 (troca entra junto, como controle)."""
import os, pandas as pd
from comum import RES
import est_fase5 as E5
REN = {("2.1", 2014), ("3.1", 2014), ("3.3", 2014), ("5.3", 2014), ("3.2", 2015), ("4.0", 2015), ("5.1", 2015), ("5.2", 2015)}
MESMA_ENTIDADE = {("5.3", 2014), ("3.2", 2015), ("4.0", 2015), ("5.1", 2015), ("5.2", 2015)}
d = E5.painel()
d["renovacao"] = [float((a, y) in REN) for a, y in zip(d.AP, d.ano)]
d["renovacao_t1"] = [float((a, y) in REN or (a, y - 1) in REN) for a, y in zip(d.AP, d.ano)]
d["renovacao_mesma_entidade"] = [float((a, y) in MESMA_ENTIDADE) for a, y in zip(d.AP, d.ano)]
res = []
for v, nome in [("renovacao", "renovacao no ano do contrato (8)"), ("renovacao_t1", "renovacao no ano do contrato ou no seguinte"),
                ("renovacao_mesma_entidade", "so mesma entidade juridica (5)")]:
    for r in E5.estimar(d, "perm_unidade", [v, "troca"], ["var_estoque"]):
        r["teste"] = nome; res.append(r)
        print(f"{nome:46s} {r['regressor']:24s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f}", flush=True)
for r in E5.estimar(d, "perm_AP", ["renovacao", "troca"], ["var_estoque"], testar=["renovacao"], B=999):
    r["teste"] = "permanencia na AP"; res.append(r); print(f"{'permanencia na AP':46s} {r['regressor']:24s} {r['coef']:7.2f} p={r['p_wcr']:.4f}")
pd.DataFrame(res).to_csv(os.path.join(RES, "B4_placebo_renovacao.csv"), index=False, encoding="utf-8-sig")
x = d[d.renovacao == 1][["AP", "ano", "vinculos_t", "perm_unidade", "var_estoque"]]
m_ap = d[(d.troca == 0) & (d.renovacao == 0)].groupby("AP").perm_unidade.mean()
m_ano = d[(d.troca == 0) & (d.renovacao == 0)].groupby("ano").perm_unidade.mean()
x["media_AP_sem_evento"] = x.AP.map(m_ap).round(1); x["media_ano_sem_evento"] = x.ano.map(m_ano).round(1)
print(x.round(1).to_string(index=False))
