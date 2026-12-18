"""00_PROTOCOLO_RIOSAUDE_EMPREGADOR.md: M1-M4, Y1/Y2. Uso: python 02_modelos.py <modelo> <y> <nboot>"""
import os,sys,time,numpy as np,pandas as pd
T0=time.time(); B=os.path.expanduser("~/mnt/TCC/03. Dados"); OUT=f"{B}/14. Rio - frentes de valor/07. RioSaude empregador estavel/02. Resultados"
M,Y,NB=sys.argv[1],sys.argv[2],int(sys.argv[3])
C=pd.read_csv(f"{OUT}/F4_celulas.csv.gz",dtype={"u":str,"AP":str}); C["rate"]=100*C[Y]/C.n; C["rs"]=(C.cls=="RS").astype(float)
fes={"M1":[["AP"],["s"]],"M2":[["u"],["s"]],"M3":[["AP","s"]],"M4":[["AP"],["s"],["desde"]]}[M]
def codes(d): return [pd.factorize(d[c].astype(str).agg("|".join,axis=1) if len(c)>1 else d[c[0]].astype(str))[0] for c in fes]
def demean(v,cs,w,it=200,tol=1e-9):
    v=v.astype(float).copy()
    for _ in range(it):
        mx=0
        for c in cs:
            m=np.bincount(c,w*v)/np.bincount(c,w); v-=m[c]; mx=max(mx,np.abs(m).max())
        if mx<tol: break
    return v
def est(d,cs=None):
    cs=codes(d) if cs is None else cs; w=d.n.values.astype(float); x=demean(d.rs.values,cs,w); y=demean(d.rate.values,cs,w)
    sxx=np.sum(w*x*x); return (np.sum(w*x*y)/sxx if sxx>1e-9 else np.nan), x, y, w, cs
b,x,y,w,cs=est(C); e=y-b*x
# cluster bootstrap por unidade
rng=np.random.default_rng(20261123); us=C.u.unique(); idx={u:np.where(C.u.values==u)[0] for u in us}; bt=[]
for r in range(NB):
    sm=rng.choice(us,len(us)); ii=np.concatenate([idx[u] for u in sm]); d=C.iloc[ii].copy()
    if M=="M2": d["u"]=np.repeat([f"{u}#{j}" for j,u in enumerate(sm)],[len(idx[u]) for u in sm])
    bt.append(est(d)[0])
lo,hi=np.nanpercentile(bt,[2.5,97.5])
# wild cluster bootstrap restrito por AP (Webb), t CR1
g=pd.factorize(C.AP)[0]; G=g.max()+1
def tstat(yy):
    bb=np.sum(w*x*yy)/np.sum(w*x*x); ee=yy-bb*x; sg=np.bincount(g,w*x*ee); V=G/(G-1)*np.sum(sg**2)/np.sum(w*x*x)**2; return bb/np.sqrt(V)
t0=tstat(y); yr=y-0  # restrito: y demeaned sem RS = y (FE ja removidos); residuo restrito = y
webb=np.array([-np.sqrt(1.5),-1,-np.sqrt(.5),np.sqrt(.5),1,np.sqrt(1.5)]); ts=[]
for r in range(999):
    v=rng.choice(webb,G)[g]; ys=demean(v*yr,cs,w); ts.append(tstat(ys))
p=np.mean(np.abs(ts)>=abs(t0))
mu_os=np.average(C.rate[C.rs==0],weights=C.n[C.rs==0])
print(f"{M} {Y}: beta RS = {b:+.2f} pp | IC95 unidade [{lo:+.2f}, {hi:+.2f}] | WCR AP p={p:.3f} | media OS {mu_os:.1f}% | n celulas {len(C)} | ident.: celulas RS com variacao {np.sum((np.abs(x)>1e-9)&(C.rs.values==1))} | {round(time.time()-T0)}s")
pd.DataFrame([dict(modelo=M,y=Y,beta=round(b,3),ic_lo=round(lo,3),ic_hi=round(hi,3),wcr_p=round(p,3),media_OS=round(mu_os,2))]).to_csv(f"{OUT}/F4_{M}_{Y}.csv",index=False)
