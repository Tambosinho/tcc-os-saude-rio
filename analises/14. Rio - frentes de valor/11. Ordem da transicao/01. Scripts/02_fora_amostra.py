"""01_PROTOCOLO_ORDEM_FORA_DA_AMOSTRA.md (md5 c80f3428...): P1 e P2."""
import os,pickle,pandas as pd
seq=lambda ym:(ym//100)*12+ym%100-1; ym_=lambda s:(s//12)*100+s%12+1
P=pickle.load(open("/tmp/cn/cs_tb.pkl","rb")); RES=pickle.load(open("/tmp/cn/osinfo_agg.pkl","rb"))["RES"]
out=[]
for tr,m0,s,c,prev in [("3.2/2021",202109,"spdm","025/2015","L<=0"),("1.0/2022",202206,"ideias","025/2019","L>=1")]:
    ap=tr.split("/")[0]; S=seq(m0); d0=P[S-1]; d0=d0[d0.AP==ap]; old=d0.emp.mode().iat[0]; ids=set(d0.p); A=None; sh={}
    for k in range(-1,7):
        d=P[S+k]; d=d[d.p.isin(ids)&(d.AP==ap)]; sh[k]=round(100*(d.emp==old).mean())
        if A is None and sh[k]<50: A=k
    val={k:round(RES.get((s,c,ym_(S+k)),(0,set(),0.0))[2]/1e6,2) for k in range(-3,7)}; Rk=max(val,key=val.get); L=Rk-A
    ok=(L<=0) if prev=="L<=0" else (L>=1)
    print(f"{tr}: empregador antigo {old} | % com antigo por k {sh} | A={A}")
    print(f"   rescisoes OSINFO (R$ mi nominais) por k {val} | Rk={Rk} | L={L} | previsao {prev}: {'CONFIRMADA' if ok else 'NAO CONFIRMADA'}" + (f" | estrita L>=2: {L>=2}" if prev=="L>=1" else ""))
    out.append(dict(troca=tr,A=A,Rk=Rk,L=L,previsao=prev,confirmada=ok))
O=pd.DataFrame(out); n=O.confirmada.sum(); print("VEREDITO P-ORD:", "SUPORTADA (ordem preve fora da amostra)" if n==2 else ("PARCIAL" if n==1 else "NAO SUPORTADA"))
O.to_csv(os.path.expanduser("~/mnt/TCC/03. Dados/14. Rio - frentes de valor/11. Ordem da transicao/02. Resultados/ORDEM_fora_amostra.csv"),index=False)
