"""Parse CODESP (pdftotext -layout). Grava so agregados por relatorio: nenhuma linha individual."""
import re,glob,os,sys,pandas as pd
MES={m:i+1 for i,m in enumerate("janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro".split())}
row=re.compile(r"^\s*(\d+)\s+(.+?)\s{2,}(\d{4})\s+(.+?)\s{2,}(\d{2})/(\d{2})/(\d{4})\s+(\d+)\s+(-?)R\$\s+([\d\.,]+)")
out=[]
for f in sorted(glob.glob("/tmp/codesp/txt/*.txt")):
    t=open(f,encoding="utf-8",errors="ignore").read()
    m=re.search(r"Compet[eê]ncia:\s*([A-Za-zçÇ]+)\s+(?:de\s+)?(\d{4})",t)
    mes=m.group(1).lower().replace("ç","c"); ym=int(m.group(2))*100+MES[mes]
    folha=None; sal={}; r25={}; mult={}; prov={}
    for ln in t.splitlines():
        h=re.match(r"\s*FOLHA\s+\d+\s*-\s*(.+)",ln)
        if h: folha=h.group(1).strip().upper(); continue
        r=row.match(ln)
        if not r: continue
        rub=r.group(3); comp=int(r.group(7))*100+int(r.group(6)); q=int(r.group(8)); neg=r.group(9)=="-"
        if folha and folha.startswith("NORMAL") and rub=="3000" and not neg: sal[comp]=sal.get(comp,0)+q
        if folha and "RESCIS" in folha and rub=="3025" and not neg: r25[comp]=r25.get(comp,0)+q
        if folha and "RESCIS" in folha and rub=="3116" and not neg: mult[comp]=mult.get(comp,0)+q
    os_=os.path.basename(f).split("-")[0] if "-" in os.path.basename(f) and not os.path.basename(f).startswith("Relatorio") else "?"
    cap=re.search(r"CAP-?(\d\.\d)",os.path.basename(f)).group(1)
    out.append(dict(arquivo=os.path.basename(f)[:-4],cap=cap,os_nome=os_,relatorio=ym,
        n_salario_mes=sal.get(ym,0),n_salario_todas=sum(sal.values()),
        n_resc_13prop=sum(r25.values()),n_resc_multa=sum(mult.values()),
        resc_por_comp=";".join(f"{k}:{v}" for k,v in sorted(r25.items()) if v>=5)))
O=pd.DataFrame(out).sort_values(["cap","relatorio"]); O.to_csv(sys.argv[1],index=False)
pd.set_option("display.width",250); print(O.drop(columns=["arquivo"]).to_string(index=False))
