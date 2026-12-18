"""D1: documentos de cada troca e páginas a extrair (primeiras 4 e últimas 2; documento inteiro se tiver até 8 páginas).
Saídas e entradas segundo a tabela 3.1 e a lista de contratos da CTGOS."""
import os, subprocess, csv
SRC = os.path.expanduser("~/mnt/TCC/02. Documentos Claude/01. Contratos OS (PDFs)")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "02. Paginas extraidas")
ALVOS = [  # (troca, papel, arquivo)
 ("1.0/2011","sai","AP1.0__Contrato-de-Gestao-no-011_2010.pdf"),("1.0/2011","entra","AP1.0__0-CG-008.2011-CAP-1.0.pdf"),
 ("1.0/2013","sai","AP1.0__1o-TA.002.2012-ao-CG-008.2011.pdf"),("1.0/2013","entra","AP1.0__Contrato-de-Gestao-021_2013.pdf"),
 ("1.0/2019","entra","AP1.0__CG-025_2019-CAP1-ASSINADO_compressed-1.pdf"),
 ("1.0/2022","sai","AP1.0__2o-Termo-Aditivo-no-018_2021.pdf"),("1.0/2022","entra","AP1.0__0-CG-0062022-CAP1.0-SPDM.pdf"),
 ("2.1/2020","sai","AP2.1__Termo-de-Resilicao-1.pdf"),
 ("2.1/2021","entra","AP2.1__0-CG-02.2021-GNOSIS-ASSINADO.pdf"),
 ("2.2/2011","sai","AP2.2__Termo-de-Rescisao.pdf"),("2.2/2011","entra","AP2.2__Contrato-de-Gestao-001_2011.pdf"),
 ("2.2/2015","entra","AP2.2__Contrato-de-Gestao-007_2015.pdf"),
 ("2.2/2021","entra","AP2.2__Contrato-de-Gestao-003_2021.pdf"),
 ("3.1/2020","sai","AP3.1__Termo-de-Resilicao-no-001_2020-1.pdf"),("3.1/2020","sai","AP3.1__11o-TA.020.2019-ao-CG030.2014.pdf"),
 ("3.1/2021","entra","AP3.1__Contrato-de-Gestao-no-01_2021.pdf"),("3.1/2021","entra","AP3.1__Contrato-de-Gestao-no-02_2021_compressed.pdf"),
 ("3.1/2021","sai","AP3.1__Contrato-de-Gestao-no-032_2014.pdf"),
 ("3.2/2021","sai","AP3.2__Contrato-de-Gestao-025_2015.pdf"),("3.2/2021","entra","AP3.2__Contrato-de-Gestao-007_2021.pdf"),
 ("3.3/2021","sai","AP3.3__Termo-de-Resilicao-no-001_2020.pdf"),("3.3/2021","entra","AP3.3__Contrato-de-Gestao-002_2021.pdf"),
 ("4.0/2011","sai","AP4.0__Termo-de-Rescisao-028_2010-do-CG-009_2010-1.pdf"),("4.0/2011","entra","AP4.0__Contrato-de-Gestao-004_2011.pdf"),
 ("4.0/2019","sai","AP4.0__Contrato-de-Gestao-016_2015.pdf"),("4.0/2019","entra","AP4.0__Contrato-de-Gestao-0112019-Emergencial.pdf"),
 ("4.0/2020","entra","AP4.0__CONTRATO-DE-GESTAO-002_2020-EMERGENCIAL-CAP-4_compressed.pdf"),("4.0/2020","entra","AP4.0__Contrato-de-Gestao-008_2020__compressed-compactado.pdf"),
 ("4.0/2022","entra","AP4.0__Contrato-de-Gestao-001_2022.pdf"),
 ("5.1/2019","sai","AP5.1__Contrato-de-Gestao-014_2015.pdf"),("5.1/2019","entra","AP5.1__Contrato-de-Gestao-012_2019.pdf"),
 ("5.1/2021","entra","AP5.1__00-CG-009-2021-CAP5.1-ASSINADO-Copia_compressed.pdf"),
 ("5.2/2019","sai","AP5.2__Contrato-de-Gestao-007_2015-1.pdf"),("5.2/2019","entra","AP5.2__Contrato-de-Gestao-008_2019.pdf"),
 ("5.2/2021","entra","AP5.2__CG_002_21_CAP_52_compressed-4.pdf"),
 ("5.3/2020","sai","AP5.3__Termo-de-Encerramento-SPDM-5.3.pdf"),("5.3/2020","entra","AP5.3__CG.0072020_Compactado.pdf"),
 ("5.3/2021","sai","AP5.3__TERMO-de-RESCISAO-CAP-5.3-ASSINADO.pdf"),("5.3/2021","entra","AP5.3__Contrato-de-Gestao-004_2021-1.pdf"),
]
rows = []
for troca, papel, arq in ALVOS:
    f = os.path.join(SRC, arq)
    if not os.path.exists(f): rows.append((troca, papel, arq, "NAO ENCONTRADO", "")); print("FALTA", arq); continue
    info = subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout
    n = int([l for l in info.splitlines() if l.startswith("Pages:")][0].split()[1])
    pags = list(range(1, n + 1)) if n <= 8 else [1, 2, 3, 4, n - 1, n]
    out = os.path.join(OUT, arq.replace(".pdf", "__p" + "-".join(map(str, pags)) + ".pdf"))
    if not os.path.exists(out):
        tmp = []
        for p in pags:
            t = f"/tmp/pg_{p}.pdf"; subprocess.run(["pdfseparate", "-f", str(p), "-l", str(p), f, t]); tmp.append(t)
        subprocess.run(["pdfunite"] + tmp + [out])
        for t in tmp: os.remove(t)
    rows.append((troca, papel, arq, n, os.path.basename(out)))
with open(os.path.join(OUT, "00_mapa_documentos.csv"), "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["troca", "papel", "arquivo", "paginas_total", "extrato"]); w.writerows(rows)
print(len(rows), "documentos"); 
