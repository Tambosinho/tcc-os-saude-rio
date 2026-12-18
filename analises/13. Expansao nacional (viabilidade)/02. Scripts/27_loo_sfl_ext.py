"""ROBUSTEZ NAO PRE-REGISTRADA (declarada): E2 SFL->SFL sem cada um dos 10 municipios com mais unidades tratadas."""
import sys,os,time; T0=time.time()
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"25_extensao_testes.py")).read().split("regs=[")[0]; exec(src)
regs=["J","P3","Bm","Bp"]; S=amostra("TT"); Ss=S[(S.gA=="SFL")&(S.gB=="SFL")]
top=Ss.mun.value_counts(); print("concentracao: maior municipio",top.iloc[0],"de",len(Ss),"unidades; top3",top.iloc[:3].sum())
X=painel(Ss); res=[]
for mu in top.index[:10]:
    if time.time()-T0>160: break
    Xi=X[~(X.mun.eq(mu)&X.k.notna())]; Si=Ss[Ss.mun!=mu]
    r,G=fe_ols((100*Xi.n_sai/Xi.estoque).values,Xi[regs].values,Xi.estoque.values.astype(float),[pd.factorize(Xi.u)[0],pd.factorize(Xi.t)[0]],Xi.mun.values,regs)
    res.append((mu,top[mu],round(r.loc["J","coef"],2),round(r.loc["J","p"],3)))
pd.DataFrame(res,columns=["mun_excluido","unid","J","p"]).to_csv(R+"EX_loo_sfl.csv",index=False); print(pd.DataFrame(res,columns=["mun","unid","J","p"]).to_string())
