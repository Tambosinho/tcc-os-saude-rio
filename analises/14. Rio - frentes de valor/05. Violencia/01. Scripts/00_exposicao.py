"""Exposicao a violencia por unidade ESF (sem desfechos). Une unidade (CEP->lat/lon) ao poligono CISP e calcula taxas ISP 2019-2022."""
import os, sys, numpy as np, pandas as pd, shapefile
from shapely.geometry import shape, Point
B=os.path.expanduser("~/mnt/TCC/03. Dados"); D=f"{B}/14. Rio - frentes de valor/05. Violencia"
sys.path.insert(0,f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
c=pd.read_csv(os.path.join(APOIO,"cnes_ap_ano.csv.gz"),dtype=str); REC=mapa_recadastro(); c["CNES_u"]=c.CNES.replace(REC); cesf=c[(c.tem_esf=="True")&c.AP_fixa.notna()]
cn=pd.read_csv(os.path.expanduser("~/mnt/Downloads/TCC_dados_AP/cnefe_cep_setor.csv"),dtype={"CEP":str}); cn["CEP"]=cn.CEP.str.zfill(8)
g8=cn.groupby("CEP").apply(lambda d: pd.Series(dict(lat=np.average(d.lat,weights=d.n),lon=np.average(d.lon,weights=d.n))))
cn["c5"]=cn.CEP.str[:5]; g5=cn.groupby("c5").apply(lambda d: pd.Series(dict(lat=np.average(d.lat,weights=d.n),lon=np.average(d.lon,weights=d.n))))
uc=cesf.sort_values("ano").drop_duplicates("CNES_u",keep="last")[["CNES_u","COD_CEP","AP_fixa"]].copy(); uc["CEP"]=uc.COD_CEP.fillna("").str.zfill(8)
uc=uc.join(g8,on="CEP"); uc["geo"]="cep8"; m5=uc.lat.isna(); uc.loc[m5,"geo"]="cep5"
uc.loc[m5,["lat","lon"]]=uc.loc[m5,"CEP"].str[:5].map(lambda k: g5.loc[k].values if k in g5.index else [np.nan,np.nan]).tolist()
sh=shapefile.Reader(f"{D}/00. Dados ISP/cisp_shp/CISP.shp"); P=[(r[0],shape(s.__geo_interface__)) for r,s in zip(sh.records(),sh.shapes())]
def cisp(la,lo):
    if np.isnan(la): return np.nan
    p=Point(lo,la)
    for k,g in P:
        if g.contains(p): return k
    return min(P,key=lambda kg: kg[1].distance(p))[0]  # ponto fora (borda/agua): CISP mais proxima
uc["CISP"]=[cisp(a,o) for a,o in zip(uc.lat,uc.lon)]
d=pd.read_csv(f"{D}/00. Dados ISP/BaseDPEvolucaoMensalCisp.csv",sep=";",encoding="latin-1"); d=d[d.munic.eq("Rio de Janeiro")&d.ano.between(2019,2022)]
p=pd.read_csv(f"{D}/00. Dados ISP/PopulacaoEvolucaoMensalCisp.csv",sep=";",decimal=",").rename(columns={"circ":"cisp"})
d=d.merge(p,on=["cisp","ano","mes"],how="left")
a=pd.read_csv if False else None
ar={r[0]:r[4] for r in sh.records()}
V=d.groupby("cisp").agg(lv=("letalidade_violenta","sum"),mdip=("hom_por_interv_policial","sum"),tent=("tentat_hom","sum"),pop=("pop_circ","mean"))
V["anos"]=4; V["tx_lv"]=1e5*V.lv/V.anos/V["pop"]; V["tx_mdip"]=1e5*V.mdip/V.anos/V["pop"]; V["lv_km2"]=V.lv/V.anos/V.index.map(ar)
uc=uc.join(V[["tx_lv","tx_mdip","lv_km2"]],on="CISP")
uc.drop(columns=["COD_CEP","CEP"]).to_csv(f"{D}/02. Resultados/V_exposicao_unidade.csv",index=False)
V.to_csv(f"{D}/02. Resultados/V_cisp_2019_2022.csv")
print("unidades",len(uc),"| geo",uc.geo.value_counts().to_dict(),"| sem coord",uc.lat.isna().sum(),"| CISPs distintas",uc.CISP.nunique())
print(uc.groupby("AP_fixa").agg(n=("CISP","size"),cisps=("CISP","nunique"),tx_lv=("tx_lv","median"),tx_mdip=("tx_mdip","median")).round(1))
print(V[["tx_lv","tx_mdip","lv_km2","pop"]].describe().round(1))
print("unidades por CISP:",uc.CISP.value_counts().describe().round(1).to_dict())
print("corr tx_lv x tx_mdip x lv_km2 (unidades):\n",uc[["tx_lv","tx_mdip","lv_km2"]].corr(method="spearman").round(2))
