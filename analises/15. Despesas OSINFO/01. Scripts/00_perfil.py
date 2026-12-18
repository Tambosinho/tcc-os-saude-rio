"""Perfil estrutural das exportacoes OSINFO (sem desfechos por mes, sem nomes): tipos de documento, rotulos de folha, instituicoes, contratos e cobertura de referencias."""
import pandas as pd,glob,time,collections
t=time.time(); tipos=collections.Counter(); folha=collections.Counter(); inst=collections.defaultdict(set); ctr=collections.Counter(); n=0
cols=["Instituição Parceira","Sigla","Contrato","Tipo Documento","Razão/Nome","Referência"]
for f in sorted(glob.glob("despesas_*.csv")):
    for ch in pd.read_csv(f,usecols=cols,dtype=str,chunksize=2_000_000,keep_default_na=False):
        n+=len(ch); tipos.update(ch["Tipo Documento"])
        fo=ch[ch["Tipo Documento"].str.contains("Folha",case=False)]; folha.update(fo["Razão/Nome"].str.upper().str.slice(0,40))
        for (s,r) in ch[["Sigla","Referência"]].drop_duplicates().itertuples(index=False): inst[s].add(r)
        ctr.update(zip(ch.Sigla,ch.Contrato))
print("linhas",n,"tempo",round(time.time()-t),"s")
print("\nTIPOS DE DOCUMENTO:"); [print(f"  {k}: {v}") for k,v in tipos.most_common()]
print("\nROTULOS EM 'Folha' (Razao/Nome, 40 car., top 40):"); [print(f"  {k}: {v}") for k,v in folha.most_common(40)]
def ym(r): m,y=r.split("/"); return int(y)*100+int(m)
print("\nINSTITUICOES: referencia min-max, n meses")
for s,v in sorted(inst.items()):
    v=[ym(x) for x in v if "/" in x]; print(f"  {s}: {min(v)}-{max(v)} ({len(v)})")
print("\nCONTRATOS por sigla (top 120):"); [print(f"  {k[0]} {k[1]}: {v}") for k,v in sorted(ctr.items())]
