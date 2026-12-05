import urllib.request,json,os
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 try:
  with urllib.request.urlopen(q,timeout=30)as r:return json.load(r)
 except Exception as e:raise Exception(str(e))
T=[-1]*128;J=T[:];M=T[:]
for i in range(32):
 r=i//4+1;f=(i%4)*2+(1 if r&1 else 2)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 1<=x<=8 and 1<=y<=8 and (x+y)%2==0:T[i*4+d]=(x-1)*4+(y-1)//2
  x,y=r+2*a,f+2*b
  if 1<=x<=8 and 1<=y<=8 and (x+y)%2==0:J[i*4+d]=(x-1)*4+(y-1)//2;M[i*4+d]=(r+a-1)*4+(f+b-1)//2
D={1:(0,1),-1:(2,3),2:range(4),-2:range(4)}
MP="09591110266558478;;8<??;@AAA1110"
KP="06936<936<?9<B?99?B<9?<639<63960"
H={};TT={};KL=[0]*64
def nm(i):
 r=i//4+1;return chr(96+(i%4)*2+(1 if r&1 else 2))+str(r)
def ev(b):
 e=0
 for i,p in enumerate(b):
  if p==1:e+=100+ord(MP[i])-49
  elif p==2:e+=130+ord(KP[i])-54
  elif p==-1:e-=100+ord(MP[31-i])-49
  elif p==-2:e-=130+ord(KP[i])-54
 n=sum(x!=0 for x in b)
 return e+e*(24-n)//96
def jumps(b,i,p,s,pa,ca,out):
 g=0
 for d in D[p]:
  m=M[i*4+d]
  if m>=0 and b[m]*s<0 and b[J[i*4+d]]==0:
   g=1;v=b[m];j=J[i*4+d];b[m]=0;b[i]=0;b[j]=p
   if abs(p)==1 and (j//4==7 if s>0 else j//4==0):out.append((pa+(j,),ca+(m,)))
   else:jumps(b,j,p,s,pa+(j,),ca+(m,),out)
   b[j]=0;b[m]=v;b[i]=p
 if not g and len(pa)>1:out.append((pa,ca))
def gen(b,s):
 cr=7 if s>0 else 0
 cp=[]
 for i,p in enumerate(b):
  if p*s>0:jumps(b,i,p,s,(i,),(),cp)
 if cp:
  cp.sort(key=lambda m:(-(300 if abs(b[m[1][0]])==2 else 100),0 if m[0][-1]//4==cr else 1))
  return cp
 mv=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in D[p]:
    j=T[i*4+d]
    if j>=0 and b[j]==0:mv.append(((i,j),()))
 mv.sort(key=lambda m:(0 if m[0][-1]//4==cr else 1,-H.get((m[0][0],m[0][1]),0),abs(m[0][-1]//4-cr)))
 return mv
def apply(b,m,s):
 pa,ca=m;nb=b[:]
 for x in ca:nb[x]=0
 p=nb[pa[0]];nb[pa[0]]=0
 if abs(p)==1 and (pa[-1]//4==7 if s>0 else pa[-1]//4==0):p=2*s
 nb[pa[-1]]=p
 return nb
class A(Exception):pass
N=[0];K=32000
def search(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>K:raise A
 mv=gen(b,s)
 if not mv:return -100000+pl
 if d<=0:
  if not mv[0][1]:return s*ev(b)+4
  for m in mv:
   sc=-search(apply(b,m,s),-s,0,-be,-a,pl+1)
   if sc>=be:return be
   if sc>a:a=sc
  return a
 k=(bytes([x+2 for x in b]),s);e=TT.get(k)
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>=be:return be
   if e[2]==2 and e[1]<=a:return a
  tm=e[3]
  if tm in mv:mv.remove(tm);mv.insert(0,tm)
 kl=KL[pl]
 if kl:
  k2=(divmod(kl-1,32),())
  if k2 in mv and k2!=mv[0]:mv.remove(k2);mv.insert(1,k2)
 a0=a;bm=mv[0]
 for j,m in enumerate(mv):
  sc=-search(apply(b,m,s),-s,d-1,-be,-a,pl+1)
  if sc>=be:
   if not m[1]:H[(m[0][0],m[0][-1])]=H.get((m[0][0],m[0][-1]),0)+1;KL[pl]=m[0][0]*32+m[0][-1]+1
   TT[k]=(d,be,1,m);return be
  if sc>a:a=sc;bm=m
 TT[k]=(d,a,0 if a>a0 else 2,bm)
 return a
def root(b,s):
 mv=gen(b,s)
 if len(mv)==1:return [(0,mv[0])]
 if len(TT)>150000:TT.clear()
 N[0]=0;R=[(0,mv[0])]
 n=sum(x!=0 for x in b)
 for d in range(1,10+(n<11)*3):
  try:
   a=-10**9;scs=[]
   for m in mv:
    sc=-search(apply(b,m,s),-s,d-1,-10**9,-a,1)
    scs.append((sc,m))
    if sc>a:a=sc
   scs.sort(key=lambda t:-t[0]);R=scs;mv=[m for _,m in scs]
  except A:break
 return R
def choose(g,V):
 b=[0]*32
 for i,ch in enumerate(g["position"].split()[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 s=1 if g["colour"]=="black" else -1
 lg=g["legal_moves"]
 V.add((bytes([x+2 for x in b]),s))
 R=root(b,s)
 for sc,m in R:
  nb=apply(b,m,s);key=(bytes([x+2 for x in nb]),-s)
  if key not in V:V.add(key);break
 else:m=R[0][1]
 st="".join(nm(x) for x in m[0])
 return st if st in lg else lg[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 V=set()
 while g["status"]=="your_move":
  try:mv=choose(g,V)
  except Exception:mv=g["legal_moves"][0]
  try:g=post("/move",{"game":g["game"],"move":mv})
  except Exception:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
