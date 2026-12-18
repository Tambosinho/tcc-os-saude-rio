"""Pre-registro R2/R3: rotatividade trimestral pela formula do contrato, por AP, calculada no CNES-PF (medicos e enfermeiros ESF)."""
import os, sys, pandas as pd, numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DADOS = os.path.dirname(B)
sys.path.insert(0, os.path.join(DADOS, "04. CNES Profissionais (H1)", "01. Scripts"))
from comum import APOIO, trocas
import est_fase5 as E5
M = os.path.join(DADOS, "09. CNES-PF mensal (trocas)", "02. Microdados Rio (mensal)"); R = os.path.join(B, "02. Resultados")
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); c["tem_esf"] = c.tem_esf.astype(str).eq("True")
cbo = {"223116": "medico", "2235C1": "enfermeiro", "225142": "medico", "223565": "enfermeiro"}
anos_c = sorted(c.ano.unique())
def estoque(ym):
    a = str(min(max(ym // 100, int(anos_c[0])), int(anos_c[-1])))
    f = pd.read_csv(os.path.join(M, f"pf_rio_{ym}.csv.gz"), dtype=str, keep_default_na=False)
    e = f[f.CBO.isin(cbo) & ~f.VINCULAC.str[:2].eq("05")].merge(c[(c.ano == a) & c.tem_esf][["CNES", "AP_fixa"]], on="CNES")
    e = e.assign(categoria=e.CBO.map(cbo))
    return {ap: set(zip(g.CPF_PROF, g.categoria)) for ap, g in e.groupby("AP_fixa")}
fins = [y * 100 + m for y in range(2009, 2016) for m in (3, 6, 9, 12) if 200912 <= y * 100 + m <= 201512] + \
       [y * 100 + m for y in range(2018, 2024) for m in (3, 6, 9, 12) if 201806 <= y * 100 + m <= 202306]
S = {ym: estoque(ym) for ym in fins}; rows = []
for a, b in zip(fins[:-1], fins[1:]):
    if (b // 100) * 12 + b % 100 - ((a // 100) * 12 + a % 100) != 3: continue
    for ap in sorted(set(S[a]) | set(S[b])):
        s0, s1 = S[a].get(ap, set()), S[b].get(ap, set())
        if not s0: continue
        D, A = len(s0 - s1), len(s1 - s0)
        rows.append(dict(AP=ap, tri=f"{b // 100}T{(b % 100) // 3}", fim=b, S0=len(s0), D=D, A=A, ROT=100 * ((D + A) / 2) / len(s0)))
d = pd.DataFrame(rows); d["periodo"] = np.where(d.fim <= 201512, "2010-2015", "2018-2023")
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0); t["q0"] = t.m0.map(lambda v: (v // 100) * 4 + ((v % 100) - 1) // 3)
d["q"] = d.fim.map(lambda v: (v // 100) * 4 + ((v % 100) - 1) // 3)
for cc in ["T0_2011_15", "T1_2011_15", "T0_2019_22", "T1_2019_22"]: d[cc] = 0.0
ev = t[["AP", "q0", "m0"]].values.tolist()
for ap, q0, m0 in ev:
    per = "2011_15" if m0 <= 201512 else ("2019_22" if 201901 <= m0 <= 202212 else None)
    if per is None: continue
    s = d.AP == ap
    d.loc[s & (d.q == q0), f"T0_{per}"] += 1; d.loc[s & (d.q == q0 + 1), f"T1_{per}"] += 1
d.to_csv(os.path.join(R, "R2_rotatividade_ap_trimestre.csv"), index=False, encoding="utf-8-sig")
print("eventos usados:", [(a, m) for a, q, m in ev if m <= 201512 or 201901 <= m <= 202212])
# R2
d["acima15"] = d.ROT > 15
print(d.groupby("periodo").agg(n=("ROT", "size"), media=("ROT", "mean"), mediana=("ROT", "median"), prop_acima15=("acima15", "mean")).round(3).to_string())
print(d.groupby(["periodo", "AP"]).agg(media=("ROT", "mean"), prop_acima15=("acima15", "mean")).round(2).unstack(0).to_string())
tq = d[(d.T0_2011_15 + d.T0_2019_22) > 0]
print("trimestres de troca (T0):", len(tq), "| prop >15%:", round(tq.acima15.mean(), 3), "| media ROT:", round(tq.ROT.mean(), 2))
print(tq[["AP", "tri", "S0", "D", "A", "ROT"]].round(1).to_string(index=False))
# R3
s = d.copy(); s["ano"] = s.q
res = []
for r in E5.estimar(s, "ROT", ["T0_2011_15", "T1_2011_15", "T0_2019_22", "T1_2019_22"], testar=["T0_2019_22", "T1_2019_22", "T0_2011_15", "T1_2011_15"], B=9999):
    r["dmd80"] = 3.15 * r["ep"]; res.append(r); print(f"{r['regressor']:12s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']}")
pd.DataFrame(res).to_csv(os.path.join(R, "R3_resultados.csv"), index=False, encoding="utf-8-sig")
