"""Etapa 1.1: lista os arquivos PFRJ de dezembro (2010-2025) no FTP do DATASUS, com tamanho e data."""
import ftplib, os, csv
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "03. Resultados", "1.1_inventario_ftp_pf_dezembros.csv")
ftp = ftplib.FTP("ftp.datasus.gov.br", timeout=60); ftp.login()
ftp.cwd("/dissemin/publicos/CNES/200508_/Dados/PF")
nomes = ftp.nlst()
linhas = []
for ano in range(2010, 2026):
    comp = f"{ano % 100:02d}12"
    arqs = sorted(n for n in nomes if n.upper().startswith(f"PFRJ{comp}"))
    if not arqs:
        linhas.append([ano, comp, "", "", "", "FALTANDO"]); continue
    for n in arqs:
        mdtm = ftp.sendcmd(f"MDTM {n}").split()[-1]
        linhas.append([ano, comp, n, ftp.size(n), f"{mdtm[:4]}-{mdtm[4:6]}-{mdtm[6:8]}",
                       "parte" if len(arqs) > 1 else "arquivo unico"])
ftp.quit()
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["ano", "competencia", "arquivo", "bytes", "data_publicacao_ftp", "obs"]); w.writerows(linhas)
for l in linhas: print(*l, sep="\t")
