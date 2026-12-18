"""Frente A (pre-registro de 21/11/2026): busca dos termos registrados nos PDFs com camada de texto e nas 62 extracoes OCR ja existentes.
Saida: uma linha por ocorrencia (documento, pagina, termo, trecho curto)."""
import os, re, subprocess, unicodedata, pandas as pd
BASE = os.path.expanduser("~/mnt/TCC")
PDF = os.path.join(BASE, "02. Documentos Claude", "01. Contratos OS (PDFs)")
OCR = os.path.join(BASE, "03. Dados", "07. Transicoes - classificacao documental", "03. Textos OCR")
OUT = os.path.join(BASE, "03. Dados", "08. Custos da troca (pre-registrado)", "02. Resultados")
TERMOS = ["rescis", "verbas rescis", "rescisori", "provis", "provisionamento", "desmobiliz", "passivo trabalh", "encargos trabalh",
          "aviso previo", "fgts", "multa", "sucess", "absorc", "aproveitamento de pessoal", "transicao"]
def norm(s): return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
linhas = []; fontes = []
for f in sorted(os.listdir(PDF)):
    if not f.endswith(".pdf"): continue
    t = subprocess.run(["pdftotext", "-layout", os.path.join(PDF, f), "-"], capture_output=True, text=True, errors="ignore").stdout
    if len(re.sub(r"\s", "", t)) <= 500: continue
    fontes.append((f, "texto")); pags = t.split("\f")
    for i, p in enumerate(pags, 1): linhas.append((f, "texto", i, p))
for f in sorted(os.listdir(OCR)):
    if not f.endswith(".txt"): continue
    fontes.append((f, "ocr")); linhas.append((f, "ocr", None, open(os.path.join(OCR, f), errors="ignore").read()))
hits = []
for doc, tipo, pag, txt in linhas:
    n = re.sub(r"\s+", " ", norm(txt))
    for termo in TERMOS:
        for m in re.finditer(re.escape(termo), n):
            hits.append(dict(documento=doc, fonte=tipo, pagina=pag, termo=termo, trecho=n[max(0, m.start()-160): m.end()+200]))
h = pd.DataFrame(hits)
h.to_csv(os.path.join(OUT, "A_ocorrencias_termos.csv"), index=False, encoding="utf-8-sig")
pd.DataFrame(fontes, columns=["documento", "fonte"]).to_csv(os.path.join(OUT, "A_corpus_lido.csv"), index=False, encoding="utf-8-sig")
print("documentos lidos:", len(fontes), "| ocorrencias:", len(h))
print(h.groupby("termo").documento.nunique().sort_values(ascending=False).to_string())
