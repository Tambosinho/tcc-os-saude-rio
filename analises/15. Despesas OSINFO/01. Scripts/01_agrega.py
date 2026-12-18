"""00_PROTOCOLO_RESCISOES_OSINFO.md (md5 b8adb998...): agrega rescisoes e FGTS por contrato x mes. Hashes ficam so em /tmp (nao exportados)."""
import pandas as pd,glob,time,hashlib,os,pickle,re,collections
t=time.time(); SALT=os.urandom(16)
cols=["Sigla","Contrato","Unidade","Tipo Documento","Razão/Nome","Valor Pago","Referência"]
FORA=re.compile(r"UPA|HOSPITAL|MATERNIDADE|\bCER\b|COORDENA",re.I)
RES=collections.defaultdict(lambda:[0,set(),0.0]); FG=collections.defaultdict(float); MES=collections.defaultdict(set); NFORA=collections.Counter()
def ym(r):
    try: m,y=r.split("/"); return int(y)*100+int(m)
    except Exception: return None
for f in sorted(glob.glob("despesas_*.csv")):
    for ch in pd.read_csv(f,usecols=cols,dtype=str,chunksize=2_000_000,keep_default_na=False):
        fora=ch.Unidade.str.contains(FORA)
        NFORA.update(ch.loc[fora&ch["Tipo Documento"].eq("Rescisão de Contrato de Trabalho"),"Sigla"])
        ch=ch[~fora]; ch["ym"]=ch["Referência"].map(ym)
        for k in ch[["Sigla","Contrato","ym"]].drop_duplicates().itertuples(index=False): MES[(k[0],k[1])].add(k[2])
        r=ch[ch["Tipo Documento"].eq("Rescisão de Contrato de Trabalho")]
        v=pd.to_numeric(r["Valor Pago"],errors="coerce").fillna(0)
        for (s,c,m,nm,val) in zip(r.Sigla,r.Contrato,r.ym,r["Razão/Nome"],v):
            a=RES[(s,c,m)]; a[0]+=1; a[1].add(hashlib.sha256(SALT+nm.strip().upper().encode()).hexdigest()[:16]); a[2]+=val
        g=ch[ch["Tipo Documento"].eq("Fundo de Garantia")]
        for (s,c,m),val in g.assign(v=pd.to_numeric(g["Valor Pago"],errors="coerce").fillna(0)).groupby(["Sigla","Contrato","ym"]).v.sum().items(): FG[(s,c,m)]+=val
pickle.dump(dict(RES={k:(v[0],v[1],v[2]) for k,v in RES.items()},FG=dict(FG),MES=dict(MES)),open("/tmp/cn/osinfo_agg.pkl","wb"))
print("ok",round(time.time()-t),"s | celulas rescisao",len(RES),"| rescisoes fora do escopo (UPA/hosp etc) por sigla:",dict(NFORA))
