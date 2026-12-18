"""Baixa do TabNet SINASC da Prefeitura do Rio: nascidos de maes residentes no Rio, bairro x (consultas | mes inicio pre-natal), por mes.
Uso: python 01_baixar_sinasc_tabnet.py ANO_INI ANO_FIM SEGUNDOS_MAX. Pula arquivos ja baixados."""
import os, sys, time, re, urllib.request, urllib.parse
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(B, "02. Dados SINASC (TabNet Rio)")
URL = "http://tabnet.rio.rj.gov.br/cgi-bin/tabnet?sinasc/definicoes/sinasc_apos2005.def"
a0, a1, smax = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); t0 = time.time()
def q(linha, coluna, arq, filtros):
    d = [("Linha", linha), ("Coluna", coluna), ("Incremento", "Nascimentos"), ("Arquivos", arq)] + filtros + [("formato", "prn"), ("mostre", "Mostra")]
    r = urllib.request.urlopen(urllib.request.Request(URL, urllib.parse.urlencode(d, encoding="latin1").encode()), timeout=120).read().decode("latin1")
    m = re.search(r"<PRE>(.*?)</PRE>", r, re.S | re.I); return (m.group(1) if m else r).strip()
# hierarquia AP/RA/bairro (uma vez)
f = os.path.join(O, "hierarquia_ap_ra_bairro.txt")
if not os.path.exists(f):
    open(f, "w", encoding="utf-8").write(q("AP_RA_Bairro_Res", "--Não-Ativa--", "dn19.dbf", [("SMunic_Residencia", "1")]))
for ano in range(a0, a1 + 1):
    arq = f"dn{ano % 100:02d}.dbf"
    for mes in range(1, 13):
        for nome, col in [("cons", "Cons_Pré-Natal"), ("inicio", "Mês_Início_Pré-Natal")]:
            f = os.path.join(O, f"{nome}_{ano}{mes:02d}.csv")
            if os.path.exists(f) and os.path.getsize(f) > 100: continue
            if time.time() - t0 > smax: print("parou por tempo em", ano, mes); sys.exit(0)
            open(f, "w", encoding="utf-8").write(q("Bairro_Residencia", col, arq, [("SMes", str(mes)), ("SMunic_Residencia", "1")]))
    print("ok", ano, flush=True)
