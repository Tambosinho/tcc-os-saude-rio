"""Etapa 5.1: comparacao descritiva troca a troca (medida principal: permanencia na unidade,
medicos + enfermeiros da ESF, sem residentes). Para cada transicao com troca, compara com:
(a) a media da propria AP nas transicoes sem troca; (b) a media das APs sem troca no mesmo ano;
(c) o valor esperado por um modelo aditivo AP + ano estimado so nas transicoes sem troca.
Todas as 25 trocas entram aqui, inclusive as com menos de 30 vinculos (marcadas)."""
import os, numpy as np, pandas as pd
from comum import RES, trocas
import est_fase5 as E
d = E.painel(min_vinc=0)
sem = d[d.troca == 0]
# (c) modelo aditivo AP + ano so nas transicoes sem troca
X = pd.get_dummies(sem[["AP"]].astype(str), drop_first=False, dtype=float).join(pd.get_dummies(sem.ano, prefix="t", drop_first=True, dtype=float))
b = np.linalg.lstsq(X.values, sem.perm_unidade.values, rcond=None)[0]
coefs = dict(zip(X.columns, b))
def esperado(ap, ano): return coefs["AP_" + ap] + coefs.get(f"t_{ano}", 0.0)
t = trocas(); t["ano_troca"] = t.ano_troca.astype(int)
linhas = []
for _, r in t.sort_values(["AP", "ano_troca"]).iterrows():
    x = d[(d.AP == r.AP) & (d.ano == r.ano_troca)].iloc[0]
    m_ap = sem[sem.AP == r.AP].perm_unidade.mean()
    m_ano = sem[sem.ano == r.ano_troca].perm_unidade.mean()
    esp = esperado(r.AP, r.ano_troca)
    linhas.append(dict(AP=r.AP, ano_troca=r.ano_troca, transicao=f"dez/{r.ano_troca-1}-dez/{r.ano_troca}",
        gestor_saida=r.gestor_saida, gestor_entrada=r.gestor_entrada, vinculos_t=int(x.vinculos_t),
        var_estoque=round(x.var_estoque, 1), perm_unidade=x.perm_unidade,
        media_AP_sem_troca=round(m_ap, 1), dif_AP=round(x.perm_unidade - m_ap, 1),
        media_ano_APs_sem_troca=round(m_ano, 1), dif_ano=round(x.perm_unidade - m_ano, 1),
        esperado_AP_ano=round(esp, 1), dif_esperado=round(x.perm_unidade - esp, 1),
        perm_AP=x.perm_AP, menos_de_30_vinculos="sim" if x.vinculos_t < 30 else "nao",
        corte_estoque_20pct="sim" if x.var_estoque <= -20 else "nao"))
o = pd.DataFrame(linhas)
o.to_csv(os.path.join(RES, "5.1_descritiva_troca_a_troca.csv"), index=False, encoding="utf-8-sig")
pd.set_option("display.width", 250)
print(o.drop(columns=["gestor_saida", "transicao"]).to_string(index=False))
v = o[o.menos_de_30_vinculos == "nao"]
print(f"\nTrocas com >=30 vinculos: {len(v)}")
for c in ["dif_AP", "dif_ano", "dif_esperado"]:
    print(f"{c}: media {v[c].mean():.1f} | mediana {v[c].median():.1f} | negativas {(v[c]<0).sum()}/{len(v)}")
nc = v[v.corte_estoque_20pct == "nao"]
print(f"Sem corte de estoque >=20% ({len(nc)}): dif_esperado media {nc.dif_esperado.mean():.1f}, negativas {(nc.dif_esperado<0).sum()}")
