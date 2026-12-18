"""Painel bairro-mes (Y1, Y2, pesos) e dose por bairro em cada troca (perda de medicos e enfermeiros ESF das unidades do bairro, m0-1 -> m0+2)."""
import os, sys, re, glob, pandas as pd, numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DADOS = os.path.dirname(B)
sys.path.insert(0, os.path.join(DADOS, "04. CNES Profissionais (H1)", "01. Scripts")); from comum import APOIO, mapa_recadastro, trocas
S = os.path.join(B, "02. Dados SINASC (TabNet Rio)"); O = os.path.join(B, "03. Resultados")
M = os.path.join(DADOS, "09. CNES-PF mensal (trocas)", "02. Microdados Rio (mensal)")
def ler(f):
    import html; L = [l for l in html.unescape(open(f, encoding="utf-8").read()).splitlines() if l.strip()]; cab = [x.strip('"').strip() for x in L[0].split(";")]
    rows = []
    for l in L[1:]:
        p = [x.strip('"') for x in l.split(";")]
        if re.match(r"\d{3} ", p[0]): rows.append(dict([("bairro_cod", p[0][:3])] + [(cab[j], int(p[j]) if p[j].strip().lstrip("-").isdigit() else 0) for j in range(1, min(len(p), len(cab))) if cab[j]]))
    return pd.DataFrame(rows).fillna(0)
R = []
for f in sorted(glob.glob(os.path.join(S, "cons_*.csv"))):
    ym = int(re.search(r"(\d{6})", f).group(1)); c = ler(f); i = ler(f.replace("cons_", "inicio_"))
    c["ninf"] = c[[x for x in ["Nenhuma", "1-3 vezes", "4-6 vezes", "7 e +"] if x in c]].sum(axis=1); c["n7"] = c.get("7 e +", 0)
    meses = [x for x in ["Primeiro", "Segundo", "Terceiro", "Quarto", "Quinto", "Sexto", "Setimo", "Oitavo", "Nono", "Decimo"] if x in i]
    i["ninf2"] = i[meses].sum(axis=1); i["n1t"] = i[[x for x in ["Primeiro", "Segundo", "Terceiro"] if x in i]].sum(axis=1)
    x = c[["bairro_cod", "ninf", "n7", "Total"]].merge(i[["bairro_cod", "ninf2", "n1t"]], on="bairro_cod", how="outer").fillna(0); x["ym"] = ym; R.append(x)
d = pd.concat(R); ap = pd.read_csv(os.path.join(O, "bairros_ap.csv"), dtype=str); d = d.merge(ap[["bairro_cod", "AP"]], on="bairro_cod")
d = d[d.AP.str.match(r"\d\.\d$", na=False)]
cob = d.groupby(d.ym // 100).apply(lambda g: g.ninf2.sum() / g.Total.sum()); print("informacao do mes de inicio por ano:", cob.round(2).to_dict())
d["Y1"] = 100 * d.n7 / d.ninf.where(d.ninf > 0); d["Y2"] = 100 * d.n1t / d.ninf2.where(d.ninf2 > 0)
d.loc[(d.ym // 100).map(cob) < 0.5, ["Y2", "ninf2"]] = np.nan
d.to_csv(os.path.join(O, "painel_bairro_mes.csv"), index=False, encoding="utf-8-sig")
# dose
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); c["tem_esf"] = c.tem_esf.astype(str).eq("True")
REC = mapa_recadastro(); u = pd.read_csv(os.path.join(O, "unidades_bairro.csv"), dtype=str); u = u[u.usa.eq("True")]
ub = dict(zip(u.CNES.replace(REC), u.bairro_cod))
cbo = {"223116": "medico", "2235C1": "enfermeiro", "225142": "medico", "223565": "enfermeiro"}
def est(ym):
    a = str(min(max(ym // 100, 2010), 2025)); f = pd.read_csv(os.path.join(M, f"pf_rio_{ym}.csv.gz"), dtype=str, keep_default_na=False)
    e = f[f.CBO.isin(cbo) & ~f.VINCULAC.str[:2].eq("05")].merge(c[(c.ano == a) & c.tem_esf][["CNES", "AP_fixa"]], on="CNES")
    e = e.assign(CNES_u=e.CNES.replace(REC), cat=e.CBO.map(cbo)); e["bairro_cod"] = e.CNES_u.map(ub)
    return e.dropna(subset=["bairro_cod"])[["CPF_PROF", "cat", "CNES_u", "bairro_cod", "AP_fixa"]].drop_duplicates()
def add(ym, k): y, m = divmod(ym, 100); t = y * 12 + m - 1 + k; return (t // 12) * 100 + t % 12 + 1
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def mes0(x): y, m = x.year, x.month + (1 if x.day > 15 else 0); return (y + (m > 12)) * 100 + ((m - 1) % 12 + 1)
t["m0"] = t.dt.map(mes0); rows = []
for ap_, m0 in t[["AP", "m0"]].values:
    try: e0, e1 = est(add(m0, -1)), est(add(m0, 2))
    except FileNotFoundError: print("sem extrato para", ap_, m0); continue
    e0 = e0[e0.AP_fixa == ap_]; k1 = set(zip(e1.CPF_PROF, e1.cat, e1.CNES_u))
    e0["sai"] = [x not in k1 for x in zip(e0.CPF_PROF, e0.cat, e0.CNES_u)]
    g = e0.groupby("bairro_cod").agg(S0=("sai", "size"), D=("sai", "sum")).reset_index(); g["AP"] = ap_; g["m0"] = m0; rows.append(g)
dz = pd.concat(rows); dz["perda"] = 100 * dz.D / dz.S0
dz.to_csv(os.path.join(O, "dose_bairro_troca.csv"), index=False, encoding="utf-8-sig")
print("trocas com dose:", dz.groupby(["AP", "m0"]).ngroups, "| bairros-troca:", len(dz), "| perda media ponderada por troca (%):")
print(dz.groupby(["AP", "m0"]).apply(lambda g: 100 * g.D.sum() / g.S0.sum()).round(1).to_string())
print("dispersao entre bairros (dp da perda dentro da troca, media):", round(dz.groupby(["AP", "m0"]).perda.std().mean(), 1))
