"""Baixa PFRJ<AAMM>.dbc do FTP do DATASUS (cache em ~/work), converte e grava so o municipio do Rio (CODUFMUN 330455).
Leitura do DBF em bloco (numpy), sem NOMEPROF e sem CNS_PROF. Uso: python 01_baixar_extrair_mensal.py 201801 202312 [segundos]"""
import os, sys, time, gzip, csv, subprocess, numpy as np
from pyreaddbc import dbc2dbf
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(B, "02. Microdados Rio (mensal)"); CACHE = os.path.expanduser("~/work")
URL = "ftp://ftp.datasus.gov.br/dissemin/publicos/CNES/200508_/Dados/PF/PFRJ{}.dbc"
COLS = ["COMPETEN", "CNES", "TP_UNID", "CNPJ_MAN", "CPF_PROF", "CBO", "VINCULAC", "PROF_SUS", "HORAOUTR", "HORAHOSP", "HORA_AMB"]
def meses(a, b):
    y, m = divmod(int(a), 100); Y, M = divmod(int(b), 100)
    while (y, m) <= (Y, M):
        yield f"{y}{m:02d}"; m += 1
        if m > 12: y, m = y + 1, 1
def le_dbf(path):
    raw = open(path, "rb").read()
    n = int.from_bytes(raw[4:8], "little"); hl = int.from_bytes(raw[8:10], "little"); rl = int.from_bytes(raw[10:12], "little")
    campos = {}; off = 1; i = 32
    while raw[i] != 0x0D:
        nome = raw[i:i+11].split(b"\x00")[0].decode(); ln = raw[i+16]
        campos[nome] = (off, ln); off += ln; i += 32
    rec = np.frombuffer(raw, dtype=np.uint8, count=n * rl, offset=hl).reshape(n, rl)
    o, l = campos["CODUFMUN"]
    mask = (rec[:, o:o+6] == np.frombuffer(b"330455", dtype=np.uint8)).all(axis=1) & (rec[:, 0] != 0x2A)
    sub = rec[mask]
    out = {}
    for c in COLS:
        if c not in campos: out[c] = [""] * len(sub); continue
        o, l = campos[c]
        out[c] = [bytes(r).decode("latin1").strip() for r in sub[:, o:o+l]]
    return out, len(sub)
lim = time.time() + (int(sys.argv[3]) if len(sys.argv) > 3 else 150)
for ym in meses(sys.argv[1], sys.argv[2]):
    if time.time() > lim: print("tempo esgotado antes de", ym); break
    dest = os.path.join(DEST, f"pf_rio_{ym}.csv.gz")
    if os.path.exists(dest): continue
    aamm = ym[2:]; dbc = os.path.join(CACHE, f"PFRJ{aamm}.dbc"); dbf = dbc[:-4] + ".dbf"
    if not os.path.exists(dbc):
        r = subprocess.run(["curl", "-s", "--max-time", "120", "-o", dbc + ".part", URL.format(aamm)])
        if r.returncode or os.path.getsize(dbc + ".part") < 1e6: print("falha download", ym); continue
        os.replace(dbc + ".part", dbc)
    if not os.path.exists(dbf): dbc2dbf(dbc, dbf)
    d, k = le_dbf(dbf)
    with gzip.open(dest + ".part", "wt", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(COLS); w.writerows(zip(*[d[c] for c in COLS]))
    os.replace(dest + ".part", dest); os.remove(dbf)
    print("ok", ym, k, flush=True)
