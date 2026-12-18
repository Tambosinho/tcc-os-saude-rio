import sys,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"15c_placebo_ext.py")).read().split("out=[rodar(")[0]
exec(src)
import pandas as pd
r=rodar(S,"SECUNDARIO placebo 2 (empregador diferente de A, B e Min. Saude), tipos juntos",plac="outros")
r.to_csv(R+"EX_PL_placebo2_outros.csv",encoding="utf-8-sig")
