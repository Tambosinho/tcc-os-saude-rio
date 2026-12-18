"""00_PROTOCOLO_FASE2_itens22_23.md, item 2.2: painel AP x mes de estabilidade da equipe (z1-z5) e descritivo de vacancia medica.
Fonte: rlEstabEquipeProf e tbEquipe (BASE_DE_DADOS_CNES), jun/2018 a out/2026, ja filtrados ao Rio."""
import os, sys, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts")
from comum import APOIO
B = f"{D}/18. Revisao 5.0 - Fase 2"; SRC = f"{B}/03. CNES BASE Rio (sem identificacao direta)"; OUT = f"{B}/02. Resultados"
HARM = {"01", "02", "03", "04", "10", "11", "33", "34", "35", "36", "37", "38"}
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str)
APmap = {a: c[c.ano == str(a)].dropna(subset=["AP_fixa"]).set_index("CNES").AP_fixa.to_dict() for a in range(2018, 2026)}
def meses():
    y, m = 2018, 6
    while (y, m) <= (2026, 10):
        yield y * 100 + m; m += 1
        if m > 12: y, m = y + 1, 1
def fim(ym): return pd.Timestamp(year=ym // 100, month=ym % 100, day=1) + pd.offsets.MonthEnd(0)
def cat(cbo):
    if cbo[:4] in ("2251", "2252", "2253"): return "med"
    if cbo[:4] == "2235": return "enf"
    if cbo == "515105": return "acs"
    return None
S = {}   # ym -> {INE: (AP, set med, set enf, set acs)}
for ym in meses():
    e = pd.read_csv(f"{SRC}/tbEquipe_{ym}.csv.gz", dtype=str, keep_default_na=False)
    r = pd.read_csv(f"{SRC}/rlEstabEquipeProf_{ym}.csv.gz", dtype=str, keep_default_na=False)
    f = fim(ym); novo = ym >= 202005
    e = e[(e.TP_EQUIPE == "70") if novo else e.TP_EQUIPE.isin(HARM)]
    dd = pd.to_datetime(e.DT_DESATIVACAO, dayfirst=True, errors="coerce"); e = e[dd.isna() | (dd > f)]
    e = e.assign(CNES=e.CO_UNIDADE.str[6:]); e["AP"] = e.CNES.map(APmap[min(ym // 100, 2025)]); e = e[e.AP.notna()]
    r = r.merge(e[["CO_UNIDADE", "SEQ_EQUIPE", "CO_EQUIPE", "AP"]], on=["CO_UNIDADE", "SEQ_EQUIPE"])
    dl = pd.to_datetime(r.DT_DESLIGAMENTO, dayfirst=True, errors="coerce"); r = r[(dl.isna() | (dl > f)) & ~r.IND_VINCULACAO.str[:2].eq("05")]
    r = r.assign(cat=r.CO_CBO.map(cat)); r = r[r["cat"].notna()]
    g = {ine: (ap, set(), set(), set()) for ine, ap in zip(e.CO_EQUIPE, e.AP)}
    for ine, p, k in zip(r.CO_EQUIPE, r.CO_PROFISSIONAL_SUS, r["cat"]):
        g[ine][{"med": 1, "enf": 2, "acs": 3}[k]].add(p)
    S[ym] = g
ks = list(meses()); rows = []; perdas = []
for i in range(1, len(ks) - 1):
    t0, t, t1 = ks[i - 1], ks[i], ks[i + 1]; A, Bt, C = S[t0], S[t], S[t1]
    acc = {}
    for ine, (ap, med, enf, acs) in A.items():
        a = acc.setdefault(ap, dict(n_eq=0, n_desc=0, n_med=0, z1n=0, n_par=0, z2n=0, acs_n=0, acs_sai=0))
        a["n_eq"] += 1
        if ine not in Bt and ine not in C: a["n_desc"] += 1; continue
        if ine not in Bt or ine not in C: continue
        _, mb, eb, ab = Bt[ine]; _, mc, ec, ac = C[ine]
        if med:
            a["n_med"] += 1; pm = not (med & (mb | mc)); a["z1n"] += pm
            if pm: perdas.append((ine, ap, t))
            if enf:
                a["n_par"] += 1; a["z2n"] += pm and not (enf & (eb | ec))
        a["acs_n"] += len(acs); a["acs_sai"] += len(acs - (ab | ac))
    sem = {}
    for ine, (ap, med, enf, acs) in Bt.items():
        s = sem.setdefault(ap, [0, 0]); s[0] += 1; s[1] += (len(med) == 0)
    for ap, a in acc.items():
        rows.append(dict(AP=ap, ym=t, equipes=a["n_eq"], equipes_com_medico=a["n_med"],
                         z1=100 * a["z1n"] / a["n_med"] if a["n_med"] else np.nan, z2=100 * a["z2n"] / a["n_par"] if a["n_par"] else np.nan,
                         z3=100 * sem.get(ap, [1, 0])[1] / sem.get(ap, [1, 0])[0], z4=100 * a["acs_sai"] / a["acs_n"] if a["acs_n"] else np.nan,
                         z5=100 * a["n_desc"] / a["n_eq"]))
d = pd.DataFrame(rows); d.to_csv(f"{OUT}/painel_equipes_ap_mes.csv", index=False, encoding="utf-8-sig")
print(d.groupby(d.ym // 100)[["equipes", "z1", "z2", "z3", "z4", "z5"]].mean().round(2).to_string())
# vacancia: meses ate haver medico de novo na equipe (a partir de t), censura no fim da serie
pos = {ym: i for i, ym in enumerate(ks)}; V = []
for ine, ap, t in perdas:
    i = pos[t]; m = None
    for j in range(i, len(ks)):
        g = S[ks[j]].get(ine)
        if g is None: m = "equipe desativada"; break
        if g[1]: m = j - i; break
    V.append(dict(AP=ap, ym=t, meses_sem_medico=m if isinstance(m, int) else np.nan, situacao=("reposto" if isinstance(m, int) else (m or "censurado"))))
pd.DataFrame(V).to_csv(f"{OUT}/vacancia_medica_perdas.csv", index=False, encoding="utf-8-sig")
print("perdas de medico", len(V))
