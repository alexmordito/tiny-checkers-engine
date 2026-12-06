import json as j,os,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")
E=100000
A=[8,4,8,14,22,32,44,0]
C=[0]*64
I={1<<i:i for i in range(64)}
D_=((1,1),(1,-1),(-1,1),(-1,-1))
J=[[(1<<((r+d)*8+f+g),1<<((r+2*d)*8+f+2*g),(r+2*d)*8+f+2*g,d)for d,g in D_ if 0<=r+2*d<8 and 0<=f+2*g<8]for r in range(8)for f in range(8)]
S=[[(1<<((r+d)*8+f+g),(r+d)*8+f+g,d)for d,g in D_ if 0<=r+d<8 and 0<=f+g<8]for r in range(8)for f in range(8)]
def W(s,t,g):return(not g)and((s==0 and t>=56)or(s==1 and t<8))
def P(p):
 q=p.split();s=q[0];b=w=k=0
 for i,c in enumerate(s):
  if c=='.':continue
  r=i//4;f=(i%4)*2+r%2;m=1<<(r*8+f)
  if c in 'bB':b|=m
  else:w|=m
  if c.isupper():k|=m
 return b,w,k,0 if q[1]=='b' else 1
def D(b,w,k,s,q,g,p,c,o):
 n=w if s==0 else b;v=b|w;f=0
 for m,l,t,d in J[q]:
  if(g or(s==0 and d==1)or(s==1 and d==-1))and(n&m)and not(v&l):
   f=1
   if s==0:x,y=(b&~(1<<q))|l,w&~m
   else:x,y=b&~m,(w&~(1<<q))|l
   z=(k&~(1<<q))|(l if g else 0)
   if W(s,t,g):o.append((p[0],t,c|m,p+(t,),1))
   else:D(x,y,z,s,t,g,p+(t,),c|m,o)
 if not f and len(p)>1:o.append((p[0],q,c,p,0))
def G(b,w,k,s):
 o=[];t=b if s==0 else w
 while t:
  l=t&-t;t^=l;o0=I[l];D(b,w,k,s,o0,bool(k&l),(o0,),0,o)
 return o
def M(b,w,k,s):
 c=G(b,w,k,s)
 if c:return c
 o=[];t=b if s==0 else w;v=b|w
 while t:
  l=t&-t;t^=l;q=I[l];g=bool(k&l)
  for n,t2,d in S[q]:
   if(g or(s==0 and d==1)or(s==1 and d==-1))and not(v&n):
    o.append((q,t2,0,(q,t2),W(s,t2,g)))
 return o
def Y(b,w,k,s,m):
 f,t,c,_,r=m;a,z=1<<f,1<<t
 if s==0:x,y=(b&~a)|z,w&~c
 else:x,y=b&~c,(w&~a)|z
 n=(k&~a)&~c
 if(k&a)or r:n|=z
 return x,y,n
def V(b,w,k,s):
 v=0
 for t,g,a,c,n in((b&~k,1,100,A,1),(b&k,1,175,C,0),(w&~k,-1,100,[0,44,32,22,14,8,4,8],1),(w&k,-1,175,C,0)):
  while t:
   l=t&-t;t^=l;v+=g*(a+(c[I[l]>>3]if n else c[I[l]]))
 return v if s==0 else -v
class X(Exception):pass
class R:
 def __init__(s,B):s.B=B;s.N=0;s.t={};s.K=[None]*32;s.H=[{},{}]
 def O(s,m,t,S_,p,k):
  K=s.K[p];H=s.H[S_];o=[]
  for v in m:
   if v==t:z=1000000
   elif v[2]:z=10000+v[2].bit_count()*100
   elif v==K:z=5000
   else:z=H.get(v[0]*64+v[1],0)
   o.append((-z,v))
  o.sort();return[v for _,v in o]
 def q(s,b,w,k,S_,a,B,q):
  s.N+=1
  if s.N>s.B:raise X
  z=V(b,w,k,S_)
  if z>=B:return B
  if z>a:a=z
  if q<=0:return a
  c=G(b,w,k,S_)
  if not c:return a
  for v in c:
   x,y,n=Y(b,w,k,S_,v);r=-s.q(x,y,n,1-S_,-B,-a,q-1)
   if r>=B:return B
   if r>a:a=r
  return a
 def n(s,b,w,k,S_,d,a,B,p):
  s.N+=1
  if s.N>s.B:raise X
  if d<=0:return s.q(b,w,k,S_,a,B,8)
  y=(b,w,k,S_);t=s.t.get(y);T_=None
  if t and t[0]>=d:
   _,f,r,T_=t
   if f==0:return r
   if f==1 and r>a:a=r
   elif f==-1 and r<B:B=r
   if a>=B:return r
  m=M(b,w,k,S_)
  if not m:return -E+p
  m=s.O(m,T_,S_,p,k);A_=a;B_=-E;W=m[0];h=s.H[S_]
  for i,v in enumerate(m):
   x,y,n=Y(b,w,k,S_,v)
   if i==0:r=-s.n(x,y,n,1-S_,d-1,-B,-a,p+1)
   else:
    L=0
    if not v[2]and d>=3 and i>=3:L=1+(1 if i>=6 and d>=5 else 0)
    r=-s.n(x,y,n,1-S_,d-1-L,-a-1,-a,p+1)
    if L and r>a:r=-s.n(x,y,n,1-S_,d-1,-a-1,-a,p+1)
    if a<r<B:r=-s.n(x,y,n,1-S_,d-1,-B,-a,p+1)
   if r>B_:B_=r;W=v
   if r>a:a=r
   if a>=B:
    if not v[2]:
     s.K[p]=v;q=v[0]*64+v[1];h[q]=h.get(q,0)+d*d
    break
  if len(s.t)>2e5:s.t.clear()
  s.t[y]=(d,(B_>=B)-(B_<=A_),B_,W)
  return B_
 def r(s,b,w,k,S_):
  m=M(b,w,k,S_)
  if len(m)==1:return m[0]
  z=m[0]
  for d in range(2,15,2):
   s.N=0;a=-E;B=E;C_=z;E_=-E
   try:
    m=s.O(m,z,S_,0,k)
    for i,v in enumerate(m):
     x,y,n=Y(b,w,k,S_,v)
     if i==0:r=-s.n(x,y,n,1-S_,d-1,-B,-a,1)
     else:
      r=-s.n(x,y,n,1-S_,d-1,-a-1,-a,1)
      if a<r<B:r=-s.n(x,y,n,1-S_,d-1,-B,-a,1)
     if r>E_:E_=r;C_=v
     if r>a:a=r
    z=C_
   except X:break
  return z
def o(p,y):
 try:
  with u.urlopen(U+p,j.dumps(y).encode())as r:return j.load(r)
 except Exception:exit(p)
R_=R(20000)
while 1:
 g=o("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,S_=P(g["position"]);m="".join("abcdefgh"[q&7]+str((q>>3)+1)for q in R_.r(b,w,k,S_)[3])
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=o("/move",{"game":g["game"],"move":m})

