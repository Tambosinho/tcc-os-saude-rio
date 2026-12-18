"""A1.1: serie mensal de ICSAP por AP de residencia, pela DATA DE INTERNACAO (DT_INTER), jan/2008-set/2025.
- Microdados: Downloads/TCC_dados_AP/sih_rio_resid (SIH/RD por competencia, residentes no Rio), AIH normais (IDENT = 1).
- ICSAP: lista da Portaria SAS/MS 221/2008, mesma funcao grupo() de Downloads/TCC_dados_AP/icsap.py.
- AP: CEP de residencia -> AP pelos mapas CNEFE (CEP de 8 digitos; se ausente, 5 digitos), como na Parte 2.
- Corte: out-dez/2025 incompletos (internacoes faturadas em 2026 ainda nao baixadas) -> fora.
- Populacao mensal: pop_estimada anual (painel_full.csv) tomada em 1o de julho e interpolada linearmente;
  meses depois de jul/2025 extrapolados com a variacao 2024-2025.
- icsap_tx = ICSAP do mes por 10 mil hab., ANUALIZADA (x 12), para ficar na escala da Parte 2 (/10 mil hab./ano)."""
import os, glob, numpy as np, pandas as pd
SIH = os.path.expanduser("~/mnt/Downloads/TCC_dados_AP")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.dirname(BASE)
src = open(f"{SIH}/icsap.py", encoding="utf-8").read().split("m8=")[0]
ns = {}; exec(src, ns); grupo = ns["grupo"]
m8 = pd.read_csv(f"{SIH}/mapa_cep8_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
m5 = pd.read_csv(f"{SIH}/mapa_cep5_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
L = []
for f in sorted(glob.glob(f"{SIH}/sih_rio_resid/rd_*.csv.gz")):
    r = pd.read_csv(f, dtype=str, usecols=["IDENT", "CEP", "DIAG_PRINC", "DT_INTER"])
    r = r[r.IDENT == "1"]
    L.append(r[["CEP", "DIAG_PRINC", "DT_INTER"]])
d = pd.concat(L, ignore_index=True)
cep = d.CEP.str.zfill(8); d["AP"] = cep.map(m8).fillna(cep.str[:5].map(m5))
mp = {x: grupo(x) for x in d.DIAG_PRINC.dropna().unique()}
d["icsap"] = (d.DIAG_PRINC.map(mp).fillna(0) > 0).astype(int)
d["mes"] = pd.to_datetime(d.DT_INTER, format="%Y%m%d").dt.to_period("M")
d = d[(d.mes >= pd.Period("2008-01", "M")) & (d.mes <= pd.Period("2025-09", "M")) & d.AP.notna()]
s = d.groupby(["AP", "mes"]).agg(intern=("icsap", "size"), icsap=("icsap", "sum")).reset_index()
# grade completa AP x mes
g = pd.MultiIndex.from_product([sorted(s.AP.unique()), pd.period_range("2008-01", "2025-09", freq="M")], names=["AP", "mes"])
s = s.set_index(["AP", "mes"]).reindex(g, fill_value=0).reset_index()
# populacao mensal
p = pd.read_csv(os.path.join(DADOS, "02. Parte 2 - scripts", "painel_full.csv"), dtype={"AP": str})[["AP", "ano", "pop_estimada"]]
pm = []
for ap, q in p.groupby("AP"):
    x = pd.to_datetime(q.ano.astype(str) + "-07-01").map(pd.Timestamp.toordinal).values; y = q.pop_estimada.values
    for per in pd.period_range("2008-01", "2025-09", freq="M"):
        t = per.to_timestamp().toordinal() + 14
        pm.append((ap, per, float(np.interp(t, x, y)) if t <= x.max() else float(y[-1] + (y[-1] - y[-2]) * (t - x.max()) / 365.25)))
pm = pd.DataFrame(pm, columns=["AP", "mes", "pop"])
s = s.merge(pm, on=["AP", "mes"], how="left")
s["icsap_tx"] = s.icsap / s["pop"] * 1e4 * 12
s["icsap_pct"] = 100 * s.icsap / s.intern
s["ano"] = s.mes.dt.year; s["mes_cal"] = s.mes.dt.month; s["t"] = s.mes.astype(str)
s.drop(columns="mes").to_csv(os.path.join(BASE, "03. Bases", "icsap_ap_mes.csv"), index=False)
print(s.shape, "| AP-mes com zero ICSAP:", int((s.icsap == 0).sum()), "| sem pop:", int(s["pop"].isna().sum()))
# conferencia com a serie anual da Parte 2 (taxa anual por competencia)
a = s.groupby(["AP", "ano"]).agg(icsap=("icsap", "sum")).reset_index().merge(p, on=["AP", "ano"])
a["tx_mensal_soma"] = a.icsap / a.pop_estimada * 1e4
ic = pd.read_csv(os.path.join(DADOS, "02. Parte 2 - scripts", "icsap_ap_ano.csv"), dtype={"AP": str}).merge(p, on=["AP", "ano"])
ic["tx_parte2"] = ic.icsap / ic.pop_estimada * 1e4
c = a.merge(ic[["AP", "ano", "tx_parte2"]], on=["AP", "ano"]); c = c[c.ano <= 2024]
print("corr. taxa anual (internacao) x Parte 2 (competencia):", round(c.tx_mensal_soma.corr(c.tx_parte2), 4),
      "| dif. media:", round((c.tx_mensal_soma - c.tx_parte2).mean(), 2))
print(s.groupby("AP").icsap_tx.mean().round(1).to_dict())
