"""Item #13 (Leon): controle de cortes de equipes no modelo mensal (2). Usa só painéis agregados AP-mês."""
import sys, numpy as np, pandas as pd
D = "/mnt/user-data/uploads/TCC/03. Dados"
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts")
import est_fase5 as E5
t = pd.read_csv(f"{D}/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv", dtype={"AP": str})
t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0)
base = t[(t.m0 >= 201907) & (t.m0 <= 202206)][["AP", "m0"]].values.tolist(); assert len(base) == 20
def idx(ym): return (ym // 100) * 12 + ym % 100
d = pd.read_csv(f"{D}/09. CNES-PF mensal (trocas)/03. Resultados/painel_ap_mes.csv", dtype={"AP": str}); d["ano"] = d.ym
for c in ["J", "P3", "Bpre", "Bpost"]: d[c] = 0.0
for ap, m0 in base:
    k = d.ym.map(idx) - idx(m0); s = d.AP == ap
    d.loc[s & k.between(0, 2), "J"] += 1; d.loc[s & k.between(-3, -1), "P3"] += 1
    d.loc[s & k.between(-12, -4), "Bpre"] += 1; d.loc[s & k.between(4, 12), "Bpost"] += 1
q = pd.read_csv(f"{D}/18. Revisao 5.0 - Fase 2/02. Resultados/painel_equipes_ap_mes.csv", dtype={"AP": str})
# na linha t do painel de equipes, 'equipes' = equipes ativas em t-1 e z5 = % delas desativadas em t e t+1
q = q.sort_values(["AP", "ym"]); q["eq_tm1"] = q.equipes; q["eq_tp1"] = q.groupby("AP").equipes.shift(-2)
q["var_eq"] = 100 * (q.eq_tp1 - q.eq_tm1) / q.eq_tm1          # variação líquida de equipes entre t-1 e t+1, em %
q["corte_eq"] = q.var_eq.clip(upper=0)
d = d.merge(q[["AP", "ym", "z5", "var_eq", "corte_eq"]], on=["AP", "ym"], how="left")
print("linhas", len(d), "sem controle:", d[["z5", "corte_eq"]].isna().sum().to_dict())
print(d[["z5", "var_eq", "corte_eq"]].describe().round(2).to_string())
print("média nos meses J>0 vs J=0:\n", d.groupby(d.J > 0)[["z5", "var_eq", "corte_eq"]].mean().round(2))
MJ = ["J", "P3", "Bpre", "Bpost"]; B = int(sys.argv[1]) if len(sys.argv) > 1 else 999
out = []
for nome, ctl in [("sem controle (principal)", []), ("controle z5 (equipes desativadas)", ["z5"]),
                  ("controle corte líquido de equipes", ["corte_eq"]), ("controle variação líquida de equipes", ["var_eq"]),
                  ("controles z5 + corte líquido", ["z5", "corte_eq"])]:
    for r in E5.estimar(d, "y1", MJ, controles=ctl, testar=["J"] + ctl, B=B):
        r.update(especificacao=nome); out.append(r)
        print(f"{nome:38s} {r['regressor']:9s} {r['coef']:7.3f} ({r['ep']:.3f}) p={r['p_wcr']:.4f} n={r['n']}", flush=True)
pd.DataFrame(out).to_csv("R13_controle_cortes.csv", index=False, encoding="utf-8-sig")
