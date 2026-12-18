"""Teste 1 pre-registrado: Mais Medicos e outros vinculos de bolsa (07) e estagio (06)."""
import os, pandas as pd
import obj_comum as O, est_fase5 as E5
p = O._p[~O._p.residente]
# 1a descritivo
d = O._b[~O._b.residente & O._b.ano.isin([2017, 2018, 2019])]
t = d.groupby(["ano", "categoria", "AP"]).tipo_vinculo.apply(lambda s: round(100 * (s == "bolsa").mean(), 1)).unstack("AP")
print("1a) % de vinculos de bolsa por AP:\n", t.to_string())
x = p[(p.para == 2019)].assign(grupo=lambda z: z.AP.isin(["4.0", "5.1", "5.2"]).map({True: "4.0/5.1/5.2", False: "demais APs"}))
r = x.groupby(["grupo", "categoria", x.tipo_vinculo == "bolsa"]).agg(n=("fica_unidade", "size"), perm=("fica_unidade", lambda s: round(100 * s.mean(), 1)))
print("\n1a) permanencia 2018->2019 (bolsa = True/False):\n", r.to_string())
res = []
def tres(nome, s, B=9999):
    for r in E5.estimar(s, "perm_unidade", O.TRES, ["var_estoque"], B=B):
        r.update(teste=nome); res.append(r)
        print(f"{nome:44s} {r['regressor']:28s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
tres("referencia (sem filtro)", O.painel_filtrado(), B=999)
tres("1b sem vinculos de bolsa e estagio", O.painel_filtrado(excluir_vinc=("bolsa", "estagio")))
tres("1c so enfermeiros", O.painel_filtrado(categoria="enfermeiro"))
tres("extra: so medicos sem bolsa/estagio", O.painel_filtrado(excluir_vinc=("bolsa", "estagio"), categoria="medico"), B=999)
pd.DataFrame(res).to_csv(os.path.join(O.OUT, "T1_mais_medicos.csv"), index=False, encoding="utf-8-sig")
t.to_csv(os.path.join(O.OUT, "T1a_bolsa_por_AP.csv"), encoding="utf-8-sig"); r.to_csv(os.path.join(O.OUT, "T1a_permanencia_2019_bolsa.csv"), encoding="utf-8-sig")
