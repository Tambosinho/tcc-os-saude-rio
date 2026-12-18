"""Item 3.1 (00_PROTOCOLO_FASE3_item31.md, registro 2026-11-24T14:39:04Z): antecedencia e modalidade das trocas.
Datas extraidas dos OCR de 07/03 e conferidas na imagem quando ilegiveis (2.1/2021, 3.1/2021, 3.3/2021, 5.1/2021). Saidas agregadas."""
import os, sys, numpy as np, pandas as pd
from datetime import date
D = os.path.expanduser("~/mnt/TCC/03. Dados"); OUT = f"{D}/19. Revisao 5.0 - Fase 3/02. Resultados"
sys.path.insert(0, f"{D}/17. Revisao 5.0 - Fase 1/01. Scripts"); from f1_comum import eventos
F2 = f"{D}/18. Revisao 5.0 - Fase 2/02. Resultados"
def add(ym, k):
    y, m = divmod(ym, 100); m += k; y += (m - 1) // 12; m = (m - 1) % 12 + 1; return y * 100 + m
def dist(a, b): return abs((a // 100 * 12 + a % 100) - (b // 100 * 12 + b % 100))
# ato publico (a1/a2/a3), inicio, fonte
A = {
 "1.0/2019": ("2019-10-29", "2019-11-01", "a1", "CG 025/2019 p1: homologacao da CP 016/2019, despacho de 29/10/2019 (DO Rio 30/10/2019)"),
 "1.0/2022": ("2022-04-18", "2022-06-01", "a1", "CG 006/2022 p1: homologacao da CP 005/2022, despacho de 18/04/2022 (DO Rio 25/04/2022)"),
 "2.1/2020": ("2020-01-21", "2020-02-21", "a2", "Termo de resilicao do CG 019/2014: aviso previo a partir de 21/01/2020"),
 "2.1/2021": ("2021-03-28", "2021-04-01", "a1", "CG 02/2021 p1 (imagem): homologacao da CP 04/2021, despacho de 28/03/2021 (DO Rio 29/03/2021)"),
 "2.2/2021": ("2021-02-26", "2021-03-01", "a1", "CG 003/2021 p1: homologacao da CP 002/2021, despacho de 26/02/2021 (DO Rio 01/03/2021)"),
 "3.1/2020": ("2020-01-21", "2020-02-21", "a2", "Termo de resilicao 001/2020 do CG 030/2014: aviso previo a partir de 21/01/2020"),
 "3.1/2021": ("2021-03-29", "2021-04-01", "a1", "CG 01/2021 p1 (imagem): homologacao da CP 005/2021, despacho de 29/03/2021 (DO Rio 30/03/2021)"),
 "3.2/2021": ("2021-08-23", "2021-09-01", "a1", "CG 007/2021 p1: homologacao da CP 018/2021, despacho de 23/08/2021 (DO Rio 24/08/2021)"),
 "3.3/2021": ("2021-04-12", "2021-05-01", "a1", "CG 02/2021 p1 (imagem): homologacao da CP 07/2021, despacho de 12/04/2021 (DO Rio 13/04/2021)"),
 "4.0/2019": (None, "2019-08-01", "a3", "CG 011/2019 emergencial (CPEMERG 021/2019): sem data de dispensa/assinatura nas paginas lidas; empenho em 29/07/2019"),
 "4.0/2020": ("2020-07-23", "2020-07-27", "a1", "CG 008/2020 p1: homologacao da CP 001/2020, Resolucao SMS 4.482 de 23/07/2020"),
 "4.0/2022": ("2022-03-22", "2022-05-01", "a1", "CG 001/2022 p1: homologacao da CP 002/2022, despacho de 22/03/2022 (DO Rio 23/03/2022)"),
 "5.1/2019": (None, "2019-07-02", "a3", "CG 012/2019 (180 dias): sem data de ato nas paginas lidas"),
 "5.1/2020": (None, "2019-12-29", "a2", "Convenio 062/2019 RioSaude: instrumento nao lido"),
 "5.1/2021": ("2021-03-28", "2021-07-19", "a1", "CG 009/2021 p1 (imagem): despacho 'datado de 28/03/2021', publicado no DO Rio de 14/07/2021"),
 "5.2/2019": (None, "2019-07-02", "a3", "CG 008/2019 (180 dias): sem data de ato nas paginas lidas; empenho em 03/07/2019"),
 "5.2/2020": (None, "2019-12-29", "a2", "Convenio 061/2019 RioSaude: instrumento nao lido"),
 "5.2/2021": ("2021-04-26", "2021-05-01", "a1", "CG 002/2021 (AP 5.2) p1: homologacao da CP 08/21, despacho de 26/04/2021 (DO Rio 27/04/2021)"),
 "5.3/2020": ("2020-08-21", "2020-10-07", "a1", "CG 007/2020 p1: homologacao da CP 002/2020, despacho de 21/08/2020 (DO Rio 24/08/2020)"),
 "5.3/2021": ("2021-06-10", "2021-08-01", "a1", "CG 004/2021 p1: homologacao da CP 009/2021, despacho de 10/06/2021 (DO Rio 10/06/2021)"),
}
T = eventos(); rows = []
pf = pd.read_csv(f"{D}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv")
d3 = pd.read_csv(f"{D}/07. Transicoes - classificacao documental/04. Resultados/D3_codificacao_25_trocas.csv", encoding="utf-8-sig")
eq = pd.read_csv(f"{F2}/painel_equipes_ap_mes.csv"); eq["AP"] = eq.AP.map(lambda x: f"{float(x):.1f}")
vac = pd.read_csv(f"{F2}/vacancia_medica_perdas.csv"); vac["AP"] = vac.AP.map(lambda x: f"{float(x):.1f}")
tr = pd.read_csv(f"{F2}/F2_23_trajetoria_por_evento.csv", encoding="utf-8-sig"); tr = tr[(tr.tipo == "troca") & (tr.h.astype(str) == "3")]; tr["AP"] = tr.AP.map(lambda x: f"{float(x):.1f}")
PRall = [("2.2", 202303), ("3.1", 202304), ("3.3", 202305), ("5.2", 202305), ("5.1", 202307), ("5.3", 202308), ("3.2", 202309), ("4.0", 202405), ("1.0", 202406),
         ("1.0", 202606), ("2.1", 202504), ("2.2", 202503), ("3.1", 202504), ("3.2", 202509), ("3.3", 202505), ("5.1", 202507), ("5.2", 202505), ("5.3", 202508), ("4.0", 202605)]
evall = T + [("3.3", 202003)] + PRall
eq["base"] = [not any(a == ap and dist(m, ym) <= 12 for a, m in evall) for ap, ym in zip(eq.AP, eq.ym)]
bAP = eq[eq.base].groupby("AP").z1.agg(["mean", "size"]); bpool = eq[eq.base].z1.mean()
for ap, m0 in T:
    key = f"{ap}/{[y for (a, mm), y in zip(T, [m // 100 for _, m in T]) if a == ap and mm == m0][0]}"
    key = next(k for k, v in A.items() if k.startswith(ap + "/") and int(v[1][:4] + v[1][5:7]) // 1 in (m0, add(m0, -1)))
    ato, ini, reg, fonte = A[key]
    ant = (date.fromisoformat(ini) - date.fromisoformat(ato)).days if ato else np.nan
    w = [add(m0, k) for k in range(3)]
    z = eq[(eq.AP == ap) & eq.ym.isin(w)].z1.mean()
    base = bAP.loc[ap, "mean"] if ap in bAP.index and bAP.loc[ap, "size"] >= 6 else bpool
    v = vac[(vac.AP == ap) & vac.ym.isin(w) & (vac.situacao != "censurado")]
    t = tr[(tr.AP == ap) & (tr.m0 == m0)]
    p = pf[pf.troca == key]; r3 = d3[d3.troca == key]
    rows.append(dict(troca=key, AP=ap, m0=m0, regra=reg, data_ato=ato, data_inicio=ini, antecedencia_dias=ant, fonte=fonte,
                     modalidade=r3.regra_principal.iloc[0], O1_excesso_y1=p.excesso.iloc[0],
                     O2_excesso_z1=z - base, O3_vac3m=(v.meses_sem_medico >= 3).mean() if len(v) else np.nan, n_perdas_med=len(v),
                     O4_D=t.D.iloc[0] if len(t) else np.nan))
R = pd.DataFrame(rows).sort_values("antecedencia_dias"); R.to_csv(f"{OUT}/F3_31_trocas.csv", index=False, encoding="utf-8-sig")
pd.set_option("display.width", 250); print(R.drop(columns="fonte").round(3).to_string(index=False))
rng = np.random.default_rng(20261124); Os = ["O1_excesso_y1", "O2_excesso_z1", "O3_vac3m", "O4_D"]
S = []
k = R.dropna(subset=["antecedencia_dias"])
for o in Os:
    x = k.dropna(subset=[o]); a = x.antecedencia_dias.rank().values; b = x[o].rank().values
    rho = np.corrcoef(a, b)[0, 1]; perm = np.array([np.corrcoef(a, rng.permutation(b))[0, 1] for _ in range(9999)])
    S.append(dict(desfecho=o, n=len(x), rho=rho, p_perm_bilateral=(np.abs(perm) >= abs(rho) - 1e-12).mean(), p_perm_unilateral_neg=(perm <= rho + 1e-12).mean()))
S = pd.DataFrame(S); S.to_csv(f"{OUT}/F3_31_spearman.csv", index=False, encoding="utf-8-sig"); print(S.round(3).to_string(index=False))
k = k.assign(grupo=np.where(k.antecedencia_dias >= 30, ">=30 dias", "<30 dias"))
G = k.groupby("grupo")[Os].agg(["mean", "median", "size"]); G.to_csv(f"{OUT}/F3_31_grupos_antecedencia.csv", encoding="utf-8-sig"); print(G.round(3).to_string())
M = R.groupby("modalidade")[Os].agg(["mean", "median", "size"]); M.to_csv(f"{OUT}/F3_31_modalidade.csv", encoding="utf-8-sig"); print(M.round(3).to_string())
print("A: n determinadas", R.antecedencia_dias.notna().sum(), "mediana", R.antecedencia_dias.median(), "min", R.antecedencia_dias.min(), "max", R.antecedencia_dias.max(), ">=30:", (R.antecedencia_dias >= 30).sum())
# sensibilidade nao registrada: 5.1/2021 pela data de publicacao (14/07/2021 -> 5 dias)
k2 = k.copy(); k2.loc[k2.troca == "5.1/2021", "antecedencia_dias"] = 5
a = k2.antecedencia_dias.rank().values; b = k2.O1_excesso_y1.rank().values; rho = np.corrcoef(a, b)[0, 1]
perm = np.array([np.corrcoef(a, rng.permutation(b))[0, 1] for _ in range(9999)])
print("SENS (post hoc) 5.1/2021 = 5 dias: rho O1", round(rho, 3), "p bilateral", round((np.abs(perm) >= abs(rho) - 1e-12).mean(), 3))
