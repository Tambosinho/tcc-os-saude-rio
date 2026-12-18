"""Filtra RAIS Vinculos publica (sem identificadores pessoais): municipio 330455 e CBOs da ESF e correlatos. Uso: python 00_filtra_rais.py <arquivo.7z> <saida.csv.gz>"""
import sys,gzip,time,libarchive
CBOS=[b";225142;",b";223565;",b";322245;",b";515105;",b";225170;",b";225125;",b";223505;"]
t=time.time(); out=gzip.open(sys.argv[2],"wb"); carry=b""; header=None; k=0
with libarchive.file_reader(sys.argv[1]) as a:
    for e in a:
        for b in e.get_blocks(1<<22):
            buf=carry+b; cut=buf.rfind(b"\n"); carry=buf[cut+1:]; buf=buf[:cut+1]
            if header is None:
                h=buf.find(b"\n"); header=buf[:h+1]; out.write(header); buf=buf[h+1:]
            seen=set()
            for c in CBOS:
                i=buf.find(c)
                while i!=-1:
                    s=buf.rfind(b"\n",0,i)+1; f=buf.find(b"\n",i)
                    if s not in seen:
                        seen.add(s); line=buf[s:f+1]
                        if b";330455;" in line: out.write(line); k+=1
                    i=buf.find(c,f)
        break
out.close(); print("linhas",k,"tempo",round(time.time()-t),"s")
