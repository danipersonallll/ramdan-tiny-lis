from bisect import*
a=[*open('/input/input.txt')];n=int(a[0]);o=''
for l in(a[1:]+['']*n)[:n]:
 t=[]
 for x in map(int,l.split()):i=bisect(t,x-1);t[i:i+1]=[x]
 o+=f"{len(t)}\n"
open('/output/output.txt','w').write(o[:-1])
