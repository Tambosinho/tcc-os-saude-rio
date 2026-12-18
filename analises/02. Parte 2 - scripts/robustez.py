import pandas as pd, numpy as np
exec(open('testes.py').read().split("outs=[")[0].replace("d.to_csv('painel_testes.csv',index=False)",""))
alvos=[('troca',2010,2024,'icsap_tx'),('troca',2010,2024,'icsap_pct'),('curto',2010,2024,'pct_pn_7mais'),('cob_l1',2008,2025,'tx_incid_tb_pulmonar_100mil'),('cob_l1',2008,2025,'pct_baixo_peso')]
# troca sem a rodada 2021-22
tro2={k:[y for y in v if y<2021] for k,v in tro.items()}
d['troca_ate2020']=d.apply(lambda r: float(r.ano in tro2[r.AP] or (r.ano-1) in tro2[r.AP]),axis=1)
for x,a0,a1,y in alvos:
    s=d[(d.ano>=a0)&(d.ano<=a1)]
    base=fit(y,x,s,B=999); tr=fit(y,x,s,trend=True,B=999)
    loo=[fit(y,x,s[s.AP!=a],B=1)['coef'] for a in sorted(s.AP.unique())]
    extra=''
    if x=='troca':
        e=fit(y,'troca_ate2020',s,B=999); extra=f" | só trocas até 2020: {e['coef']:.3f} p={e['p']:.3f}"
    print(f"{x:7s} {y:30s} base {base['coef']:.3f} p={base['p']:.3f} | tendência AP {tr['coef']:.3f} p={tr['p']:.3f} | LOO [{min(loo):.3f}, {max(loo):.3f}]{extra}",flush=True)
