"""A2.2: equipes de Saude da Familia ativas por AP e mes, jan/2009-set/2025, a partir do CNES-EP mensal (cache ~/work/ep).
Equipe ativa: DT_DESAT = 900001 ou posterior a competencia (mesma regra de esf_ap.py).
Definicao harmonizada: em mai/2020 o CNES passou a usar o tipo 70 (eSF). As equipes ativas tipo 70 em mai/2020 tinham,
em abr/2020, os tipos 01, 02, 03, 04, 10, 11, 33, 34, 35, 36, 37 e 38. Ate abr/2020 contam esses 12 tipos; depois, o 70.
Definicao estreita (a da Parte 2 e da H1: 01, 02, 03, 33, 34, 35 ate abr/2020; 70 depois; a regra anual usava 70 so a partir de dez/2020) guardada para comparacao.
AP: DISTRSAN (norm_ap); sem DISTRSAN, a AP mais frequente da mesma unidade (CNES) em todos os meses."""
import os, glob, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.expanduser("~/work/ep")
APS = {'10': '1.0', '21': '2.1', '22': '2.2', '31': '3.1', '32': '3.2', '33': '3.3', '40': '4.0', '51': '5.1', '52': '5.2', '53': '5.3'}
def norm_ap(x):
    s = str(x or '').strip().replace('.', '')
    if not s.isdigit(): return None
    s = s.lstrip('0'); s = {'4': '40', '1': '10'}.get(s, s); return APS.get(s)
HARM = ['01', '02', '03', '04', '10', '11', '33', '34', '35', '36', '37', '38']
ESTR = ['01', '02', '03', '33', '34', '35']
L = []
for f in sorted(glob.glob(f"{CACHE}/ep_rio_*.csv.gz")):
    ym = int(os.path.basename(f)[7:13])
    e = pd.read_csv(f, dtype=str, keep_default_na=False, usecols=["CNES", "IDEQUIPE", "TIPO_EQP", "DISTRSAN", "DT_DESAT"])
    d = pd.to_numeric(e.DT_DESAT, errors="coerce"); e = e[(d > ym) | (d == 900001)].copy()
    novo = ym >= 202005
    e["harm"] = (e.TIPO_EQP == "70") if novo else e.TIPO_EQP.isin(HARM)
    e["estreita"] = (e.TIPO_EQP == "70") if novo else e.TIPO_EQP.isin(ESTR)
    e = e[e.harm | e.estreita]; e["ym"] = ym; L.append(e)
e = pd.concat(L, ignore_index=True)
e["AP"] = e.DISTRSAN.map(norm_ap)
moda = e.dropna(subset=["AP"]).groupby("CNES").AP.agg(lambda s: s.mode().iloc[0])
e["AP"] = e.AP.fillna(e.CNES.map(moda))
print("equipes sem AP:", int(e.AP.isna().sum()), "de", len(e))
s = e.dropna(subset=["AP"]).groupby(["AP", "ym"]).agg(n_eq=("harm", "sum"), n_eq_estreita=("estreita", "sum"),
                                                        unidades=("CNES", lambda x: x[e.loc[x.index, "harm"]].nunique())).reset_index()
g = pd.MultiIndex.from_product([sorted(s.AP.unique()), sorted(e.ym.unique())], names=["AP", "ym"])
s = s.set_index(["AP", "ym"]).reindex(g, fill_value=0).reset_index()
s["t"] = s.ym.astype(str).str[:4] + "-" + s.ym.astype(str).str[4:]; s["mes_cal"] = s.ym % 100; s["ano"] = s.ym // 100
s.to_csv(os.path.join(BASE, "03. Bases", "equipes_esf_ap_mes.csv"), index=False)
tot = s.groupby("ym")[["n_eq", "n_eq_estreita"]].sum()
print(tot.loc[[y for y in tot.index if y % 100 == 12] + [202004, 202005]].to_string())
print("AP-meses com zero equipes (harmonizada):", int((s.n_eq == 0).sum()))
print(s[s.n_eq == 0].groupby("AP").ym.agg(["min", "max", "count"]).to_string())
