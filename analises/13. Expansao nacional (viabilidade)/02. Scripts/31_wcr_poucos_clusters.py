"""11_PRE_REGISTRO_INFERENCIA_POUCOS_CLUSTERS: WCR (Webb, 9.999) por municipio e por UF; CR1 por UF. Uso: python3 31_wcr_poucos_clusters.py TT|PT|TP|SFL"""
import sys,os,time,numpy as np,pandas as pd
T0=time.time(); here=os.path.dirname(os.path.abspath(__file__)); arg=sys.argv[1]
src=open(os.path.join(here,"25_extensao_testes.py")).read().split("regs=[")[0]; exec(src)
from fe_nac import demean
from scipy.stats import t as tdist
S=amostra("TT") if arg=="SFL" else amostra(arg)
if arg=="SFL": S=S[(S.gA=="SFL")&(S.gB=="SFL")]
X=painel(S); regs=["J","P3","Bm","Bp"]
y=(100*X.n_sai/X.estoque).values; w=X.estoque.values.astype(float)
Z=demean(np.column_stack([y,X[regs].values]),w,[pd.factorize(X.u)[0],pd.factorize(X.t)[0]]); yt,Xt=Z[:,0],Z[:,1:]
N,K=Xt.shape; XW=Xt*w[:,None]; A=np.linalg.inv(Xt.T@XW); b=A@(XW.T@yt); e=yt-Xt@b
Xr=Xt[:,1:]; Ar=np.linalg.inv(Xr.T@(Xr*w[:,None])); br=Ar@((Xr*w[:,None]).T@yt); fr=Xr@br; ur=yt-fr
def analisa(cl,nome,B=9999,seed=20261123):
    g=pd.factorize(cl)[0]; G=g.max()+1; c=G/(G-1)*(N-1)/(N-K)
    agg=lambda v: np.column_stack([np.bincount(g,weights=XW[:,k]*v,minlength=G) for k in range(K)])
    Sg=agg(e); V=A@(Sg.T@Sg)@A*c; se=np.sqrt(V[0,0]); tt=b[0]/se; pcr=2*tdist.sf(abs(tt),G-1)
    F=agg(fr); Ag=agg(ur); M=np.zeros((G,K,K))
    for k in range(K):
        for l in range(K): M[:,k,l]=np.bincount(g,weights=XW[:,k]*Xt[:,l],minlength=G)
    rng=np.random.default_rng(seed); wv=np.array([-np.sqrt(1.5),-1,-np.sqrt(.5),np.sqrt(.5),1,np.sqrt(1.5)]); sF=F.sum(0); ts=[]
    for i in range(0,B,250):
        nb=min(250,B-i); v=wv[rng.integers(0,6,(nb,G))]
        bs=(sF[None,:]+v@Ag)@A.T
        Ss=F[None,:,:]+v[:,:,None]*Ag[None,:,:]-np.einsum("gkl,bl->bgk",M,bs)
        meat=np.einsum("bgk,bgl->bkl",Ss,Ss); se_s=np.sqrt(np.einsum("k,bkl,l->b",A[0],meat,A[0])*c); ts.append(bs[:,0]/se_s)
    ts=np.concatenate(ts); pw=(np.abs(ts)>=abs(tt)).mean()
    ntr=pd.Series(cl[X.k.notna().values]).nunique()
    print(f"{nome}: J {b[0]:.3f} | CR1 ep {se:.3f} t {tt:.2f} p(t,G-1) {pcr:.4f} | WCR p {pw:.4f} | clusters {G} (tratados {ntr}) | {round(time.time()-T0)}s",flush=True)
    return dict(amostra=arg,cluster=nome,J=b[0],ep_cr1=se,t=tt,p_cr1=pcr,p_wcr=pw,G=G,G_tratados=ntr,B=B)
out=[analisa(X.mun.values,"municipio"),analisa(X.mun.str[:2].values,"UF")]
r=out[0]; print("CRITERIO",arg,"CUMPRIDO" if (r["J"]>0 and r["p_wcr"]<0.05) else "NAO CUMPRIDO")
pd.DataFrame(out).to_csv(R+f"EX_WCR_{arg}.csv",index=False,encoding="utf-8-sig")
