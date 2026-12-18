"""D1 (complemento 2): paginas 5 a 12 dos contratos do IPCEP (base legal da selecao) e 4os termos aditivos dos contratos
do IABAS de 2015 (vigencia que terminou em 2019)."""
import os, subprocess, csv
SRC = os.path.expanduser("~/mnt/TCC/02. Documentos Claude/01. Contratos OS (PDFs)")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "02. Paginas extraidas")
ALVOS = [("5.1/2019","entra","AP5.1__Contrato-de-Gestao-012_2019.pdf",range(5,13)),("5.2/2019","entra","AP5.2__Contrato-de-Gestao-008_2019.pdf",range(5,13)),
         ("4.0/2019","sai","AP4.0__4°-Termo-Aditivo-012_2017.pdf",None),("5.1/2019","sai","AP5.1__4°-Termo-Aditivo-013_2017.pdf",None),
         ("5.2/2019","sai","AP5.2__4o-Termo-Aditivo-012_2017-1.pdf",None),("4.0/2022","sai","AP4.0__Contrato-de-Gestao-008_2020__compressed-compactado.pdf",range(5,9))]
rows = []
for troca, papel, arq, rg in ALVOS:
    f = os.path.join(SRC, arq)
    n = int([l for l in subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout.splitlines() if l.startswith("Pages:")][0].split()[1])
    pags = list(rg) if rg else (list(range(1, n + 1)) if n <= 8 else [1, 2, 3, 4, n - 1, n])
    out = os.path.join(OUT, arq.replace(".pdf", "__p" + "-".join(map(str, pags)) + ".pdf"))
    if not os.path.exists(out):
        tmp = []
        for p in pags:
            t = f"/tmp/pg_{p}.pdf"; subprocess.run(["pdfseparate", "-f", str(p), "-l", str(p), f, t]); tmp.append(t)
        subprocess.run(["pdfunite"] + tmp + [out]); [os.remove(t) for t in tmp]
    rows.append((troca, papel, arq, n, os.path.basename(out))); print(os.path.basename(out))
with open(os.path.join(OUT, "00_mapa_documentos.csv"), "a", newline="", encoding="utf-8-sig") as fh: csv.writer(fh).writerows(rows)
