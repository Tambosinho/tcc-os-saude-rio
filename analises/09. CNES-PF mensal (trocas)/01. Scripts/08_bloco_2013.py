"""Adendo 4 (04_ADENDO_BLOCO_2013.md): y3, y3b e y5 por AP e mes (jan/2010-jan/2016); teste da troca 1.0/2013 e descritivo das outras."""
import os, sys, pandas as pd, numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(B), "04. CNES Profissionais (H1)", "01. Scripts"))
from comum import APOIO, mapa_recadastro
M = os.path.join(B, "02. Microdados Rio (mensal)"); R = os.path.join(B, "03. Resultados")
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); c["tem_esf"] = c.tem_esf.astype(str).eq("True")
REC = mapa_recadastro(); E = {}
cbo = {"223116": "medico", "2235C1": "enfermeiro", "225142": "medico", "223565": "enfermeiro"}
y, m = 2009, 12
while (y, m) <= (2016, 2):
    ym = y * 100 + m; a = max(y, 2010)
    f = pd.read_csv(os.path.join(M, f"pf_rio_{ym}.csv.gz"), dtype=str, keep_default_na=False)
    e = f[f.CBO.isin(cbo) & ~f.VINCULAC.str[:2].eq("05")].merge(c[(c.ano == str(a)) & c.tem_esf][["CNES", "AP_fixa"]], on="CNES")
    e = e.assign(categoria=e.CBO.map(cbo), CNES_u=e.CNES.replace(REC)).drop_duplicates(["CPF_PROF", "CNES_u", "categoria"])
    E[ym] = e[["CPF_PROF", "CNES_u", "categoria", "AP_fixa", "VINCULAC"]].rename(columns={"AP_fixa": "AP"})
    m += 1
    if m > 12: y, m = y + 1, 1
ks = sorted(E); k = ["CPF_PROF", "CNES_u", "categoria"]; rows = []
for i in range(1, len(ks) - 1):
    a = E[ks[i - 1]]; t = E[ks[i]][k + ["VINCULAC"]].rename(columns={"VINCULAC": "V_t"})
    s_t = set(map(tuple, t[k].values)); s_t1 = set(map(tuple, E[ks[i + 1]][k].values))
    key = list(map(tuple, a[k].values))
    a = a.assign(lac=[x not in s_t and x in s_t1 for x in key])
    fic = a.merge(t, on=k); fic["y3"] = fic.VINCULAC.str[:2] != fic.V_t.str[:2]; fic["y3b"] = fic.VINCULAC != fic.V_t
    g = a.groupby("AP").agg(estoque=("lac", "size"), y5=("lac", "mean")).join(fic.groupby("AP")[["y3", "y3b"]].mean())
    g[["y3", "y3b", "y5"]] *= 100; g["ym"] = ks[i]; rows.append(g.reset_index())
d = pd.concat(rows); d.to_csv(os.path.join(R, "B4_painel_bloco_2010_2016.csv"), index=False, encoding="utf-8-sig")
def idx(v): return (v // 100) * 12 + v % 100
ev = {"1.0": [201109, 201311], "2.2": [201101, 201501], "4.0": [201102]}
out = []
for ap, ms in ev.items():
    s = d[(d.AP == ap) & (d.estoque >= 10)].sort_values("ym").reset_index(drop=True); I = s.ym.map(idx)
    limpo = np.ones(len(s), bool)
    for m0 in ms: limpo &= (I - idx(m0)).abs().values > 12
    for m0 in ms:
        jan = s[(I - idx(m0)).between(0, 2)]
        for y_ in ["y3", "y3b", "y5"]:
            obs = jan[y_].mean(); roll = s[y_].rolling(3).mean()
            ok = pd.Series(limpo).rolling(3).sum().eq(3).values  # janela inteira em meses limpos
            ref = roll[ok].dropna(); p = (ref >= obs).mean()
            out.append(dict(AP=ap, mes_evento=m0, medida=y_, media_janela=obs, media_limpa=ref.mean(), p95_limpo=ref.quantile(.95),
                            p_empirico=p, n_janelas=len(ref), principal=(ap == "1.0" and m0 == 201311)))
o = pd.DataFrame(out); o.to_csv(os.path.join(R, "B4_resultados_bloco.csv"), index=False, encoding="utf-8-sig")
print(o.round(3).to_string())
print(d[d.AP == "1.0"].set_index("ym").loc[201308:201403, ["estoque", "y3", "y3b", "y5"]].round(1).to_string())
for ym in [201310, 201402]:
    v = E[ym]; v = v[v.AP == "1.0"].VINCULAC.value_counts(); print(ym, v.to_dict())
