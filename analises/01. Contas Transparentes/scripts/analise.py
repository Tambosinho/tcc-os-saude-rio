import csv, collections, json
from meta import META
s=open('despesas_contratos_mil.txt').read().strip()
d0={int(k):list(map(int,v.split(','))) for k,v in (x.split(':') for x in s.split(';'))}
d={k:v for k,v in d0.items() if k!=220}  # 023/2020 da RioSaúde: 94% em hospitais, excluído
Y=list(range(2012,2026))
f={2012:2.0856,2013:1.9637,2014:1.8468,2015:1.6939,2016:1.5577,2017:1.5058,2018:1.4526,2019:1.4003,2020:1.3568,2021:1.2528,2022:1.1464,2023:1.0960,2024:1.0502,2025:1.0}
ab={int(r['ano']):float(r['ab_liq_real2025']) for r in csv.DictReader(open('../serie.csv'))}
sa={int(r['ano']):float(r['saude_liq_real2025']) for r in csv.DictReader(open('../serie.csv'))}
old={'SPDM':[338,321,252,259,99,120,103,11],'Viva Rio':[236,251,249,108,106,40,39,38],'Gnosis':[257,240,206,112],'IGEDES':[265,161],'IABAS':[31,113,33,114,28,115]}
oldids={i for v in old.values() for i in v}
rows=[]
print('ano | 5OS_antigo | total_OS_APS | RioSaude | total+RS | AB301_nom | razao(total+RS)/AB | saude_nom')
for j,y in enumerate(Y):
    o5=sum(d[i][j] for i in oldids)/1e3
    os_=sum(v[j] for i,v in d.items() if META[i][1]!='RioSaúde')/1e3
    rs=sum(v[j] for i,v in d.items() if META[i][1]=='RioSaúde')/1e3
    abn=ab[y]/f[y]/1e6; san=sa[y]/f[y]/1e6
    rows.append(dict(ano=y,cinco_os_antigo=round(o5,1),todas_os=round(os_,1),riosaude=round(rs,1),total=round(os_+rs,1),ab301=round(abn,1),saude=round(san,1)))
    print(y,round(o5,1),round(os_,1),round(rs,1),round(os_+rs,1),round(abn,1),f"{(os_+rs)/abn:.2f}",round(san,1),f"{(os_+rs)/san:.2f}")
json.dump(rows,open('comparacao_ab.json','w'),indent=0)
out={}
for x in open('out_mil.txt').read().strip().split(';'):
    i,v=x.split(':'); out[int(i)]={2000+int(a):int(b) for a,b in (p.split('~') for p in v.split(',') if p)}
print('\nano | total | em unidades fora da APS (UPA/CAPS/policl./hosp.) | % | total APS-only | AB301 | APSonly/AB')
for j,y in enumerate(Y):
    tot=sum(v[j] for v in d.values())/1e3
    o=sum(out.get(i,{}).get(y,0) for i in d)/1e3
    abn=ab[y]/f[y]/1e6
    rows[j]['fora_aps']=round(o,1); rows[j]['total_aps']=round(tot-o,1)
    print(y,round(tot,1),round(o,1),f"{100*o/tot:.1f}%",round(tot-o,1),round(abn,1),f"{(tot-o)/abn:.2f}")
json.dump(rows,open('comparacao_ab.json','w'),indent=0)
