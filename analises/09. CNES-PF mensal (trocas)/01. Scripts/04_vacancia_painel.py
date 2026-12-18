"""Adendo 1 (01_ADENDO_VACANCIA.md): horas e vinculos de medicos e enfermeiros da ESF por AP e mes, indice base jul/2018-jun/2019 = 100."""
import os, sys, pandas as pd, numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H1 = os.path.join(os.path.dirname(B), "04. CNES Profissionais (H1)", "01. Scripts"); sys.path.insert(0, H1)
from comum import APOIO
M = os.path.join(B, "02. Microdados Rio (mensal)")
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); c["tem_esf"] = c.tem_esf.astype(str).eq("True")
CBO = {"225142": "medico", "223565": "enfermeiro"}; rows = []
for f in sorted(os.listdir(M)):
    ym = int(f[7:13]); a = ym // 100
    p = pd.read_csv(os.path.join(M, f), dtype=str, keep_default_na=False)
    p = p[p.CBO.isin(CBO) & ~p.VINCULAC.str[:2].eq("05")].merge(c[(c.ano == str(a)) & c.tem_esf][["CNES", "AP_fixa"]], on="CNES")
    h = (pd.to_numeric(p.HORA_AMB, errors="coerce").fillna(0) + pd.to_numeric(p.HORAOUTR, errors="coerce").fillna(0)).clip(upper=40)
    p = p.assign(h=h, cat=p.CBO.map(CBO))
    g = p.groupby(["AP_fixa", "cat"]).agg(horas=("h", "sum"), vinculos=("h", "size")).unstack("cat")
    g.columns = [f"{x}_{y}" for x, y in g.columns]; g["ym"] = ym; rows.append(g.reset_index().rename(columns={"AP_fixa": "AP"}))
d = pd.concat(rows).fillna(0)
base = d[d.ym.between(201807, 201906)].groupby("AP").mean(numeric_only=True)
d["y5"] = 100 * d.horas_medico / d.AP.map(base.horas_medico)
d["y6"] = 100 * d.horas_enfermeiro / d.AP.map(base.horas_enfermeiro)
d["y7"] = 100 * d.vinculos_medico / d.AP.map(base.vinculos_medico)
d.to_csv(os.path.join(B, "03. Resultados", "painel_vacancia_ap_mes.csv"), index=False, encoding="utf-8-sig")
print(d.groupby("AP")[["y5", "y6", "y7"]].agg(["min", "mean", "max"]).round(0).to_string())
