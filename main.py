import bisect,os
f=os.listdir(os.environ.get("MAKEFUN_INPUT_DIR","/input"))[0]
n=map(int,open(os.environ.get("MAKEFUN_INPUT_DIR","/input")+"/"+f).read().split())
o=open(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")+"/"+f[:-2]+"out","w")
for i in range(next(n)):
 d=[]
 for i in range(next(n)):i=bisect.bisect_left(d,x:=next(n));d[i:i+1]=x,
 print(len(d),file=o)