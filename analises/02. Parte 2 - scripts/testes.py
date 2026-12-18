"""Testes do Bloco 3: painel AP-ano, efeitos fixos de AP e ano, EP agrupado por AP,
p-valor por wild cluster bootstrap restrito (WCR) com pesos de Webb (9.999 repetições)."""
import pandas as pd, numpy as np
rng=np.random.default_rng(20261117)
d=pd.read_csv('painel_full.csv',dtype={'AP':str})
ic=pd.read_csv('icsap_ap_ano.csv',dtype={'AP':str})
d=d.merge(ic,on=['ano','AP'],how='left')
d['icsap_tx']=d.icsap/d.pop_estimada*1e4; d['icsap_pct']=100*d.icsap/d.intern
d['cob']=d.cob_raw.clip(upper=100)
ent={'2.1':2009,'2.2':2009,'3.1':2009,'3.3':2009,'5.3':2009,'1.0':2010,'3.2':2010,'4.0':2010,'5.1':2011,'5.2':2011}
tro={'1.0':[2011,2013,2019,2022],'2.1':[2020,2021],'2.2':[2011,2015,2021],'3.1':[2020,2021],'3.2':[2021],'3.3':[2021],'4.0':[2011,2019,2020,2022],'5.1':[2019,2020,2021],'5.2':[2019,2020,2021],'5.3':[2020,2021]}
# 2020 nas APs 5.1 e 5.2: gestão pelos contratos da RioSaúde (061/2019 e 062/2019), não pelo IPCEP (atualização de 19/11/2026)
# 2020 nas APs 2.1 e 3.1: gestão pela RioSaúde (contratos 013/2020 e 017/2020) após a resilição dos CG da Viva Rio com efeitos em 20/02/2020;
# em dez/2020, 100% (2.1) e 88% (3.1) dos médicos e enfermeiros da ESF com vínculo empregatício no CNES (atualização de 20/11/2026). 25 trocas.
curto={('4.0',2019),('4.0',2020),('4.0',2021),('5.1',2019),('5.2',2019),('5.3',2020)}
d['entrada']=(d.ano>=d.AP.map(ent)).astype(float)
d['troca']=d.apply(lambda r: float(r.ano in tro[r.AP] or (r.ano-1) in tro[r.AP]),axis=1)
d['curto']=d.apply(lambda r: float((r.AP,r.ano) in curto),axis=1)
d=d.sort_values(['AP','ano'])
d['prod_l1']=d.groupby('AP').proced_por_hab.shift(1)
d['cob_l1']=d.groupby('AP').cob.shift(1)/10   # por 10 p.p.
d.to_csv('painel_testes.csv',index=False)
W=np.array([-np.sqrt(1.5),-1,-np.sqrt(.5),np.sqrt(.5),1,np.sqrt(1.5)])
def design(s,x,trend=False):
    X=pd.get_dummies(s.AP,prefix='a',drop_first=True,dtype=float).join(pd.get_dummies(s.ano,prefix='t',drop_first=True,dtype=float))
    if trend:
        for a in s.AP.unique()[1:]: X['tr_'+a]=(s.AP==a)*(s.ano-2015)
    X.insert(0,'c',1.0); X.insert(1,'x',s[x].values); return X.values.astype(float)
def crve(X,e,g):
    XtXi=np.linalg.pinv(X.T@X); G=np.unique(g); M=np.zeros((X.shape[1],)*2)
    for k in G:
        sc=X[g==k].T@e[g==k]; M+=np.outer(sc,sc)
    n,kk=X.shape; c=len(G)/(len(G)-1)*(n-1)/(n-kk)
    return XtXi@M@XtXi*c
def fit(y,x,s,trend=False,B=9999):
    s=s.dropna(subset=[y,x]); X=design(s,x,trend); Y=s[y].values; g=s.AP.values
    b=np.linalg.lstsq(X,Y,rcond=None)[0]; e=Y-X@b; se=np.sqrt(crve(X,e,g)[1,1]); t=b[1]/se
    Xr=np.delete(X,1,axis=1); br=np.linalg.lstsq(Xr,Y,rcond=None)[0]; er=Y-Xr@br; yr=Xr@br
    G=np.unique(g); idx=np.searchsorted(G,g); XtXi=np.linalg.pinv(X.T@X)
    ts=np.empty(B)
    for i in range(B):
        w=rng.choice(W,len(G)); ys=yr+er*w[idx]; bs=XtXi@(X.T@ys); es=ys-X@bs
        ts[i]=bs[1]/np.sqrt(crve(X,es,g)[1,1])
    p=(np.abs(ts)>=abs(t)).mean()
    return dict(coef=b[1],se=se,p=p,n=len(s))
outs=[('pct_pn_7mais','Pré-natal 7+ (%)'),('tmi_por_mil_nv','Mortalidade infantil (‰)'),('tm_posneonatal_por_mil_nv','Mortalidade pós-neonatal (‰)'),
('tx_sifilis_congenita_mil_nv','Sífilis congênita (‰ NV)'),('tx_incid_tb_pulmonar_100mil','TB pulmonar (/100 mil)'),('tx_mort_prematura_dcnt_100mil','Mort. prematura DCNT (/100 mil)'),
('pct_baixo_peso','Baixo peso (%)'),('icsap_tx','ICSAP (/10 mil hab.)'),('icsap_pct','ICSAP (% das internações)')]
des=[('A. Entrada','entrada',2006,2016),('B. Troca (t e t+1)','troca',2010,2024),('B2. Contrato curto','curto',2010,2024),('C. Produção t−1','prod_l1',2011,2024),('D. Cobertura t−1 (+10 p.p.)','cob_l1',2008,2025)]
res=[]
for dn,x,a0,a1 in des:
    for y,yn in outs:
        s=d[(d.ano>=a0)&(d.ano<=a1)]
        if y.startswith('icsap'): s=s[s.ano>=2008]
        r=fit(y,x,s); r.update(desenho=dn,indicador=yn); res.append(r)
        print(f"{dn:28s} {yn:34s} {r['coef']:8.3f} ({r['se']:.3f}) p={r['p']:.3f} n={r['n']}",flush=True)
pd.DataFrame(res).to_csv('resultados_testes.csv',index=False)
