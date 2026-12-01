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
  else:C(b,k,c,p+[k],o)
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
  if c=='b':v+=100+3*r+(10 if r==0 else 0)-e
  elif c=='w':v-=100+3*(7-r)+(10 if r==7 else 0)-e
  elif c=='B':v+=130+8-e
  else:v-=130+8-e
 return v if s=='b'else-v
N=0
def Q(b,s,a,B,d):
 global N
 ms=M(b,s);N+=1
 if not ms:return-99999
 if d<1:return V(b,s)
 for m in ms:
  if len(m)<3:continue
  x=-Q(A(b,m),'w'if s=='b'else'b',-B,-a,d-1)
  if x>a:a=x
  if a>=B:break
 return a
def S(b,s,d,a,B):
 global N
 ms=M(b,s);N+=1
 if not ms:return-99999-d
 if d<1:return Q(b,s,a,B,6)if len(ms[0])>2 else V(b,s)
 for m in sorted(ms,key=lambda m:-len(m)):
  x=-S(A(b,m),'w'if s=='b'else'b',d-1,-B,-a)
  if x>a:a=x
  if a>=B or N>7000:break
 return a
def G(b,s):
 global N
 N=0
 ms=M(b,s)
 if len(ms)<2:return ms[0]
 best=ms[0]
 for d in range(1,12):
  sc=-1e9;mv=None
  for m in ms:
   x=-S(A(b,m),'w'if s=='b'else'b',d-1,-1e9,1e9)
   if x>sc:sc=x;mv=m
   if N>7000:break
  if N>7000 and mv is None:break
  best=mv
  if N>7000:break
  ms.sort(key=lambda m:m!=mv)
 return best
def S2(i):return"abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"]
  g=P("/move",{"game":g["game"],"move":"".join(map(S2,G(list(p.split()[0]),p.split()[1])))})
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
