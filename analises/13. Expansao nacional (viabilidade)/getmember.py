import json,sys,struct,subprocess,zlib
U,name_sub,maxbytes,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
cd=json.load(open(sys.argv[5]))
m=[o for o in cd if name_sub in o[0]][0]; name,meth,csz,usz,off=m
n=min(csz+30+len(name)+400,maxbytes)
raw=subprocess.run(["curl","-sS","--max-time","170","-r",f"{off}-{off+n-1}",U],capture_output=True).stdout
fl,el=struct.unpack("<HH",raw[26:30]); data=raw[30+fl+el:]
d=zlib.decompressobj(-15); txt=d.decompress(data)
open(out,"wb").write(txt); print(name,len(raw),len(txt))
