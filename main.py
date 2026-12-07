import json as j,os,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")
E=1e5
L=0xfefefefefefefefe
A=[8,4,8,14,22,32,44,0]
F=[-4,1,4,4,4,4,1,-4]
Z=[A[i>>3]+F[i&7]+6*(i in(0,2,4))for i in range(64)]
C=[12-abs(2*f-7)-abs(2*r-7)+6*((r*8+f)in(0,9,54,63))for r in range(8)for f in range(8)]
I={1<<i:i for i in range(64)}
D_=((1,1),(1,-1),(-1,1),(-1,-1))
J=[[(1<<(m:=q+8*d+g),1<<(t:=2*m-q),t,d)for d,g in D_ if 0<=(q>>3)+2*d<8 and 0<=(q&7)+2*g<8]for q in range(64)]
S=[[(1<<(q+8*d+g),q+8*d+g,d)for d,g in D_ if 0<=(q>>3)+d<8 and 0<=(q&7)+g<8]for q in range(64)]
def N(q):return f"{chr(97+(q&7))}{q//8+1}"
def W(s,t,g):return(1-g)*(t>=56,t<8)[s]
def P(p):
 q=p.split();s=q[0];b=w=k=0
 for i,c in enumerate(s):
  if c=='.':continue
  m=1<<((j:=i//4)*8+(i%4)*2+j%2)
  if c in 'bB':b|=m
  else:w|=m
  k|=m*(c in'BW')
 return b,w,k,q[1]=='w'
def D(b,w,k,s,q,g,p,c,o):
 n=(w,b)[s];v=b|w;f=0
 for m,l,t,d in J[q]:
  if(g or d==1-2*s)and(n&m)and not(v&l):
   f=1
   x,y=((b&~(1<<q))|l,w&~m)if s==0 else(b&~m,(w&~(1<<q))|l)
   z=(k&~(1<<q))|l*g
   if W(s,t,g):o.append((p[0],t,c|m,p+(t,),1))
   else:D(x,y,z,s,t,g,p+(t,),c|m,o)
 if not f and len(p)>1:o.append((p[0],q,c,p,0))
def G(b,w,k,s):
 o=[];t=(b,w)[s]
 while t:
  l=t&-t;t^=l;o0=I[l];D(b,w,k,s,o0,bool(k&l),(o0,),0,o)
 return o
def M(b,w,k,s):
 c=G(b,w,k,s)
 if c:return c
 o=[];t=(b,w)[s];v=b|w
 while t:
  l=t&-t;t^=l;q=I[l];g=bool(k&l)
  for n,t2,d in S[q]:
   if(g or d==1-2*s)and not(v&n):
    o.append((q,t2,0,(q,t2),W(s,t2,g)))
 return o
def Y(b,w,k,s,m):
 f,t,c,_,r=m;a,z=1<<f,1<<t
 x,y=((b&~a)|z,w&~c)if s==0 else(b&~c,(w&~a)|z)
 n=(k&~a)&~c
 if(k&a)or r:n|=z
 return x,y,n
def V(b,w,k,s):
 v=0;P=b&~k;Q=w&~k;x=b.bit_count();y=w.bit_count()
 u=w if x>y else b;T=I[(u or 1)&-(u or 1)]
 for t,g,a,c in((P,1,100,Z),(b&k,1,175,C),(Q,-1,100,Z[::-1]),(w&k,-1,175,C)):
  while t:
   l=t&-t;t^=l;q=I[l];v+=g*(a+c[q]-(x+y<8 and a>100 and(x-y)*g>0)*2*(abs(q//8-T//8)+abs(q%8-T%8)))
 v+=(x-y)*50//(x+y+2)+5-10*s
 v+=4*((b&(((b&L)<<7)|((b&(L>>1))<<9))).bit_count()-(w&(((w&(L>>1))>>7)|((w&L)>>9))).bit_count())
 return v*(1-2*s)
class X(Exception):pass
class R:
 def __init__(s,B):s.B=B;s.N=0;s.t={};s.K=[0]*64;s.H=[{},{}]
 def O(s,m,t,S_,p):
  K=s.K[p];H=s.H[S_];o=[]
  for v in m:
   if v==t:z=1000000
   elif v[2]:z=10000+v[2].bit_count()*100
   elif v[4]:z=8000
   elif v==K:z=5000
   else:z=H.get(v[0]*64+v[1],0)
   o.append((-z,v))
  o.sort();return[v for _,v in o]
 def q(s,b,w,k,S_,a,B,q):
  s.N+=1
  if s.N>s.B:raise X
  c=G(b,w,k,S_)
  if not c or q<=0:return V(b,w,k,S_)
  for v in c:
   x,y,n=Y(b,w,k,S_,v);r=-s.q(x,y,n,1-S_,-B,-a,q-1)
   if r>=B:return B
   if r>a:a=r
  return a
 def n(s,b,w,k,S_,d,a,B,p):
  if d<=0:return s.q(b,w,k,S_,a,B,8)
  s.N+=1
  if s.N>s.B:raise X
  Y_=(b,w,k,S_);t=s.t.get(Y_);T_=t and t[3]
  if t and t[0]>=d:
   _,f,r,_=t
   if f==0:return r
   if f==1 and r>a:a=r
   elif f==-1 and r<B:B=r
   if a>=B:return r
  m=M(b,w,k,S_)
  if not m:return -E+p
  m=s.O(m,T_,S_,p);A_=a;B_=-E;W=m[0];h=s.H[S_];e=len(m)<2 and p<16
  for i,v in enumerate(m):
   x,y,n=Y(b,w,k,S_,v)
   R_=d-2 if i>2 and d>2 and not(v[2]or v[4])else d-1+e
   r=-s.n(x,y,n,1-S_,R_,-a-1 if i else -B,-a,p+1)
   if i and r>a and(R_==d-2 or r<B):r=-s.n(x,y,n,1-S_,d-1+e,-B,-a,p+1)
   if r>B_:B_=r;W=v
   if r>a:a=r
   if a>=B:
    if not v[2]:
     s.K[p]=v;q=v[0]*64+v[1];h[q]=h.get(q,0)+d*d
    break
  if not t or d>=t[0]:s.t[Y_]=(d,(B_>=B)-(B_<=A_),B_,W)
  return B_
 def r(s,b,w,k,S_):
  if len(s.t)>1e5:s.t.clear()
  m=M(b,w,k,S_)
  if len(m)==1:return m[0]
  z=m[0];e=0;y=(b,w,k,S_);s.N=0
  for d in range(1,20):
   a,B=(-E,E)if d<3 else(e-60,e+60)
   try:
    e=s.n(b,w,k,S_,d,a,B,0)
    if d>2 and(e<=a or e>=B):e=s.n(b,w,k,S_,d,-E,E,0)
    z=s.t[y][3]
   except X:break
  return z
def o(p,y):
 try:return j.load(u.urlopen(U+p,j.dumps(y).encode()))
 except Exception:exit(p)
R_=R(24000)
while(g:=o("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  b,w,k,S_=P(g["position"]);m="".join(map(N,R_.r(b,w,k,S_)[3]))
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=o("/move",{"game":g["game"],"move":m})
