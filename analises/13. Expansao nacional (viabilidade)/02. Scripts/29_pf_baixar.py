"""10a_ADENDO_FONTE_PF: baixa PF<UF><AAMM>.dbc (retomavel), le CODUFMUN, CNES, CBO, CNS_PROF (fallback CPF_PROF) e grava
extrato por UF-mes com pessoa como hash SHA1 (nenhum CNS/CPF/nome gravado). Uso: python3 29_pf_baixar.py UFAAMM [UFAAMM ...]"""
import os, sys, time, gzip, hashlib, subprocess, numpy as np
from pyreaddbc import dbc2dbf
T0=time.time(); BUD=int(os.environ.get("BUD","150"))
D=os.path.expanduser("~/mnt/TCC/03. Dados/13. Expansao nacional (viabilidade)"); OUT=f"{D}/08. PF teste 10"; os.makedirs(OUT,exist_ok=True)
C=os.path.expanduser("~/work"); os.makedirs(C,exist_ok=True)
URL="ftp://ftp.datasus.gov.br/dissemin/publicos/CNES/200508_/Dados/PF/PF{}.dbc"
SZ={l.split()[3]:int(l.split()[2]) for l in open("/tmp/cn/pfls.txt") if l.strip().endswith(".dbc")}
def le(path):
    raw=open(path,"rb").read(); n=int.from_bytes(raw[4:8],"little"); hl=int.from_bytes(raw[8:10],"little"); rl=int.from_bytes(raw[10:12],"little")
    cp={}; off=1; i=32
    while raw[i]!=0x0D:
        nm=raw[i:i+11].split(b"\x00")[0].decode(); ln=raw[i+16]; cp[nm]=(off,ln); off+=ln; i+=32
    rec=np.frombuffer(raw,dtype=np.uint8,count=n*rl,offset=hl).reshape(n,rl); rec=rec[rec[:,0]!=0x2A]
    g=lambda c: np.char.strip(rec[:,cp[c][0]:cp[c][0]+cp[c][1]].copy().view(f"S{cp[c][1]}").ravel())
    return g("CODUFMUN"),g("CNES"),g("CBO"),g("CNS_PROF"),(g("CPF_PROF") if "CPF_PROF" in cp else None)
for code in sys.argv[1:]:
    out=f"{OUT}/pf_{code}.csv.gz"
    if os.path.exists(out): print(code,"ja"); continue
    if time.time()-T0>BUD: print(code,"sem tempo"); break
    f=f"PF{code}.dbc"; dbc=f"{C}/{f}"; S=SZ.get(f)
    if not (os.path.exists(dbc) and os.path.getsize(dbc)==S):
        if os.path.exists(dbc): os.remove(dbc)
        subprocess.run(["curl","-s","--max-time",str(max(20,int(BUD-(time.time()-T0)))),"-o",dbc,URL.format(code)])
        if os.path.getsize(dbc)!=S: print(code,"parcial",os.path.getsize(dbc),"/",S); break
    dbf=dbc[:-4]+".dbf"; dbc2dbf(dbc,dbf); mun,cnes,cbo,cns,cpf=le(dbf); os.remove(dbf)
    pid=np.where(np.char.str_len(cns)>0,cns,cpf if cpf is not None else cns)
    ok=np.char.str_len(pid)>0
    rows=[f"{a.decode()}{b.decode()};{hashlib.sha1(p).hexdigest()[:16]};{c.decode()}" for a,b,c,p,k in zip(mun,cnes,cbo,pid,ok) if k]
    with gzip.open(out,"wt") as g: g.write("CO_UNIDADE;P;CBO\n"+"\n".join(rows)+"\n")
    esf=np.isin(cbo,[b"225142",b"223565"]); print(code,"linhas",len(cbo),"ESF",int(esf.sum()),"ESF com CNS",round(float((np.char.str_len(cns)[esf]>0).mean()),4),"descartadas",int((~ok).sum()),round(time.time()-T0),flush=True)
