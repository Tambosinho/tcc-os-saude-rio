import os, re, unicodedata, collections
T = "/home/claude/ocr2/txt"
def norm(s): return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
termos = ["rescis", "provis", "fgts", "aviso previo", "multa", "demiss", "encargos", "ferias", "13", "planilha", "custeio", "folha", "pessoal", "desmobiliz", "passivo trabalh"]
rows = []
for f in sorted(os.listdir(T)):
    s = norm(open(os.path.join(T, f), encoding="utf-8", errors="ignore").read())
    c = {t: s.count(t) for t in termos}
    score = c["rescis"] * 3 + c["provis"] * 3 + c["fgts"] * 2 + c["aviso previo"] * 3 + c["demiss"] * 3 + c["encargos"] + c["ferias"]
    rows.append((f, score, c))
doc = collections.defaultdict(list)
for f, sc, c in rows:
    if sc >= 6: doc[f.split("__p")[0]].append((f.split("__p")[1][:-4], sc))
for d, v in doc.items(): print(d, v)
