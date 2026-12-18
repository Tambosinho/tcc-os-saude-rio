"""D1 (complemento): últimos termos aditivos dos contratos que saem, para decidir V1 (término regular ou antecipado)."""
import os, subprocess, csv
SRC = os.path.expanduser("~/mnt/TCC/02. Documentos Claude/01. Contratos OS (PDFs)")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "02. Paginas extraidas")
ALVOS = [("1.0/2019","sai","AP1.0__8o-Termo-Aditivo-021_2019.pdf"),("1.0/2019","sai","AP1.0__7o-Termo-Aditivo-034_2018.pdf"),
 ("2.2/2015","sai","AP2.2__2o-Termo-Aditivo-003_2015.pdf"),("2.2/2015","sai","AP2.2__1o-Termo-Aditivo-004_2013.pdf"),
 ("2.2/2021","sai","AP2.2__9o-Termo-Aditivo-001_2020.pdf"),("2.2/2021","sai","AP2.2__8o-Termo-Aditivo-031_2019.pdf"),
 ("3.2/2021","sai","AP3.2__7o-Termo-Aditivo-010_2020.pdf"),("3.2/2021","sai","AP3.2__6o-Termo-Aditivo-026_2019.pdf"),
 ("4.0/2019","sai","AP4.0__5°-Termo-Aditivo-003_2018.pdf"),("4.0/2019","sai","AP4.0__1°-Termo-Aditivo-018_2019.pdf"),
 ("4.0/2019","sai","AP4.0__2°-Termo-Aditivo-019_2019.pdf"),("4.0/2020","sai","AP4.0__3°-Termo-Aditivo-001_2020.pdf"),
 ("5.1/2019","sai","AP5.1__5°-Termo-Aditivo-003_2018-1.pdf"),("5.2/2019","sai","AP5.2__5o-Termo-Aditivo-002_2018.pdf"),
 ("5.3/2020","sai","AP5.3__8-termo-aditivo-020_2019-area-5.3_compressed-1.pdf"),("5.3/2020","sai","AP5.3__7o-Termo-Aditivo-016_2019.pdf")]
rows = []
for troca, papel, arq in ALVOS:
    f = os.path.join(SRC, arq)
    if not os.path.exists(f): print("FALTA", arq); continue
    n = int([l for l in subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout.splitlines() if l.startswith("Pages:")][0].split()[1])
    pags = list(range(1, n + 1)) if n <= 8 else [1, 2, 3, 4, n - 1, n]
    out = os.path.join(OUT, arq.replace(".pdf", "__p" + "-".join(map(str, pags)) + ".pdf"))
    if not os.path.exists(out):
        tmp = []
        for p in pags:
            t = f"/tmp/pg_{p}.pdf"; subprocess.run(["pdfseparate", "-f", str(p), "-l", str(p), f, t]); tmp.append(t)
        subprocess.run(["pdfunite"] + tmp + [out]); [os.remove(t) for t in tmp]
    rows.append((troca, papel, arq, n, os.path.basename(out))); print(os.path.basename(out))
with open(os.path.join(OUT, "00_mapa_documentos.csv"), "a", newline="", encoding="utf-8-sig") as fh:
    csv.writer(fh).writerows(rows)
