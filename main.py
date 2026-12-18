import os,math
B=[2,3,5,7,11,13,17,19,23,29,31,37]
def R(n):
 c=1
 while 1:
  y=2;r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    for _ in range(8):y=(y*y+c)%n;q*=x-y
    g=math.gcd(q,n);q=1;k+=8
   r*=2
  if g<n:return g
  c+=1
def F(n):
 o=[]
 for p in B:
  while n%p==0:o+=p,;n//=p
 if n<2:return o
 d=n-1;s=0
 while~d&1:d>>=1;s+=1
 for a in B:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:break
 else:return o+[n]
 d=R(n);return o+F(d)+F(n//d)
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
a=open(i+'/'+f).read().split()
open(o+'/'+f[:-2]+'out','w').write('\n'.join(str(math.prod((p**(t.count(p)+1)-1)//(p-1) for t in[F(int(x))]for p in set(t)))for x in a[1:]))
