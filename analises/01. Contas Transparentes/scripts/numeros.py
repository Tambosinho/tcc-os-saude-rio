exec(open('analise.py').read().split("rows=[]")[0])
import collections
G={'SPDM':'SPDM','Viva Rio':'Viva Rio','IABAS':'IABAS','Gnosis':'Gnosis','IGEDES':'IGEDES','RioSaúde':'RioSaúde','FIOTEC':'Outras','Fibra':'Outras','CEP Salles':'Outras','IPCEP':'Outras'}
nom=collections.defaultdict(lambda:[0.0]*14)
for i,v in d.items():
    for j in range(14): nom[G[META[i][1]]][j]+=v[j]/1e3   # R$ mi nominais
T=sum(sum(v) for v in nom.values())
print('Total nominal 2012-2025 R$ bi', round(T/1e3,2))
for k,v in sorted(nom.items(),key=lambda x:-sum(x[1])): print(k, round(sum(v)/1e3,2), f"{100*sum(v)/T:.1f}%")
for k in ['FIOTEC','Fibra','CEP Salles','IPCEP']:
    print('  ',k, round(sum(sum(v) for i,v in d.items() if META[i][1]==k)/1e3,2))
real={k:[v[j]*f[Y[j]] for j in range(14)] for k,v in nom.items()}
tot=[sum(real[k][j] for k in real) for j in range(14)]
print('real total (R$ bi 2025):', {Y[j]:round(tot[j]/1e3,2) for j in range(14)})
for y in (2012,2016,2017,2019,2020,2021,2024,2025):
    j=Y.index(y); print(y, {k:f"{100*real[k][j]/tot[j]:.0f}%" for k in real if real[k][j]>0})
rows=[[y,k,round(real[k][j],1)] for j,y in enumerate(Y) for k in ['SPDM','Viva Rio','IABAS','Gnosis','IGEDES','Outras','RioSaúde']]
json.dump(rows,open('rows_v2.json','w'))
# old 5-OS real 2012-2024 for comparison
o5=[sum(d[i][j] for i in oldids)/1e3*f[Y[j]] for j in range(14)]
print('5OS antigo real', {Y[j]:round(o5[j]/1e3,2) for j in range(14)})
print('crise var: real total 2016->2020', round(100*(tot[Y.index(2020)]/tot[Y.index(2016)]-1),1), '2016->2019',round(100*(tot[Y.index(2019)]/tot[Y.index(2016)]-1),1),'2017->2020',round(100*(tot[Y.index(2020)]/tot[Y.index(2017)]-1),1), '2020->2025', round(100*(tot[-1]/tot[Y.index(2020)]-1),1),'2012->2016',round(100*(tot[4]/tot[0]-1),1))
