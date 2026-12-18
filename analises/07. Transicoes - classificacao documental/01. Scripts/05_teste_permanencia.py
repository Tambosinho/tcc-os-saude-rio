"""D4: teste pre-registrado (livro de codigos). Modelo M2 da Fase 5 (EF de AP e ano, variacao do estoque, >= 30 vinculos,
EP por AP, WCR Webb). Regressores: troca desorganizada e troca organizada; trocas indeterminadas saem da amostra.
Diferenca: troca + troca x desorganizada (so trocas classificadas). Variantes pre-registradas: S1, S2, S3 (escore linear),
indeterminadas como organizadas / como desorganizadas, e sem as trocas de 2019 com corte. Variante EXPLORATORIA
(nao pre-registrada): fins antecipados deduzidos de datas ou previstos em aditivo contados como regulares."""
import os, sys, numpy as np, pandas as pd
H1 = os.path.expanduser("~/mnt/TCC/03. Dados/04. CNES Profissionais (H1)/01. Scripts"); sys.path.insert(0, H1)
import est_fase5 as E5
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c = pd.read_csv(os.path.join(BASE, "04. Resultados", "D3_codificacao_25_trocas.csv"))
c["AP"] = c.troca.str.split("/").str[0]; c["ano"] = c.troca.str.split("/").str[1].astype(int)
d0 = E5.painel()
def preparar(col, ind_como=None, excluir=()):
    m = c.set_index(["AP", "ano"])[col].to_dict()
    d = d0.copy(); cl = [m.get((a, y)) if t == 1 else None for a, y, t in zip(d.AP, d.ano, d.troca)]
    if ind_como: cl = [ind_como if x == "indeterminada" else x for x in cl]
    d["cl"] = cl
    d = d[~((d.troca == 1) & (d.cl == "indeterminada"))]
    d = d[~d.set_index(["AP", "ano"]).index.isin(list(excluir))]
    d["troca_desorg"] = (d.cl == "desorganizada").astype(float); d["troca_org"] = (d.cl == "organizada").astype(float)
    return d.reset_index(drop=True)
res = []
def roda(nome, d, B=9999, pre=True):
    a = E5.estimar(d, "perm_unidade", ["troca_desorg", "troca_org"], ["var_estoque"], B=B)
    d = d.copy(); d["troca_cl"] = d.troca_desorg + d.troca_org; d["x_desorg"] = d.troca_desorg
    b = E5.estimar(d, "perm_unidade", ["troca_cl", "x_desorg"], ["var_estoque"], testar=["x_desorg"], B=B)[0]
    r = dict(variante=nome, pre_registrada=pre, n_desorg=int(d.troca_desorg.sum()), n_org=int(d.troca_org.sum()),
             efeito_desorg=a[0]["coef"], p_desorg=a[0]["p_wcr"], efeito_org=a[1]["coef"], p_org=a[1]["p_wcr"],
             diferenca=b["coef"], ep_dif=b["ep"], p_diferenca=b["p_wcr"], n=a[0]["n"])
    res.append(r)
    print(f"{nome:58s} desorg ({r['n_desorg']:2d}) {r['efeito_desorg']:6.2f} p={r['p_desorg']:.3f} | org ({r['n_org']:2d}) {r['efeito_org']:6.2f} p={r['p_org']:.3f} | dif {r['diferenca']:6.2f} p={r['p_diferenca']:.3f}", flush=True)
C19 = [("4.0", 2019), ("5.1", 2019), ("5.2", 2019)]
roda("PRINCIPAL (regra pre-registrada)", preparar("regra_principal"))
roda("sem as trocas de 2019 com corte", preparar("regra_principal", excluir=C19), B=999)
roda("S1 convenio conta como desorganizado", preparar("S1_convenio_desorganizado"), B=999)
roda("S2 vigencia curta conta como desorganizada", preparar("S2_vigencia_curta"), B=999)
roda("indeterminadas como organizadas", preparar("regra_principal", ind_como="organizada"), B=999)
roda("indeterminadas como desorganizadas", preparar("regra_principal", ind_como="desorganizada"), B=999)
# S3 escore linear
d = d0.copy(); m = c.set_index(["AP", "ano"]).S3_escore.to_dict()
d["escore"] = [m.get((a, y), 0) if t == 1 else 0 for a, y, t in zip(d.AP, d.ano, d.troca)]
r = E5.estimar(d, "perm_unidade", ["troca", "escore"], ["var_estoque"], testar=["escore"], B=999)[0]
res.append(dict(variante="S3 escore 0-3 (por ponto, alem da troca)", pre_registrada=True, diferenca=r["coef"], ep_dif=r["ep"], p_diferenca=r["p_wcr"], n=r["n"]))
print(f"{'S3 escore 0-3 (por ponto, alem da troca)':58s} {r['coef']:6.2f} p={r['p_wcr']:.3f}")
# exploratoria
cc = c.copy()
cc["expl"] = np.where((cc.antecipado_por_datas | cc.antecipado_previsto) & (cc.V2_selecao != "emergencial"),
                      np.where(cc.V2_selecao.isin(["convocacao publica", "convenio com empresa publica"]), "organizada", "indeterminada"), cc.regra_principal)
c = cc; roda("EXPLORATORIA: fins antecipados por datas/previstos = regulares", preparar("expl"), B=999, pre=False)
pd.DataFrame(res).to_csv(os.path.join(BASE, "04. Resultados", "D4_teste_permanencia.csv"), index=False, encoding="utf-8-sig")
