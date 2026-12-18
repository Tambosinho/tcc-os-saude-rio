"""Etapa 1.2: baixa PFRJ de dezembro e grava so o municipio do Rio (CODUFMUN 330455) em CSV compactado.
Uso: python 02_extrair_pf_rio.py 2010 2011 ...   (anos)
Os .dbc/.dbf brutos ficam fora do OneDrive, em ~/work (cache); so o recorte do Rio vai para a pasta 02.
"""
import ftplib, os, sys, csv, gzip
from dbfread import DBF
from pyreaddbc import dbc2dbf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(BASE, "02. Microdados PF Rio (dezembros)")
CACHE = os.path.expanduser("~/work")
FTP_DIR = "/dissemin/publicos/CNES/200508_/Dados/PF"
COLS = ["COMPETEN", "CNES", "CODUFMUN", "DISTRSAN", "TP_UNID", "CNPJ_MAN", "CPF_PROF", "CNS_PROF", "NOMEPROF",
        "CBO", "VINCULAC", "VINCUL_C", "VINCUL_A", "VINCUL_N", "PROF_SUS", "HORAOUTR", "HORAHOSP", "HORA_AMB"]
os.makedirs(DEST, exist_ok=True); os.makedirs(CACHE, exist_ok=True)

for ano in sys.argv[1:]:
    comp = f"{int(ano) % 100:02d}12"
    out = os.path.join(DEST, f"pf_rio_{ano}12.csv.gz")
    if os.path.exists(out):
        print("ja existe", ano); continue
    dbc = os.path.join(CACHE, f"PFRJ{comp}.dbc")
    if not os.path.exists(dbc):
        ftp = ftplib.FTP("ftp.datasus.gov.br", timeout=60); ftp.login(); ftp.cwd(FTP_DIR)
        with open(dbc + ".part", "wb") as f:
            ftp.retrbinary(f"RETR PFRJ{comp}.dbc", f.write)
        ftp.quit(); os.replace(dbc + ".part", dbc)
    dbf = dbc[:-4] + ".dbf"
    if not os.path.exists(dbf) or os.path.getsize(dbf) < os.path.getsize(dbc):
        dbc2dbf(dbc, dbf)
    n = 0
    with gzip.open(out + ".part", "wt", newline="", encoding="utf-8") as fo:
        w = csv.writer(fo); w.writerow(COLS)
        for r in DBF(dbf, encoding="latin1", char_decode_errors="replace"):
            if str(r.get("CODUFMUN", "")).startswith("330455"):
                w.writerow([r.get(c, "") for c in COLS]); n += 1
    os.replace(out + ".part", out)
    print("ok", ano, n, "vinculos", flush=True)
