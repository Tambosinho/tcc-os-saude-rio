"""00_PROTOCOLO_FASE2_itens22_23.md: baixa so membros do BASE_DE_DADOS_CNES_AAAAMM.ZIP (leitura parcial do ZIP) e grava filtrado ao Rio.
Descarta na leitura: nomes, registro em conselho, UF do conselho, usuario operador. Uso: python 03_baixar_cnes_base.py AAAAMM AAAAMM membro1,membro2 [segundos]"""
import subprocess, struct, sys, zlib, os, time, io
import pandas as pd
DEST = os.path.expanduser("~/mnt/TCC/03. Dados/18. Revisao 5.0 - Fase 2/03. CNES BASE Rio (sem identificacao direta)")
DROP = {"NO_USUARIO", "CO_USUARIO", "NU_REGISTRO", "SG_UF_CRM", "CO_CONSELHO_CLASSE", "NO_PROFISSIONAL", "CO_CPF", "CO_CNS", "NU_CPF", "NU_CNS"}
def meses(a, b):
    y, m = divmod(int(a), 100); Y, M = divmod(int(b), 100)
    while (y, m) <= (Y, M):
        yield f"{y}{m:02d}"; m += 1
        if m > 12: y, m = y + 1, 1
def rng(url, a, b, tries=10):
    for i in range(tries):
        r = subprocess.run(["curl", "-s", "--max-time", "150", "-r", f"{a}-{b}", url], capture_output=True)
        if r.returncode == 0 and len(r.stdout) == b - a + 1: return r.stdout
        time.sleep(1.5)
    raise RuntimeError(f"falha range {a}-{b}")
def membros(url):
    S = int([l.split()[1] for l in subprocess.run(["curl", "-s", "--max-time", "30", "-I", url], capture_output=True, text=True).stdout.splitlines() if l.lower().startswith("content-length")][0])
    t = rng(url, S - 400000, S - 1); base = S - 400000
    i = t.rfind(b"PK\x05\x06"); _, _, _, _, n, cs, co, _ = struct.unpack("<IHHHHIIH", t[i:i + 22])
    cd = t[co - base:co - base + cs] if co >= base else rng(url, co, co + cs - 1); p = 0; M = {}
    while cd[p:p + 4] == b"PK\x01\x02":
        csz, = struct.unpack("<I", cd[p + 20:p + 24]); fl, el, cl = struct.unpack("<HHH", cd[p + 28:p + 34]); off, = struct.unpack("<I", cd[p + 42:p + 46])
        M[cd[p + 46:p + 46 + fl].decode("latin1")] = (csz, off); p += 46 + fl + el + cl
    return M
if __name__ == "__main__":
    a, b, mem = sys.argv[1], sys.argv[2], sys.argv[3].split(","); lim = time.time() + (int(sys.argv[4]) if len(sys.argv) > 4 else 150)
    os.makedirs(DEST, exist_ok=True)
    for ym in meses(a, b):
        falta = [m for m in mem if not os.path.exists(f"{DEST}/{m}_{ym}.csv.gz")]
        if not falta: continue
        if time.time() > lim: print("pausa antes de", ym); break
        url = f"ftp://ftp.datasus.gov.br/cnes/BASE_DE_DADOS_CNES_{ym}.ZIP"
        try:
            M = membros(url)
            for mb in falta:
                csz, off = M[f"{mb}{ym}.csv"]
                h = rng(url, off, off + 29); fl, el = struct.unpack("<HH", h[26:30]); st = off + 30 + fl + el
                raw = zlib.decompressobj(-15).decompress(rng(url, st, st + csz - 1))
                d = pd.read_csv(io.BytesIO(raw), sep=";", dtype=str, keep_default_na=False, encoding="latin1")
                d = d[[c for c in d.columns if c not in DROP and not c.startswith("NO_")]]
                if "CO_MUNICIPIO" in d.columns: d = d[d.CO_MUNICIPIO == "330455"]
                else: d = d[d.CO_UNIDADE.str.startswith("330455")]
                d.to_csv(f"{DEST}/{mb}_{ym}.csv.gz.part", index=False, compression="gzip")
                os.replace(f"{DEST}/{mb}_{ym}.csv.gz.part", f"{DEST}/{mb}_{ym}.csv.gz")
                print("ok", ym, mb, len(d), round(csz / 1e6, 1), flush=True)
        except Exception as e:
            print("erro", ym, str(e)[:120], flush=True)
