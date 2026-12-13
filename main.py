import os,sys
try:f=os.listdir('/input')[0];s=open('/input/'+f).read();o=open('/output/'+f[:-2]+'out','w')
except:s=sys.stdin.read();o=sys.stdout
t=s.split()[::-1];p=t.pop;p()
while t:
 R,C=int(p()),int(p())
 g='#'.join(p()for _ in[0]*R)+'#'*999
 e=g.index('E');q=v={g.index('S')};d=0
 while q and e not in q:
  d+=1;q={n for x in q for n in(x-1,x+1,x+~C,x-~C)if g[n]!='#'and n not in v};v|=q
 print(d*(e in q)or-1,file=o)
