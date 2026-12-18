import numpy as np, pandas as pd
def demean(M,w,gs,it=200,tol=1e-9):
    M=M.astype(float).copy()
    for _ in range(it):
        mx=0
        for g in gs:
            sw=np.bincount(g,weights=w); 
            for j in range(M.shape[1]):
                mu=np.bincount(g,weights=w*M[:,j])/np.where(sw>0,sw,1); d=mu[g]; M[:,j]-=d; mx=max(mx,np.abs(d).max())
        if mx<tol: break
    return M
def fe_ols(y,X,w,gs,cl,names):
    Z=demean(np.column_stack([y,X]),w,gs); yt,Xt=Z[:,0],Z[:,1:]
    keep=np.abs(Xt).sum(0)>1e-12
    Xt=Xt[:,keep]; nm=[n for n,k in zip(names,keep) if k]
    XtW=Xt*w[:,None]; A=np.linalg.pinv(Xt.T@XtW); b=A@(XtW.T@yt); e=yt-Xt@b
    s=XtW*e[:,None]; cid=pd.factorize(cl)[0]; G=cid.max()+1
    S=np.zeros((G,Xt.shape[1]))
    for j in range(Xt.shape[1]): S[:,j]=np.bincount(cid,weights=s[:,j],minlength=G)
    N,K=Xt.shape; V=A@(S.T@S)@A*G/(G-1)*(N-1)/(N-K)
    se=np.sqrt(np.diag(V)); from math import erf,sqrt
    from scipy.stats import t as tdist
    p=2*tdist.sf(np.abs(b/se),G-1)
    return pd.DataFrame(dict(coef=b,ep=se,p=p),index=nm),G
