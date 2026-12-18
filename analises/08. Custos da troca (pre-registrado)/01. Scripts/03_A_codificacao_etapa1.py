"""Frente A, etapa 1 do OCR (desvio declarado): paginas 1-20 dos 41 contratos digitalizados e termos completos.
Codifica Q2 (clausula de provisao rescisoria em conta especifica) por contrato."""
import os, re, unicodedata, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados/08. Custos da troca (pre-registrado)")
O = os.path.join(D, "04. Textos OCR")
def norm(s): return re.sub(r"\s+", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower())
rows = []
for f in sorted(os.listdir(O)):
    if not f.endswith("__p1-20.txt"): continue
    n = norm(open(os.path.join(O, f), errors="ignore").read())
    ap = f.split("__")[0].replace("AP", "")
    m = re.findall(r"(?<!\d)(\d{3})[._ -]?(20\d{2})", f.replace("0062022", "006_2022").replace("0112019", "011_2019").replace("0072020", "007_2020"))
    cg = f"{m[0][0]}/{m[0][1]}" if m else f
    clausula = bool(re.search(r"provisionamento.{0,200}conta especifica|conta especifica.{0,200}provisionamento", n))
    rescis = "processos rescisorios" in n
    rows.append(dict(AP=ap, contrato=cg, ano=int(cg[-4:]) if m else None, documento=f, clausula_provisao_conta_especifica=clausula, uso_restrito_a_rescisoes=rescis))
t = pd.DataFrame(rows).sort_values(["ano", "AP"])
t.to_csv(os.path.join(D, "02. Resultados", "A_etapa1_clausula_provisao_por_contrato.csv"), index=False, encoding="utf-8-sig")
print(t[["AP", "contrato", "clausula_provisao_conta_especifica", "uso_restrito_a_rescisoes"]].to_string(index=False))
print(t.groupby(t.ano >= 2013).clausula_provisao_conta_especifica.agg(["sum", "count"]))
