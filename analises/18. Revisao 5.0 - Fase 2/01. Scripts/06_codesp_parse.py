"""00_PROTOCOLO_FASE2_item24.md: parser dos relatorios CODESP (mesma regra de 14/11/03_codesp_parse.py), com entidade lida do texto.
Grava so agregados por relatorio. Uso: python 06_codesp_parse.py"""
import re, glob, os, pandas as pd
B = os.path.expanduser("~/mnt/TCC/03. Dados/18. Revisao 5.0 - Fase 2"); TXT = os.path.expanduser("~/work/codesp24/txt")
MES = {m: i + 1 for i, m in enumerate("janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split())}
row = re.compile(r"^\s*(\d+)\s+(.+?)\s{2,}(\d{4})\s+(.+?)\s{2,}(\d{2})/(\d{2})/(\d{4})\s+(\d+)\s+(-?)R\$\s+([\d\.,]+)")
ENT = [("VIVA RIO", "VIVARIO"), ("VIVARIO", "VIVARIO"), ("PAULISTA", "SPDM"), ("SPDM", "SPDM"), ("GNOSIS", "GNOSIS"), ("IGEDES", "IDEIAS/IGEDES"), ("IDEIAS", "IDEIAS/IGEDES")]
idx = pd.read_csv(f"{B}/02. Resultados/CODESP_selecao_24.csv", dtype={"AP": str}).set_index("arquivo")
out = []
for f in sorted(glob.glob(f"{TXT}/*.txt")):
    t = open(f, encoding="utf-8", errors="ignore").read(); nome = os.path.basename(f)[:-4] + ".pdf"
    m = re.search(r"Compet[eê]ncia:\s*([A-Za-zçÇ]+)\s+(?:de\s+)?(\d{4})", t)
    ym = int(m.group(2)) * 100 + MES[m.group(1).lower().replace("ç", "c")] if m else None
    head = (nome + " " + t[:4000]).upper(); ent = next((e for k, e in ENT if k in head), "?")
    folha = None; sal = 0; r25 = 0; mult = 0
    for ln in t.splitlines():
        h = re.match(r"\s*FOLHA\s+\d+\s*-\s*(.+)", ln)
        if h: folha = h.group(1).strip().upper(); continue
        r = row.match(ln)
        if not r: continue
        rub = r.group(3); comp = int(r.group(7)) * 100 + int(r.group(6)); q = int(r.group(8)); neg = r.group(9) == "-"
        if folha and folha.startswith("NORMAL") and rub == "3000" and not neg and comp == ym: sal += q
        if folha and "RESCIS" in folha and rub == "3025" and not neg: r25 += q
        if folha and "RESCIS" in folha and rub == "3116" and not neg: mult += q
    i = idx.loc[nome] if nome in idx.index else None
    out.append(dict(arquivo=nome, AP=i.AP if i is not None else None, ym_nome=int(i.ym) if i is not None else None, ym_texto=ym, entidade=ent,
                    H=sal, R=r25, R40=mult, inclui_upa=("UPA" in nome.upper())))
O = pd.DataFrame(out); O.to_csv(f"{B}/02. Resultados/CODESP_agregados_24.csv", index=False, encoding="utf-8-sig")
print(len(O), "sem competencia no texto:", O.ym_texto.isna().sum(), "| competencia texto != nome:", (O.ym_texto.notna() & (O.ym_texto != O.ym_nome)).sum(),
      "| H=0:", (O.H == 0).sum(), "| entidade ?:", (O.entidade == "?").sum())
print(O.groupby("entidade").size().to_dict())
