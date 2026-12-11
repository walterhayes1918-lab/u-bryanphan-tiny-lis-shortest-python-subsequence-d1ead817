from os import makedirs
from sys import*
from bisect import*
from glob import*
def s(d):
 n=[*map(int,d.split())];p=1;o=[]
 for _ in range(n[0]):
  a=[];k=n[p];p+=1
  for x in n[p:p+k]:
   j=bisect_left(a,x);a[j:j+1]=[x]
  p+=k;o+=str(len(a)),
 return '\n'.join(o)+'\n'
f=glob('/input/*.in')
if __name__=='__main__':
 if f:
  makedirs('/output',exist_ok=True)
  for x in f:open('/output/'+x[7:-3]+'.out','w').write(s(open(x).read()))
 else:stdout.write(s(stdin.buffer.read()))
