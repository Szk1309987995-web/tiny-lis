from os import listdir
from bisect import*
f=listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
i=1
o=[]
for _ in range(a[0]):
 n=a[i];i+=1;d=[]
 for v in a[i:i+n]:
  j=bisect_left(d,v);d[j:j+1]=[v]
 i+=n;o+=[len(d)]
print(*o,sep='\n',file=open('/output/'+f[:-2]+'out','w'))
