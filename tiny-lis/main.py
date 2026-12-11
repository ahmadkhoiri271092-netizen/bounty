from os import listdir
from bisect import*
f=listdir('/input')[0]
d=open('/input/'+f).read().split()
t=int(d[0]);p=1;r=[]
for _ in range(t):
 n=int(d[p]);p+=1;s=[]
 for x in map(int,d[p:p+n]):
  j=bisect_left(s,x);s[j:j+1]=[x]
 p+=n;r+=[str(len(s))]
open('/output/'+f[:-2]+'out','w').write('\n'.join(r)+'\n')
