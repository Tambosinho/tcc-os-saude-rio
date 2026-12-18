"""C1: o efeito da troca sobre a permanencia varia com o tipo de troca? (20/11/2026)
Mesma especificacao M2 da Fase 5 (EF de AP e ano, variacao do estoque, >= 30 vinculos, EP por AP, WCR Webb 9.999).
Para cada caracteristica K, dois modelos: (i) troca_com_K e troca_sem_K como regressores separados (efeito em cada grupo);
(ii) troca + troca x K (o coeficiente da interacao testa a diferenca entre os grupos).
Caracteristicas (tabela 3.1 e testes.py da Parte 2):
- RioSaude: troca de ou para a empresa publica (convenios; forma de contratacao muda); separada em entrada e saida;
- mudanca de vinculo observada no CNES (etapa 3.2; sem os casos que coincidem com as recodificacoes gerais de 2013 e 2015);
- retorno de um gestor que ja tinha atuado na AP;
- contrato emergencial ou curto na entrada (curto de testes.py: 4.0 2019 e 2020, 5.1 2019, 5.2 2019, 5.3 2020);
- corte de 20% ou mais no estoque de vinculos na transicao.
Com 3 a 10 trocas por grupo, e tratamento concentrado em poucas APs, os resultados sao descritivos: o WCR e pouco
confiavel com poucos clusters tratados. A tabela troca a troca (5.1) acompanha."""
import os, numpy as np, pandas as pd
from comum import RES, trocas
import est_fase5 as E5
d = E5.painel()
t = trocas(); t["ano"] = t.ano_troca.astype(int)
tt = t.set_index(["AP", "ano"])
def marca(f):
    return np.array([float(r.troca == 1 and (r.AP, r.ano) in tt.index and f(tt.loc[(r.AP, r.ano)], r)) for r in d.itertuples()])
CURTO = {("4.0", 2019), ("4.0", 2020), ("5.1", 2019), ("5.2", 2019), ("5.3", 2020)}
K = {
    "RioSaude (entrada ou saida)": marca(lambda x, r: "empresa publica" in x.tipo),
    "entrada na RioSaude": marca(lambda x, r: str(x.tipo).startswith("OS -> empresa publica")),
    "saida da RioSaude": marca(lambda x, r: str(x.tipo).startswith("empresa publica")),
    "mudanca de vinculo no CNES": marca(lambda x, r: x.mudanca_de_vinculo_no_cnes == "sim"),
    "retorno de gestor anterior": marca(lambda x, r: x.retorno_gestor_anterior == "sim"),
    "contrato emergencial ou curto": marca(lambda x, r: (r.AP, r.ano) in CURTO),
    "corte de 20% ou mais no estoque": marca(lambda x, r: r.var_estoque <= -20),
}
res = []
for nome, k in K.items():
    s = d.copy(); s["troca_com"] = s.troca * k; s["troca_sem"] = s.troca * (1 - k); s["troca_x_K"] = s.troca * k
    a = E5.estimar(s, "perm_unidade", ["troca_com", "troca_sem"], ["var_estoque"])
    b = E5.estimar(s, "perm_unidade", ["troca", "troca_x_K"], ["var_estoque"], testar=["troca_x_K"])[0]
    com, sem = a
    tro = s[s.troca == 1]
    res.append(dict(caracteristica=nome, n_trocas_com=int(k.sum()), n_trocas_sem=int(s.troca.sum() - k.sum()),
                    efeito_com=com["coef"], p_com=com["p_wcr"], efeito_sem=sem["coef"], p_sem=sem["p_wcr"],
                    diferenca=b["coef"], p_diferenca=b["p_wcr"],
                    trocas_com=", ".join(f"{ap}/{an}" for ap, an in zip(tro[k[s.troca == 1] == 1].AP, tro[k[s.troca == 1] == 1].ano))))
    r = res[-1]
    print(f"{nome:34s} com ({r['n_trocas_com']:2d}) {r['efeito_com']:6.2f} p={r['p_com']:.3f} | sem ({r['n_trocas_sem']:2d}) {r['efeito_sem']:6.2f} p={r['p_sem']:.3f} | dif {r['diferenca']:6.2f} p={r['p_diferenca']:.3f} | {r['trocas_com']}", flush=True)
pd.DataFrame(res).to_csv(os.path.join(RES, "C1_tipos_de_troca.csv"), index=False, encoding="utf-8-sig")
# descritivo troca a troca (5.1) por grupo
x = pd.read_csv(os.path.join(RES, "5.1_descritiva_troca_a_troca.csv"), dtype={"AP": str})
x = x[x.menos_de_30_vinculos == "nao"].rename(columns={"ano_troca": "ano"})
for nome, k in K.items():
    sel = d[(d.troca == 1)][k[d.troca == 1] == 1][["AP", "ano"]]
    g = x.merge(sel.assign(K=1), on=["AP", "ano"], how="left").fillna({"K": 0})
    print(f"  {nome:34s} dif. em relacao ao esperado (5.1): com {g[g.K==1].dif_esperado.mean():6.1f} | sem {g[g.K==0].dif_esperado.mean():6.1f}")

# separacao de emergencial e corte (3 das 5 trocas emergenciais/curtas sao as com corte de 2019)
s = d.copy(); corte = K["corte de 20% ou mais no estoque"]; emerg = K["contrato emergencial ou curto"]
s["troca_corte_2019"] = s.troca * corte
s["troca_emergencial_sem_corte"] = s.troca * emerg * (1 - corte)
s["troca_demais"] = s.troca * (1 - np.maximum(corte, emerg))
xs = ["troca_corte_2019", "troca_emergencial_sem_corte", "troca_demais"]
out = E5.estimar(s, "perm_unidade", xs, ["var_estoque"])
for r in out:
    print(f"tres grupos: {r['regressor']:30s} n={int(s[r['regressor']].sum()):2d} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.3f}")
pd.DataFrame(out).to_csv(os.path.join(RES, "C1_tres_grupos.csv"), index=False, encoding="utf-8-sig")
