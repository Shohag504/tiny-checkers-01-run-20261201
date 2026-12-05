import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
RC=[(i//4,(i%4)*2+i//4%2) for i in range(32)]
ID={v:i for i,v in enumerate(RC)}
SQ=["abcdefgh"[f]+str(r+1) for r,f in RC]
JT=[];ST=[]
for r,f in RC:
 j=[];s=[]
 for dr in(-1,1):
  for dc in(-1,1):
   m=ID.get((r+dr,f+dc))
   if m is not None:
    s.append((m,dr));n=ID.get((r+2*dr,f+2*dc))
    if n is not None:j.append((m,n,dr))
 JT.append(j);ST.append(s)
def J(b,i,p,s,pa,ca,o):
 f=0
 for m,n,dr in JT[i]:
  if b[m]*s<0 and not b[n] and (abs(p)==2 or dr==s):
   f=1;q=b[m];b[m]=0;b[i]=0
   k=abs(p)==1 and (n//4==7 if s>0 else n//4==0)
   b[n]=2*s if k else p
   if k:o.append((pa+(n,),ca+((m,q),)))
   else:J(b,n,b[n],s,pa+(n,),ca+((m,q),),o)
   b[n]=0;b[m]=q;b[i]=p
 if not f and ca:o.append((pa,ca))
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,p,s,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for m,dr in ST[i]:
    if not b[m] and (abs(p)==2 or dr==s):o.append(((i,m),()))
 return o
def A(b,m,s):
 p=b[m[0][0]];b[m[0][0]]=0
 for c,q in m[1]:b[c]=0
 j=m[0][-1];b[j]=2*s if abs(p)==1 and (j//4==7 if s>0 else j//4==0) else p
 return p
def U(b,m,s,p):
 b[m[0][-1]]=0;b[m[0][0]]=p
 for c,q in m[1]:b[c]=q
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r,f=RC[i];c=6 if 1<f<6 and 2<r<5 else 0
   if abs(p)==1:v=100+(r if p>0 else 7-r)*5+(8 if (p>0 and r==0) or (p<0 and r==7) else 0)+c
   else:v=180+c
   t+=v if p>0 else -v
 return t*s
N=[0];TT={};LIM=20000
class X(Exception):pass
def O(b,mv,s,tt):
 def k(m):
  p=b[m[0][0]];j=m[0][-1]
  return (m==tt,sum(1+8*(abs(q)==2) for _,q in m[1]),1 if abs(p)==1 and (j//4==7 if s>0 else j//4==0) else 0)
 return sorted(mv,key=k,reverse=True)
def Q(b,s,a,be,pl):
 N[0]+=1
 if N[0]>LIM:raise X
 v=E(b,s)
 if v>=be:return be
 if v>a:a=v
 if pl>30:return a
 mv=G(b,s)
 if not mv:return -9999+pl
 cp=[m for m in mv if m[1]]
 if not cp:return a
 for m in O(b,cp,s,None):
  p=A(b,m,s);v=-Q(b,-s,-be,-a,pl+1);U(b,m,s,p)
  if v>=be:return be
  if v>a:a=v
 return a
def S(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>LIM:raise X
 if d<=0:return Q(b,s,a,be,pl)
 mv=G(b,s)
 if not mv:return -9999+pl
 ky=(bytes([x+2 for x in b]),s);tt=None;e=TT.get(ky)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if a>=be:return e[1]
  tt=e[3]
 ao=a;bv=-10**9
 for m in O(b,mv,s,tt):
  p=A(b,m,s);v=-S(b,-s,d-1,-be,-a,pl+1);U(b,m,s,p)
  if v>bv:bv=v;tt=m
  if v>=be:TT[ky]=(d,v,1,m);return v
  if v>a:a=v
 TT[ky]=(d,bv,0 if bv>ao else 2,tt)
 return bv
def R(b,s,lm):
 b=list(b);mv=list(lm.values())
 if len(mv)==1:return list(lm)[0]
 N[0]=0;bm=mv[0]
 for d in range(1,13):
  try:
   a=-10**9;be=10**9
   for m in O(b,mv,s,None):
    p=A(b,m,s);v=-S(b,-s,d-1,-be,-a,1);U(b,m,s,p)
    if v>a:a=v;bm=m
  except X:break
 return ''.join(SQ[i] for i in bm[0])
def SI(x):return (int(x[1])-1)*4+(ord(x[0])-97-(int(x[1])-1)%2)//2
def F(b,legal):
 def k(ms):
  sq=[ms[i:i+2] for i in range(0,len(ms),2)]
  p=b[SI(sq[0])];j=0
  for x,y in zip(sq,sq[1:]):
   if abs(int(y[1])-int(x[1]))==2:j+=1
  far=8 if p>0 else 1
  return (-j,sq[-1][1]!=str(far),p<0)
 return min(legal,key=k)
def CH(b,s,legal):
 lm={}
 for m in G(b,s):lm[''.join(SQ[i] for i in m[0])]=m
 if set(lm)!=set(legal):return F(b,legal)
 return R(b,s,lm)
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  w=g["position"].split()
  b=[{"b":1,"B":2,"w":-1,"W":-2,".":0}[c] for c in w[0]]
  s=1 if w[1]=="b" else -1
  try:mv=CH(b,s,g["legal_moves"])
  except Exception:mv=F(b,g["legal_moves"])
  g=P("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
