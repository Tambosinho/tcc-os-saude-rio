"""Etapa 2 (preparacao): tabelas de apoio a partir dos arquivos ST (estabelecimentos) e EP (equipes) de dezembro,
ja baixados em Downloads/TCC_dados_AP/raw (16-17/11/2026). Uso: python 04_tabelas_apoio.py 2010 2011 ...
Saidas (pasta 04): st_rio_AAAA.csv.gz (unidades do municipio) e ep_esf_rio_AAAA.csv.gz (equipes eSF ativas).
"""
import os, sys, csv, gzip
from dbfread import DBF
from pyreaddbc import dbc2dbf
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "04. Tabelas de apoio (unidades e equipes)")
RAW = os.path.expanduser("~/mnt/Downloads/TCC_dados_AP/raw")
ST_COLS = ["COMPETEN", "CNES", "COD_CEP", "DISTRSAN", "TP_UNID", "NIV_DEP", "CPF_CNPJ", "CNPJ_MAN", "ESFERA_A",
           "NAT_JUR", "TPGESTAO", "CONTRATM", "DT_PUBLM", "CONTRATE", "DT_PUBLE", "VINC_SUS"]
EP_COLS = ["COMPETEN", "CNES", "COD_CEP", "DISTRSAN", "TP_UNID", "IDEQUIPE", "TIPO_EQP", "NOME_EQP", "ID_AREA",
           "NOMEAREA", "DT_ATIVA", "DT_DESAT", "MOTDESAT", "CNPJ_MAN"]
ESF_ATE_2019 = {"01", "02", "03", "33", "34", "35"}

def abrir(prefixo, ano):
    dbc = os.path.join(RAW, f"{prefixo}RJ{ano % 100:02d}12.dbc"); dbf = dbc[:-4] + ".dbf"
    if not os.path.exists(dbf): dbc2dbf(dbc, dbf)
    return DBF(dbf, encoding="latin1", char_decode_errors="replace")

for ano in map(int, sys.argv[1:]):
    comp = ano * 100 + 12
    st_out = os.path.join(OUT, f"st_rio_{ano}.csv.gz")
    if not os.path.exists(st_out):
        with gzip.open(st_out, "wt", newline="", encoding="utf-8") as fo:
            w = csv.writer(fo); w.writerow(["ano"] + ST_COLS)
            for r in abrir("ST", ano):
                if str(r.get("CODUFMUN", "")).startswith("330455"):
                    w.writerow([ano] + [r.get(c, "") for c in ST_COLS])
    ep_out = os.path.join(OUT, f"ep_esf_rio_{ano}.csv.gz")
    if not os.path.exists(ep_out):
        with gzip.open(ep_out, "wt", newline="", encoding="utf-8") as fo:
            w = csv.writer(fo); w.writerow(["ano"] + EP_COLS)
            for r in abrir("EP", ano):
                if not str(r.get("CODUFMUN", "")).startswith("330455"): continue
                tipo = str(r.get("TIPO_EQP", "")).strip()
                if not (tipo in ESF_ATE_2019 if ano < 2020 else tipo == "70"): continue
                try: desat = int(str(r.get("DT_DESAT", "")).strip() or 0)
                except ValueError: desat = 0
                if not (desat == 900001 or desat > comp): continue
                w.writerow([ano] + [r.get(c, "") for c in EP_COLS])
    print("ok", ano, flush=True)
