"""A2.1: baixa os arquivos mensais do CNES-EP (equipes) do RJ, jan/2009-set/2025, do FTP do DATASUS
(ftp.datasus.gov.br/dissemin/publicos/CNES/200508_/Dados/EP/EPRJAAMM.dbc) e guarda so o municipio do Rio
(CODUFMUN 330455) em ~/work/ep/ep_rio_AAAAMM.csv.gz (cache fora do OneDrive; o script baixa de novo se preciso).
Uso: python 01_baixar_ep_mensal.py AAAAMM_inicio AAAAMM_fim"""
import os, sys, subprocess, pandas as pd
sys.path.insert(0, os.path.expanduser("~/mnt/Downloads/TCC_dados_AP")); from ler import read
CACHE = os.path.expanduser("~/work/ep")
ini, fim = sys.argv[1], sys.argv[2]
for per in pd.period_range(f"{ini[:4]}-{ini[4:]}", f"{fim[:4]}-{fim[4:]}", freq="M"):
    ym = f"{per.year % 100:02d}{per.month:02d}"; out = f"{CACHE}/ep_rio_{per.year}{per.month:02d}.csv.gz"
    if os.path.exists(out): continue
    f = f"{CACHE}/EPRJ{ym}.dbc"
    subprocess.run(["curl", "-s", "--max-time", "60", "-o", f, f"ftp://ftp.datasus.gov.br/dissemin/publicos/CNES/200508_/Dados/EP/EPRJ{ym}.dbc"])
    if not os.path.exists(f) or os.path.getsize(f) < 1000: print("falhou", per, flush=True); continue
    r = read(f); r = r[r.CODUFMUN.astype(str) == "330455"]
    r.to_csv(out, index=False, compression="gzip")
    for x in (f, f[:-4] + ".dbf"):
        if os.path.exists(x): os.remove(x)
    print(per, len(r), flush=True)
