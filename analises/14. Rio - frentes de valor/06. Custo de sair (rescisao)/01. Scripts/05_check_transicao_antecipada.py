"""NAO REGISTRADO: as unidades 'mantidas' trocaram de empregador pouco ANTES de s-1 (transicao escalonada)?"""
import os,pickle,pandas as pd,numpy as np
B=os.path.expanduser("~/mnt/TCC/03. Dados"); seq=lambda ym:(ym//100)*12+ym%100-1
TR=pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv",dtype=str); TR["AP"]=TR.troca.str.split("/").str[0]; TR["s0"]=TR.m0.astype(int).map(seq)
P=pickle.load(open("/tmp/cn/cs_tb.pkl","rb"))
def modal(s,ap):
    if s not in P: return pd.Series(dtype=str)
    d=P[s]; d=d[d.AP==ap]; return d.groupby("u").emp.agg(lambda x:x.mode().iat[0])
r=[]
for _,t in TR.iterrows():
    s=t.s0; pre=modal(s-1,t.AP); pos=modal(s+6,t.AP); ant=modal(s-7,t.AP)
    for u in pre.index.intersection(pos.index):
        if pre[u]==pos[u]: r.append(dict(troca=t.troca,u_mantida=1,emp_s_7=ant.get(u,"(sem dado)"),emp_s_1=pre[u],mudou_antes=(u in ant.index) and ant[u]!=pre[u]))
R=pd.DataFrame(r); print(R.groupby("troca").agg(n=("u_mantida","sum"),mudou_6m_antes=("mudou_antes","sum"))); print("total mantidas",len(R),"| trocaram de empregador entre s-7 e s-1:",int(R.mudou_antes.sum()),"| sem dado em s-7:",int((R.emp_s_7=="(sem dado)").sum()))
