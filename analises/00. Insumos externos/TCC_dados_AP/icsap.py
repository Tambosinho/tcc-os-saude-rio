# ICSAP por AP de residência (Portaria SAS/MS 221/2008), SIH/RD, residentes no Rio
import pandas as pd, glob, re
def rng(a,b):  # 3-char CID ranges like A15-A19
    L=a[0]; return [f'{L}{i:02d}' for i in range(int(a[1:]),int(b[1:])+1)]
G={1:rng('A33','A37')+['A95','B16','B05','B06','B26','A19','A18','A17','A15','A16','A51','A52','A53','B50','B51','B52','B53','B54','B77','I00','I01','I02','G000'],
2:['E86']+rng('A00','A09'),3:['D50'],4:rng('E40','E46')+rng('E50','E64'),5:['H66','J00','J01','J02','J03','J06','J31'],
6:['J13','J14','J153','J154','J158','J159','J181'],7:['J45','J46'],8:['J20','J21','J40','J41','J42','J43','J44','J47'],
9:['I10','I11'],10:['I20'],11:['I50','J81'],12:rng('I63','I67')+['I69','G45','G46'],13:rng('E10','E14'),14:['G40','G41'],
15:['N10','N11','N12','N30','N34','N390'],16:['A46','L01','L02','L03','L04','L08'],17:['N70','N71','N72','N73','N75','N76'],
18:['K25','K26','K27','K28','K920','K921','K922'],19:['O23','A50','P350']}
cod=sorted(((c,g) for g,cs in G.items() for c in cs),key=lambda t:-len(t[0]))
def grupo(d):
    d=str(d)[:4]
    for c,g in cod:
        if d.startswith(c): return g
    return 0
m8=pd.read_csv('mapa_cep8_ap_cnefe.csv',dtype={'CEP':str}).set_index('CEP').AP.astype(str)
m5=pd.read_csv('mapa_cep5_ap_cnefe.csv',dtype={'CEP':str}).set_index('CEP').AP.astype(str)
out=[]
for f in sorted(glob.glob('sih_rio_resid/rd_*.csv.gz')):
    r=pd.read_csv(f,dtype=str); r=r[r.IDENT=='1']
    r['cep']=r.CEP.str.zfill(8); r['AP']=r.cep.map(m8); r.loc[r.AP.isna(),'AP']=r.cep.str[:5].map(m5)
    r['g']=r.DIAG_PRINC.map(grupo); r['ano']=r.ANO_CMPT.astype(int)
    out.append(r.groupby(['ano','AP'],dropna=False).agg(intern=('g','size'),icsap=('g',lambda s:(s>0).sum())).reset_index())
t=pd.concat(out).fillna({'AP':'sem AP'}).groupby(['ano','AP'],as_index=False).sum()
t.to_csv('icsap_ap_ano.csv',index=False)
p=t.pivot_table(index='ano',columns='AP',values='icsap',aggfunc='sum'); print(p.to_string())
s=t.groupby('ano')[['intern','icsap']].sum(); s['pct']=(100*s.icsap/s.intern).round(1)
s['semAP']=t[t.AP=='sem AP'].set_index('ano').icsap; print(s.to_string())
