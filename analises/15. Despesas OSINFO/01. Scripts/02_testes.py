"""00_PROTOCOLO_RESCISOES_OSINFO.md: Q1, Q2, Q3."""
import pickle,numpy as np,pandas as pd,os,sys
B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/15. Despesas OSINFO/02. Resultados"
A=pickle.load(open("/tmp/cn/osinfo_agg.pkl","rb")); RES,FG,MES=A["RES"],A["FG"],A["MES"]
IPCA={2013:1.9637,2014:1.8468,2015:1.6939,2016:1.5577,2017:1.5059,2018:1.4526,2019:1.4003,2020:1.3568,2021:1.2528,2022:1.1464,2023:1.096,2024:1.0502,2025:1.0,2026:1.0}
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
Q1=[("5.1/2019",201907,"iabas","014/2015"),("5.2/2019",201907,"iabas","007/2015-52"),("4.0/2019",201908,"iabas","016/2015"),("1.0/2019",201911,"spdm","021/2013"),
("2.1/2020",202003,"viva","019/2014"),("3.1/2020",202003,"viva","030/2014"),("4.0/2020",202008,"fas","002/2020"),("5.3/2020",202010,"spdm","020/2014"),("2.2/2021",202103,"instituto_gnosis","007/2015"),
("2.1/2021",202104,"riosaude","013/2020"),("3.1/2021",202104,"riosaude","017/2020"),("3.3/2021",202105,"riosaude","016/2020"),("5.2/2021",202105,"riosaude","061/2019"),("5.1/2021",202108,"riosaude","062/2019"),
("5.3/2021",202108,"fas","007/2020"),("3.2/2021",202109,"spdm","025/2015"),("4.0/2022",202205,"instituto_gnosis","008/2020"),("1.0/2022",202206,"ideias","025/2019")]
EXTRA=[("3.3/2020 (resilicao)",202002,"viva","146/2014")]
Q2=[("C1 5.1/2020 (RioSaude ja empregadora)",202001,"riosaude","062/2019"),("C2 4.0 jan/2020 (CEP28->CEPP, mesmo CNPJ)",202001,"fas","011/2019")]
ALL=Q1+EXTRA+Q2; ev_by_c={}
for n,m0,s,c in ALL: ev_by_c.setdefault((s,c),[]).append(seq(m0))
def calc(n,m0,s,c):
    meses=sorted(seq(x) for x in MES.get((s,c),set()) if x)
    if not meses: return dict(evento=n,sigla=s,contrato=c,dado=False)
    S0=seq(m0); win=range(S0-2,S0+3); ini,fim=meses[0],meses[-1]
    excl=set(range(ini-2,ini+3))|set(range(fim-2,fim+3))
    for e in ev_by_c[(s,c)]: excl|=set(range(e-2,e+3))
    base=[x for x in range(ini,fim+1) if x not in excl]
    get=lambda x: RES.get((s,c,ym_(x)),(0,set(),0.0))
    wn=sum(get(x)[0] for x in win); wp=set().union(*[get(x)[1] for x in win]); wv=sum(get(x)[2]*IPCA[ym_(x)//100] for x in win)
    bn=np.mean([get(x)[0] for x in base]) if len(base)>=6 else np.nan
    bpre=[x for x in base if x<S0-2]; bnpre=np.mean([get(x)[0] for x in bpre]) if len(bpre)>=6 else np.nan
    rc=(wn/(5*bn) if bn>0 else (np.inf if wn>0 else np.nan)) if bn==bn else np.nan
    rcpre=(wn/(5*bnpre) if bnpre>0 else (np.inf if wn>0 else np.nan)) if bnpre==bnpre else np.nan
    fgw=sum(FG.get((s,c,ym_(x)),0)*IPCA[ym_(x)//100] for x in win); fgb=np.mean([FG.get((s,c,ym_(x)),0)*IPCA[ym_(x)//100] for x in base]) if len(base)>=6 else np.nan
    serie={ym_(x):get(x)[0] for x in range(S0-6,S0+7)}
    return dict(evento=n,sigla=s,contrato=c,dado=True,meses_contrato=f"{ym_(ini)}-{ym_(fim)}",n_base=len(base),docs_janela=wn,pessoas_janela=len(wp),base_media_mes=round(bn,2) if bn==bn else np.nan,RC=round(rc,1) if rc==rc else np.nan,RC_base_pre=round(rcpre,1) if rcpre==rcpre else np.nan,
                valor_janela_R2025=round(wv),valor_por_pessoa=round(wv/len(wp)) if wp else np.nan,FGTS_excesso_R2025=round(fgw-5*fgb) if fgb==fgb else np.nan,serie=serie)
R=pd.DataFrame([calc(*e) for e in ALL]); pd.set_option("display.width",260); pd.set_option("display.max_columns",30)
show=R.drop(columns=["serie"]); print(show.to_string(index=False))
q1=R[R.evento.isin([e[0] for e in Q1])&R.dado]; ok=(q1.RC>=5)&(q1.pessoas_janela>=30); print(f"\nQ1: {ok.sum()} de {len(q1)} trocas com dado cumprem RC>=5 e >=30 pessoas ({100*ok.mean():.0f}%) -> REGRA R-Q1:", "SUPORTADA" if ok.mean()>=.8 else "NAO SUPORTADA")
q2=R[R.evento.str.startswith("C")]; ok2=(q2.RC<2)&(q2.pessoas_janela<30); ref=(q2.RC>=5).any()
print("Q2:", "SUPORTADA" if ok2.all() else ("REFUTADA (controle com RC>=5)" if ref else "NAO SUPORTADA"), q2[["evento","docs_janela","pessoas_janela","RC"]].to_dict("records"))
print(f"\nQ3: valor pago em rescisoes nas janelas de Q1: R$ {q1.valor_janela_R2025.sum()/1e6:.1f} mi de 2025; pessoas {q1.pessoas_janela.sum()}; por pessoa R$ {q1.valor_janela_R2025.sum()/max(q1.pessoas_janela.sum(),1):,.0f}; excesso FGTS (soma) R$ {q1.FGTS_excesso_R2025.sum()/1e6:.1f} mi")
show.to_csv(f"{OUT}/OS_resultados_por_evento.csv",index=False,encoding="utf-8-sig")
pd.DataFrame([dict(evento=r.evento,**{str(k):v for k,v in r.serie.items()}) for r in R.itertuples() if isinstance(r.serie,dict)]).to_csv(f"{OUT}/OS_serie_docs_rescisao_m-6_m+6.csv",index=False,encoding="utf-8-sig")
