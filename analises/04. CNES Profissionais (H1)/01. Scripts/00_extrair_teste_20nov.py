"""Baixa PFRJ de cada competência e grava só o município do Rio (330455) em CSV."""
import ftplib, os, sys, csv
from dbfread import DBF
from pyreaddbc import dbc2dbf

FTP_DIR = "/dissemin/publicos/CNES/200508_/Dados/PF"
COLS = ["CNES", "CODUFMUN", "CPF_PROF", "CPFUNICO", "CNS_PROF", "NOMEPROF", "CBO", "VINCULAC", "COMPETEN"]
os.makedirs("cnes_pf_rj", exist_ok=True); W=os.path.expanduser("~/work"); os.makedirs(W, exist_ok=True)
for comp in sys.argv[1:]:
    out = f"cnes_pf_rj/rio_{comp}.csv"
    if os.path.exists(out):
        continue
    ftp = ftplib.FTP("ftp.datasus.gov.br", timeout=60); ftp.login(); ftp.cwd(FTP_DIR)
    nomes = [n for n in ftp.nlst() if n.upper().startswith(f"PFRJ{comp}")]
    with open(out + ".part", "w", newline="", encoding="utf-8") as fo:
        w = csv.writer(fo); w.writerow(COLS)
        for nome in nomes:
            dbc = f"{W}/{nome}"
            if not os.path.exists(dbc):
                with open(dbc + ".part", "wb") as f:
                    ftp.retrbinary(f"RETR {nome}", f.write)
                os.replace(dbc + ".part", dbc)
            dbf = dbc[:-4] + ".dbf"
            if not os.path.exists(dbf):
                dbc2dbf(dbc, dbf)
            for r in DBF(dbf, encoding="latin1", char_decode_errors="replace"):
                if str(r.get("CODUFMUN", "")).startswith("330455"):
                    w.writerow([r.get(c, "") for c in COLS])
    ftp.quit()
    os.replace(out + ".part", out)
    print("ok", comp, flush=True)
