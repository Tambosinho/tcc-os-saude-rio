"""Unidades com ESF -> bairro (ViaCEP) -> codigo de bairro do TabNet; codigo -> AP (consulta bairro x AP de residencia)."""
import os, sys, json, re, unicodedata, urllib.request, urllib.parse, pandas as pd, glob
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DADOS = os.path.dirname(B)
sys.path.insert(0, os.path.join(DADOS, "04. CNES Profissionais (H1)", "01. Scripts")); from comum import APOIO
O = os.path.join(B, "03. Resultados"); S = os.path.join(B, "02. Dados SINASC (TabNet Rio)")
C = json.load(open(os.path.join(O, "viacep_cache.json")))
def n(s): return re.sub(r"[^A-Z ]", " ", unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().upper()).split()
URL = "http://tabnet.rio.rj.gov.br/cgi-bin/tabnet?sinasc/definicoes/sinasc_apos2005.def"
f = os.path.join(S, "bairro_x_ap.csv")
if not os.path.exists(f):
    out = []
    for arq in ["dn11.dbf", "dn16.dbf", "dn23.dbf"]:
        d = [("Linha", "Bairro_Residencia"), ("Coluna", "AP_Residencia"), ("Incremento", "Nascimentos"), ("Arquivos", arq), ("SMunic_Residencia", "1"), ("formato", "prn"), ("mostre", "Mostra")]
        r = urllib.request.urlopen(urllib.request.Request(URL, urllib.parse.urlencode(d, encoding="latin1").encode()), timeout=120).read().decode("latin1")
        out.append(re.search(r"<PRE>(.*?)</PRE>", r, re.S | re.I).group(1).strip())
    open(f, "w", encoding="utf-8").write("\n#####\n".join(out))
ap = {}
for bloco in open(f, encoding="utf-8").read().split("#####"):
    linhas = [l for l in bloco.strip().splitlines() if l]; cab = [x.strip('"').strip() for x in linhas[0].split(";")]
    for l in linhas[1:]:
        p = [x.strip('"') for x in l.split(";")]
        if not re.match(r"\d{3} ", p[0]): continue
        v = {cab[i]: int(p[i]) for i in range(1, len(p) - 1) if p[i].isdigit()}
        v = {k: x for k, x in v.items() if re.match(r"\d\.\d$", k)}
        if v: ap[p[0][:3]] = max(v, key=v.get)
codes = {}
for g in glob.glob(os.path.join(S, "cons_*.csv")):
    for x in re.findall(r'^"(\d{3}) ([^"]*)";', open(g, encoding="utf-8").read(), re.M): codes[x[0]] = x[1]
nome = {" ".join(n(v)): k for k, v in codes.items()}
manual = {"MARE": "157", "SAO CRISTOVAO": "010", "SANTA TERESA": "014", "RECREIO DOS BANDEIRANTES": "132", "PILARES": "071",
          "RICARDO DE ALBUQUERQUE": "109", "FREGUESIA JACAREPAGUA": "120", "FREGUESIA ILHA DO GOVERNADOR": "098"}
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); c = c[c.tem_esf.eq("True")]
u = c.sort_values("ano").groupby("CNES").agg(CEP=("COD_CEP", "last"), AP=("AP_fixa", "last")).reset_index()
u["bairro_viacep"] = u.CEP.map(lambda x: C.get(x, {}).get("bairro", ""))
k = u.bairro_viacep.map(lambda s: " ".join(n(s)))
u["bairro_cod"] = k.map(lambda s: manual.get(s, nome.get(s)))
u["bairro_tabnet"] = u.bairro_cod.map(codes); u["AP_bairro"] = u.bairro_cod.map(ap)
u["usa"] = u.bairro_cod.notna() & (u.AP == u.AP_bairro)
u.to_csv(os.path.join(O, "unidades_bairro.csv"), index=False, encoding="utf-8-sig")
pd.DataFrame([(k, v, ap.get(k)) for k, v in sorted(codes.items())], columns=["bairro_cod", "bairro", "AP"]).to_csv(os.path.join(O, "bairros_ap.csv"), index=False, encoding="utf-8-sig")
print("unidades", len(u), "| com bairro", u.bairro_cod.notna().sum(), "| AP da unidade = AP do bairro", u.usa.sum(), "| bairros com ESF", u[u.usa].bairro_cod.nunique(), "| codigos sem AP", [k for k in codes if k not in ap])
print("sem bairro:", u[u.bairro_cod.isna()].bairro_viacep.tolist())
print(u[u.bairro_cod.notna() & ~u.usa][["CNES", "AP", "bairro_viacep", "AP_bairro"]].to_string(index=False))
