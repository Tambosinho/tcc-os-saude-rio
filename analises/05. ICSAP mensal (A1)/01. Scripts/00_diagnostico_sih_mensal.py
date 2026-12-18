"""A1, etapa 0: diagnostico dos microdados do SIH/RD (residentes no Rio) ja baixados para a Parte 2.
Fonte: Downloads/TCC_dados_AP/sih_rio_resid/rd_AAMM.csv.gz (216 arquivos, jan/2008-dez/2025; competencia).
Verifica: (1) se ha data de internacao (DT_INTER) alem da competencia; (2) defasagem entre internacao e
competencia (para saber o atraso de registro e o corte no fim da serie); (3) cobertura do mapeamento CEP -> AP."""
import os, glob, pandas as pd
SIH = os.path.expanduser("~/mnt/Downloads/TCC_dados_AP")
fs = sorted(glob.glob(f"{SIH}/sih_rio_resid/rd_*.csv.gz"))
print("arquivos:", len(fs), fs[0][-13:], fs[-1][-13:])
m8 = pd.read_csv(f"{SIH}/mapa_cep8_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
m5 = pd.read_csv(f"{SIH}/mapa_cep5_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
L = []
for f in fs:
    r = pd.read_csv(f, dtype=str, usecols=["ANO_CMPT", "MES_CMPT", "IDENT", "CEP", "DIAG_PRINC", "DT_INTER"])
    L.append(r)
d = pd.concat(L, ignore_index=True)
print("linhas:", len(d), "| IDENT:", d.IDENT.value_counts().to_dict())
d = d[d.IDENT == "1"].copy()
d["cmpt"] = pd.to_datetime(d.ANO_CMPT + d.MES_CMPT.str.zfill(2), format="%Y%m")
d["inter"] = pd.to_datetime(d.DT_INTER, format="%Y%m%d", errors="coerce")
print("DT_INTER invalida:", d.inter.isna().mean().round(4))
d["lag"] = (d.cmpt.dt.year - d.inter.dt.year) * 12 + (d.cmpt.dt.month - d.inter.dt.month)
print("defasagem competencia - internacao (meses):")
print(d.lag.clip(-1, 13).value_counts(normalize=True).sort_index().round(4).to_string())
cep = d.CEP.str.zfill(8); ap = cep.map(m8); ap = ap.fillna(cep.str[:5].map(m5))
d["AP"] = ap
print("sem AP:", d.AP.isna().mean().round(4))
d["mes_inter"] = d.inter.dt.to_period("M")
c = d.groupby("mes_inter").size()
print("internacoes por mes de internacao, ultimos 14 meses:"); print(c.loc["2024-11":].to_string())
print("primeiros meses:"); print(c.loc[:"2008-04"].to_string())
d[["mes_inter", "AP", "DIAG_PRINC", "lag"]].to_pickle(os.path.expanduser("~/sih_diag.pkl"))
