"""10_PRE_REGISTRO_ARTEFATO_CADASTRO: igual ao 05, mas guarda TODAS as CBOs das unidades do painel nacional. Baixa (por partes, retomavel) tbCargaHorariaSus de BASE_DE_DADOS_CNES_AAAAMM.ZIP e guarda so vinculos ESF (225142, 223565).
Uso: python3 05_baixar_carga_esf.py AAAAMM [AAAAMM ...]   (orcamento de tempo ~150 s por chamada)"""
import struct,subprocess,zlib,sys,os,time,gzip,json,csv,io
T0=time.time(); BUD=125
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); OUT=f"{D}/07. tbCargaHoraria completa (teste 10)"; os.makedirs(OUT,exist_ok=True)
import pandas as _pd
UN=set(_pd.read_csv(f"{D}/05b. Painel nacional estendido/painel_unidade_mes.csv.gz",usecols=["CO_UNIDADE"],dtype=str).CO_UNIDADE.unique())
LS="/tmp/cnesls.txt"; C=24_000_000
ls=open(LS).read().splitlines()
def size(f):
    for l in ls:
        if l.strip().endswith(f): return int(l.split()[2])
def curl(U,a,b,t=45):
    return subprocess.run(["curl","-sS","--max-time",str(t),"-r",f"{a}-{b}",U],capture_output=True).stdout
for ym in sys.argv[1:]:
    if os.path.exists(f"{OUT}/full_{ym}.csv.gz"): print(ym,"ja feito"); continue
    W=f"/tmp/cn/f_{ym}"; os.makedirs(W,exist_ok=True)
    f=f"BASE_DE_DADOS_CNES_{ym}.ZIP"; S=size(f); U="ftp://ftp.datasus.gov.br/cnes/"+f
    if S is None: print(ym,"ausente"); continue
    if not os.path.exists(f"{W}/m.json") and time.time()-T0>BUD: print(ym,"sem tempo"); break
    if not os.path.exists(f"{W}/m.json"):
        e=-1
        for t in range(4):
            b=curl(U,S-200000,S-1,25); base=S-len(b); e=b.rfind(b"PK\x05\x06")
            if e>=0 and len(b)==200000: break
            time.sleep(3)
        if e<0: print(ym,"cd falhou",len(b)); continue
        n,cds,cdo=struct.unpack("<HII",b[e+10:e+20]); p=cdo-base; m=None
        for _ in range(n):
            meth,=struct.unpack("<H",b[p+10:p+12]); csz,usz,fl,el,cl=struct.unpack("<IIHHH",b[p+20:p+34]); off,=struct.unpack("<I",b[p+42:p+46])
            nm=b[p+46:p+46+fl].decode("latin1")
            if nm.lower().startswith("tbcargahorariasus"): m=dict(name=nm,csz=csz,off=off,meth=meth,C=6_000_000)
            p+=46+fl+el+cl
        if not m: print(ym,"sem tabela"); continue
        json.dump(m,open(f"{W}/m.json","w"))
    m=json.load(open(f"{W}/m.json")); C=m.get("C",24_000_000); OFF=m["off"]; END=OFF+m["csz"]+400; k=(END-OFF)//C+1
    from concurrent.futures import ThreadPoolExecutor
    def get(i):
        s=OFF+i*C; e=min(s+C-1,END); fn=f"{W}/p{i:03d}"
        if os.path.exists(fn) and os.path.getsize(fn)==e-s+1: return
        for t in range(4):
            if time.time()-T0>BUD: return
            d=curl(U,s,e,30)
            if len(d)==e-s+1: open(fn,"wb").write(d); return
    if time.time()-T0<BUD:
        with ThreadPoolExecutor(min(k,int(os.environ.get("NT","3")))) as ex: list(ex.map(get,range(k)))
    done=all(os.path.exists(f"{W}/p{i:03d}") for i in range(k))
    if not done: print(ym,"partes",sum(os.path.exists(f"{W}/p{i:03d}") for i in range(k)),"/",k); break
    if time.time()-T0>130: print(ym,"baixado; processa na proxima chamada"); break
    raw=b"".join(open(f"{W}/p{i:03d}","rb").read() for i in range(k))
    fl,el=struct.unpack("<HH",raw[26:30]); data=memoryview(raw)[30+fl+el:]
    dz=zlib.decompressobj(-15); buf=b""; hdr=None; rows=0; kept=[]
    for j in range(0,len(data),8_000_000):
        buf+=dz.decompress(data[j:j+8_000_000]); L=buf.split(b"\n"); buf=L.pop()
        for l in L:
            if hdr is None:
                hdr=[h.strip('"') for h in l.decode("latin1").strip().split(";")]
                ix=[hdr.index(c) if c in hdr else None for c in ["CO_UNIDADE","CO_PROFISSIONAL_SUS","CO_CBO","IND_VINCULACAO","NU_CNPJ_DETALHAMENTO_VINCULO"]]
                continue
            rows+=1
            v=[x.strip('"') for x in l.decode("latin1").rstrip("\r").split(";")]
            if v[ix[0]] in UN: kept.append(v[ix[0]]+";"+v[ix[1]]+";"+v[ix[2]])
    with gzip.open(f"{OUT}/full_{ym}.csv.gz","wt") as g: g.write("CO_UNIDADE;CO_PROFISSIONAL_SUS;CO_CBO\n"+"\n".join(kept)+"\n")
    for i in range(k): os.remove(f"{W}/p{i:03d}")
    print(ym,"ok linhas",rows,"esf",len(kept),"eof",dz.eof,"cnpj_col",ix[4] is not None,round(time.time()-T0))
