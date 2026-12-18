"""Etapa 5.4: robustez do efeito da troca sobre a permanencia (especificacao M2 da 5.2:
EF de AP e ano + variacao do estoque, EP por AP, WCR Webb com 999 repeticoes)."""
import os, pandas as pd
from comum import RES
import est_fase5 as E
B = 999
P = E.painel()
casos = []
def add(grupo, nome, s, y="perm_unidade", x="troca", **kw):
    r = E.estimar(s, y, [x], ["var_estoque"], testar=[x], B=B, **kw)[0]
    r.update(grupo=grupo, teste=nome, desfecho=y, n_trocas=int(s.dropna(subset=[y])[x].sum())); casos.append(r)
    print(f"{grupo:22s} {nome:46s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.3f} n={r['n']} trocas={r['n_trocas']}", flush=True)
add("0 principal", "M2 (999 repeticoes)", P)
add("1 medida", "permanencia na AP", P, y="perm_AP")
add("1 medida", "permanencia na ESF do Rio", P, y="perm_ESF_Rio")
add("1 medida", "saida do cadastro do Rio", P, y="saiu_do_cadastro_Rio")
add("1 medida", "entrada na unidade", P, y="entrada_unidade")
add("2 populacao", "com residentes", E.painel(variante="com residentes"))
add("2 populacao", "so medicos", E.painel(categoria="medico"))
add("2 populacao", "so enfermeiros", E.painel(categoria="enfermeiro"))
add("3 trocas", "R1 (+ AP 3.3 em 2020)", P, x="troca_R1")
add("3 trocas", "R2 (sem troca parcial 4.0/2020)", P, x="troca_R2")
add("3 trocas", "R3 (sem trocas de 2011)", P, x="troca_R3")
add("4 amostra", "sem APs 5.1 e 5.2 em 2020", P[~(P.AP.isin(["5.1", "5.2"]) & (P.ano == 2020))])
add("4 amostra", "sem trocas com corte >=20% do estoque", P[~((P.troca == 1) & (P.var_estoque <= -20))])
add("4 amostra", "sem 2020 e 2021 (pandemia)", P[~P.ano.isin([2020, 2021])])
add("4 amostra", "inclui transicoes com <30 vinculos", E.painel(min_vinc=0))
add("5 modelo", "ponderado por vinculos em dez/t", P, peso="vinculos_t")
add("5 modelo", "tendencia linear por AP", P, trend=True)
for ap in sorted(P.AP.unique()):
    add("6 deixa uma AP fora", f"sem AP {ap}", P[P.AP != ap])
o = pd.DataFrame(casos)[["grupo", "teste", "desfecho", "regressor", "coef", "ep", "p_wcr", "n", "n_trocas", "clusters"]]
o.to_csv(os.path.join(RES, "5.4_robustez.csv"), index=False, encoding="utf-8-sig")
l = o[o.grupo.str.startswith("6")]
print(f"\nLOO: coef {l.coef.min():.2f} a {l.coef.max():.2f}; p maximo {l.p_wcr.max():.3f}")
