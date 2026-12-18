"""Etapa 1.3: controle de qualidade dos dezembros do CNES-PF do Rio. So imprime contagens agregadas.
eSF por ano: esf_por_ap_cnes_2007_2025.csv (CNES-EP, equipes ativas em dezembro; projeto do TCC, 16/11/2026).
"""
import glob, os, re
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "02. Microdados PF Rio (dezembros)")
OUT = os.path.join(BASE, "03. Resultados", "1.3_qualidade_pf_por_ano.csv")
ESF = {2010: 283, 2011: 583, 2012: 711, 2013: 695, 2014: 811, 2015: 842, 2016: 1111, 2017: 1194, 2018: 1047,
       2019: 820, 2020: 1084, 2021: 1169, 2022: 1268, 2023: 1294, 2024: 1358, 2025: 1376}
CBOS = {"med_esf_225142": "225142", "enf_esf_223565": "223565", "med_esf_antigo_2231F9": "2231F9",
        "enf_generico_223505": "223505", "acs_515105": "515105"}

linhas = []
for f in sorted(glob.glob(os.path.join(SRC, "pf_rio_*.csv.gz"))):
    ano = int(re.search(r"pf_rio_(\d{4})12", f).group(1))
    d = pd.read_csv(f, dtype=str, keep_default_na=False)
    cns, cpf, cbo = d.CNS_PROF.str.strip(), d.CPF_PROF.str.strip(), d.CBO.str.strip()
    cns_ok = cns.str.fullmatch(r"\d{15}") & ~cns.str.fullmatch(r"9{15}")
    l = {"ano": ano, "competencia_ok": (d.COMPETEN.str.strip() == f"{ano}12").mean() == 1,
         "vinculos": len(d), "unidades_cnes": d.CNES.nunique(),
         "profissionais_cns": cns[cns_ok].nunique(), "profissionais_cpf": cpf.nunique(),
         "cns_valido_%": round(100 * cns_ok.mean(), 2), "cns_provisorio_98_%": round(100 * cns.str.startswith("98").mean(), 1),
         "cpf_vazio_9s_%": round(100 * cpf.str.fullmatch(r"9{11}").mean(), 2),
         "cpf_so_digitos_%": round(100 * cpf.str.fullmatch(r"\d{11}").mean(), 2),
         "nome_preenchido_%": round(100 * (d.NOMEPROF.str.strip() != "").mean(), 2),
         "distrsan_preenchido_%": round(100 * (d.DISTRSAN.str.strip().str.strip("0") != "").mean(), 1),
         "linhas_duplicadas": int(d.duplicated(["CNS_PROF", "CNES", "CBO"]).sum())}
    for k, c in CBOS.items():
        l[k] = int(cns[(cbo == c) & cns_ok].nunique())
    l["esf_equipes_cnes_ep"] = ESF.get(ano)
    l["razao_med_esf_por_equipe"] = round(l["med_esf_225142"] / ESF[ano], 2)
    l["razao_enf_esf_por_equipe"] = round(l["enf_esf_223565"] / ESF[ano], 2)
    l["razao_med_antigo_por_equipe"] = round(l["med_esf_antigo_2231F9"] / ESF[ano], 2)
    l["unidades_com_med_esf"] = d.loc[cbo == "225142", "CNES"].nunique()
    linhas.append(l)

q = pd.DataFrame(linhas)
def alerta(r):
    a = []
    if not r["competencia_ok"]: a.append("competencia divergente")
    if r["cns_valido_%"] < 99: a.append("CNS invalido >1%")
    if not (0.8 <= r["razao_med_esf_por_equipe"] <= 1.3): a.append("razao medico ESF/equipe fora de 0,8-1,3")
    if not (0.8 <= r["razao_enf_esf_por_equipe"] <= 1.3): a.append("razao enfermeiro ESF/equipe fora de 0,8-1,3")
    if r["linhas_duplicadas"] > 0: a.append("duplicatas CNS+CNES+CBO")
    return "; ".join(a)
q["alertas"] = q.apply(alerta, axis=1)
q.to_csv(OUT, index=False, encoding="utf-8-sig")
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
print(q.drop(columns=["alertas"]).T.to_string())
print(); print(q[["ano", "alertas"]].to_string(index=False))
