import json,os,sys,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(U.urlopen(r))
T=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 a=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+dr,f+df
  a.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1)
 T.append(a)
def M(b,s):
 o=[]
 for i,c in enumerate(b):
  if c!='.'and c.lower()==s:C(b,i,c,[i],o)
 if o:return o
 for i,c in enumerate(b):
  if c=='.'or c.lower()!=s:continue
  for d in((0,1)if c=='w'else(2,3)if c=='b'else(0,1,2,3)):
   j=T[i][d]
   if j>=0 and b[j]=='.':o.append([i,j])
 return o
def C(b,i,c,p,o):
 for d in((0,1,2,3)if c.isupper()else(0,1)if c=='w'else(2,3)):
  j=T[i][d]
  if j<0:continue
  k=T[j][d]
  if k<0:continue
  e=b[j]
  if b[k]!='.'or e=='.'or e.lower()==c.lower():continue
  b[i]='.';b[j]='.';b[k]=c
  if(c=='b'and k>27)or(c=='w'and k<4):o.append(p+[k])
  else:
   n=len(o);C(b,k,c,p+[k],o)
   if len(o)==n:o.append(p+[k])
  b[k]='.';b[j]=e;b[i]=c
def A(b,m):
 b=b[:];p=b[m[0]]
 for a,c in zip(m,m[1:]):
  for d in range(4):
   j=T[a][d]
   if j==c:break
   if j>=0 and T[j][d]==c:b[j]='.';break
  b[a]='.';b[c]=p
 if p=='b'and m[-1]>27:b[m[-1]]='B'
 if p=='w'and m[-1]<4:b[m[-1]]='W'
 return b
def V(b,s):
 v=0
 for i,c in enumerate(b):
  if c=='.':continue
  r=i//4;f=(i%4)*2+r%2;e=2*abs(3.5-f)
  if c=='b':v+=100+2*r+(9 if r==0 else 0)-e
  elif c=='w':v-=100+2*(7-r)+(9 if r==7 else 0)-e
  elif c=='B':v+=162+6-e
  else:v-=162+6-e
 return v if s=='b'else-v
N=0
H={}
def Q(b,s,a,B):
 global N
 ms=M(b,s);N+=1
 if not ms:return-99999
 if len(ms[0])<3:return V(b,s)
 for m in ms:
  x=-Q(A(b,m),'w'if s=='b'else'b',-B,-a)
  if x>a:a=x
  if a>=B or N>26000:break
 return a
def S(b,s,d,a,B):
 global N
 ms=M(b,s);N+=1
 if not ms:return-99999-d
 if d<1:return Q(b,s,a,B)
 k=(''.join(b),s);e=H.get(k);mv=e[3]if e else None
 if len(H)>50000:H.clear()
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]>0 and e[1]>=B:return e[1]
  if e[2]<0 and e[1]<=a:return e[1]
 a0=a;best=-1e9;bm=ms[0]
 for m in sorted(ms,key=lambda m:(m!=mv,-8*len(m)-(5 if(b[m[0]]=='b'and m[-1]>23)or(b[m[0]]=='w'and m[-1]<8)else 0))):
  x=-S(A(b,m),'w'if s=='b'else'b',d-1,-B,-a)
  if x>best:best=x;bm=m
  if x>a:a=x
  if a>=B or N>26000:break
 if N<26000:H[k]=(d,best,1 if best>=B else -1 if best<=a0 else 0,bm)
 return best
def G(b,s):
 global N
 N=0;H.clear()
 ms=M(b,s)
 if len(ms)<2:return ms[0]
 best=ms[0]
 for d in range(1,12):
  sc=-1e9;mv=None
  for m in ms:
   x=-S(A(b,m),'w'if s=='b'else'b',d-1,-1e9,1e9)
   if x>sc:sc=x;mv=m
   if N>26000:break
  if N>26000 and mv is None:break
  best=mv
  if N>26000:break
  ms.sort(key=lambda m:m!=mv)
 return best
def S2(i):return"abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"]
  q="".join(map(S2,G(list(p.split()[0]),p.split()[1])))
  g=P("/move",{"game":g["game"],"move":q})
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
