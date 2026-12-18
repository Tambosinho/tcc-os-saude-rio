"""08 extensao (raizes novas, mesmo procedimento). 06_PRE_REGISTRO_NATUREZA_EMPREGADOR.md: consulta natureza juridica (Receita, via BrasilAPI; reserva minhareceita.org) das raizes nos blocos>=3. Retomavel."""
import pandas as pd, json, os, time, subprocess, datetime
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); OUT=f"{D}/03. Resultados/NJ_natureza_raizes_ext.csv"
def dv(n):
    def d(s,w): r=sum(int(a)*b for a,b in zip(s,w))%11; return "0" if r<2 else str(11-r)
    b=n+"0001"; d1=d(b,[5,4,3,2,9,8,7,6,5,4,3,2]); return b+d1+d(b+d1,[6,5,4,3,2,9,8,7,6,5,4,3,2])
E=pd.read_csv(f"{D}/05b. Painel nacional estendido/eventos_blocos.csv",dtype={"CO_UNIDADE":str,"mun":str,"A":str,"B":str}); E=E[(E.mun!="330455")&(E.tam_bloco>=3)]
raizes=sorted((set(E.A)|set(E.B))-{"PROPRIO"})
feito=pd.read_csv(OUT,dtype=str) if os.path.exists(OUT) else pd.DataFrame(columns=["raiz"])
rows=feito.to_dict("records"); ok={r["raiz"] for r in rows if r.get("codigo")}
T0=time.time()
for r in raizes:
    if r in ok or time.time()-T0>150: continue
    c=dv(r.zfill(8)); res=None
    for url,fonte in [(f"https://brasilapi.com.br/api/cnpj/v1/{c}","BrasilAPI"),(f"https://minhareceita.org/{c}","minhareceita")]:
        try:
            o=subprocess.run(["curl","-s","--max-time","15",url],capture_output=True,text=True).stdout; j=json.loads(o)
            if j.get("codigo_natureza_juridica"): res=dict(raiz=r,cnpj_matriz=c,razao_social=j.get("razao_social"),codigo=str(j.get("codigo_natureza_juridica")),natureza=j.get("natureza_juridica"),uf=j.get("uf"),fonte=fonte,data=str(datetime.date.today())); break
        except Exception: pass
        time.sleep(0.4)
    rows=[x for x in rows if x["raiz"]!=r]+[res or dict(raiz=r,cnpj_matriz=c,codigo="",fonte="falhou",data=str(datetime.date.today()))]
    time.sleep(0.35)
pd.DataFrame(rows).to_csv(OUT,index=False,encoding="utf-8-sig")
d=pd.DataFrame(rows); print("consultadas",len(d),"com codigo",(d.codigo.fillna("")!="").sum(),"de",len(raizes),round(time.time()-T0))
