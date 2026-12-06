import json,os,sys,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
def P(p,b):
 r=U.Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})
 return json.load(U.urlopen(r))
N=[]
for i in range(32):
 r,f=divmod(i,4);f=2*f+r%2
 N+=[([((d,e),(r+d)*4+(f+e)//2) for d in(-1,1) for e in(-1,1) if 0<=r+d<8 and 0<=f+e<8])]
J=[[(d,m,l) for d,m in N[i] for e,l in N[m] if d==e] for i in range(32)]
def nm(i):
 r,f=divmod(i,4);return F[2*f+r%2]+str(r+1)
def K(b,i,p,w,path,caps):
 o=[]
 for d,m,l in J[i]:
  if (p<"a" or d[0]==w) and b[m]!="." and b[m].lower()!=p.lower() and b[l]==".":
   q=b[m];b[m]=".";b[i]="."
   if (p=="b" and l>27) or (p=="w" and l<4):o+=[(path+(l,),caps+(m,))]
   else:
    b[l]=p
    r=K(b,l,p,w,path+(l,),caps+(m,))
    b[l]="."
    o+=r or[(path+(l,),caps+(m,))]
   b[i]=p;b[m]=q
 return o
def G(b,s):
 S=[];C=[];w=1 if s=="b" else -1
 for i,p in enumerate(b):
  if p=="." or p.lower()!=s:continue
  for d,j in N[i]:
   if (p<"a" or d[0]==w) and b[j]==".":S+=[((i,j),())]
  C+=K(b,i,p,w,(i,),())
 return C or S
def A(b,m):
 p,c=m;b=b[:]
 for x in c:b[x]="."
 q=b[p[0]];b[p[0]]=".";l=p[-1]
 b[l]=q.upper() if l>27 or l<4 else q
 return b
AD=[0,0,2,4,7,11,16,0]
M=[0]*32;KT=[0]*32
for i in range(32):
 r,f=divmod(i,4);f=2*f+r%2
 m=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 M[i]=m;KT[i]=3*(min(f,7-f)+min(r,7-r))-6
def V(b):
 mt=0;ps=0;n=0
 for i,p in enumerate(b):
  if p==".":continue
  n+=1
  if p=="b":mt+=100;ps+=M[i]
  elif p=="w":mt-=100;ps-=M[31-i]
  elif p=="B":mt+=130;ps+=KT[i]
  else:mt-=130;ps-=KT[31-i]
 return mt+ps+int(mt*(24-n)/96)+8
n=0;B=15000;T={};H={};Kl=[[None,None] for _ in range(64)]
class O(Exception):pass
def S(b,s,d,a,be,ply):
 global n
 n+=1
 if n>B:raise O
 k="".join(b)+s;y=T.get(k)
 tm=None
 if y:
  tm=y[3]
  if y[0]>=d:
   if y[2]==0:return y[1]
   if y[2]==1:a=max(a,y[1])
   else:be=min(be,y[1])
   if a>=be:return y[1]
 g=G(b,s)
 if not g:return -999
 if d<1 and not g[0][1]:return V(b)*(1 if s=="b" else -1)
 oa=a
 km=Kl[ply&63]
 g.sort(key=lambda m:(m!=tm,-len(m[1]),m not in km,-H.get(m[0],0)))
 v=-9999
 for m in g:
  x=-S(A(b,m),"bw"[s=="b"],d-1,-be,-a,ply+1)
  if x>v:v=x
  if x>a:a=x
  if a>=be:
   if not m[1]:
    H[m[0]]=H.get(m[0],0)+1
    if km[0]!=m:km[1]=km[0];km[0]=m
   break
 T[k]=(d,v,0 if oa<v<be else 1 if v>=be else 2,m)
 return v
def C(b,s):
 global n
 g=G(b,s)
 if len(g)<2:return g[0]
 bm=g[0];n=0
 try:
  for d in range(1,99):
   v=-9999;a=-9999;cm=None
   for m in g:
    x=-S(A(b,m),"bw"[s=="b"],d-1,-9999,-a,1)
    if x>v:v=x;cm=m
    if x>a:a=x
   if cm:bm=cm;g.remove(cm);g.insert(0,cm)
   if abs(v)>900:break
 except O:pass
 return bm
def ms(m):return "".join(nm(x) for x in m[0])
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();m=C(list(p[0]),p[1])
  g=P("/move",{"game":g["game"],"move":ms(m)})
