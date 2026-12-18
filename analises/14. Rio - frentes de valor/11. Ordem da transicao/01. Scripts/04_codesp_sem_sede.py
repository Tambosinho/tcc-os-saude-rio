"""Nao registrado: n de SALARIO (comp = mes do relatorio) excluindo TIPOs de SEDE, UPA e PROJETOS. So agregados."""
import re,glob,os,sys,pandas as pd
MES={m:i+1 for i,m in enumerate("janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split())}
row=re.compile(r"^\s*(\d+)\s+(.+?)\s{2,}(\d{4})\s+(.+?)\s{2,}(\d{2})/(\d{2})/(\d{4})\s+(\d+)\s+(-?)R\$")
out=[]
for f in sorted(glob.glob("/tmp/codesp/txt/*.txt")):
    t=open(f,encoding="utf-8",errors="ignore").read()
    m=re.search(r"Compet[eê]ncia:\s*([A-Za-zçÇ]+)\s+(?:de\s+)?(\d{4})",t); ym=int(m.group(2))*100+MES[m.group(1).lower().replace("ç","c")]
    folha=None; n=0; nsede=0; r=0
    for ln in t.splitlines():
        h=re.match(r"\s*FOLHA\s+\d+\s*-\s*(.+)",ln)
        if h: folha=h.group(1).upper(); continue
        x=row.match(ln)
        if not x or not folha: continue
        tipo=x.group(2).upper(); comp=int(x.group(7))*100+int(x.group(6)); q=int(x.group(8))
        exc=bool(re.search(r"SEDE|UPA|PROJETO",tipo))
        if folha.startswith("NORMAL") and x.group(3)=="3000" and x.group(9)=="" and comp==ym:
            if exc: nsede+=q
            else: n+=q
        if "RESCIS" in folha and x.group(3)=="3025" and x.group(9)=="" and not exc: r+=q
    out.append(dict(cap=re.search(r"CAP-?(\d\.\d)",os.path.basename(f)).group(1),relatorio=ym,n_assist=n,n_sede_upa=nsede,resc_assist=r))
O=pd.DataFrame(out).sort_values(["cap","relatorio"]); O.to_csv(sys.argv[1],index=False); print(O.to_string(index=False))
