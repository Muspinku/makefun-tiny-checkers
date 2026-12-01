import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
R=[i>>2 for i in range(32)];F=[(i&3)*2+(i>>2&1) for i in range(32)]
NM=["abcdefgh"[F[i]]+str(R[i]+1)for i in range(32)]
ST=[[-1]*4 for _ in range(32)];JM=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d,(dr,df)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,f=R[s]+dr,F[s]+df
  if 0<=r<8 and 0<=f<8:ST[s][d]=r*4+(f>>1)
  r2,f2=R[s]+2*dr,F[s]+2*df
  if 0<=r2<8 and 0<=f2<8:JM[s][d]=r2*4+(f2>>1)
MV=[];KV=[]
for q in range(32):
 r,f=R[q],F[q];a=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:a+=3
 if f==0 or f==7:a-=1
 if r==0:a+=8 if f in(2,6)else 4 if f==4 else 0
 MV.append(100+a);KV.append(175+3*(min(f,7-f)+min(r,7-r))-6)
def gen(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cap=[]
 def jmp(a,p,k,oc2,th2,tk,pth):
  an=False
  for d in range(4):
   if not k and((s==0 and d>1)or(s==1 and d<2)):continue
   l=JM[p][d]
   if l<0 or oc2>>l&1:continue
   m=ST[p][d]
   if not th2>>m&1:continue
   an=True
   if not k and((s==0 and l>=28)or(s==1 and l<4)):cap.append((a,l,tk|1<<m,pth+[l],1))
   else:jmp(a,l,k,oc2&~(1<<m),th2&~(1<<m),tk|1<<m,pth+[l])
  if not an and tk:cap.append((a,p,tk,pth,0))
 x=us
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;jmp(q,q,K>>q&1,oc&~(1<<q),th,0,[q])
 if cap:return cap
 mv=[];x=us
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;k=K>>q&1
  for d in range(4):
   if not k and((s==0 and d>1)or(s==1 and d<2)):continue
   t=ST[q][d]
   if t>=0 and not oc>>t&1:mv.append((q,t,0,[q,t],1 if not k and((s==0 and t>=28)or(s==1 and t<4))else 0))
 return mv
def mk(B,W,K,s,m):
 f,t,c,_,cr=m
 if s==0:B=B&~(1<<f)|1<<t;W&=~c
 else:W=W&~(1<<f)|1<<t;B&=~c
 k=K>>f&1;K=K&~(1<<f)&~(1<<t)&~c
 if k or cr:K|=1<<t
 return B,W,K
def ev(B,W,K,s):
 m=p=0;x=B
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l
  if K>>q&1:m+=175;p+=KV[q]
  else:m+=100;p+=MV[q]
 x=W
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l
  if K>>q&1:m-=175;p-=KV[q^31]
  else:m-=100;p-=MV[q^31]
 v=m+p+m*(24-(B|W).bit_count())//96
 return v if s==0 else -v
TT={};HS=[0]*1024;ND=[0];LIM=10000
class AB(Exception):pass
def cv(c,K):
 v=0
 while c:
  l=c&-c;q=l.bit_length()-1;c^=l;v+=175 if K>>q&1 else 100
 return v
def sr(B,W,K,s,d,a,b,q):
 ND[0]+=1
 if ND[0]>LIM:raise AB
 if q>=40:return 0
 mv=gen(B,W,K,s)
 if not mv:return-9999
 key=(B,W,K,s,q);e=TT.get(key)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:b=min(b,e[2])
  if a>=b:return e[2]
 if d<=0 and not mv[0][2]:return ev(B,W,K,s)
 bm=mv[0]
 if e:bm=e[3]
 mv.sort(key=lambda m:(m==bm,-cv(m[2],K),-m[4],-HS[m[0]*32+m[1]]))
 bs=-10**9;fl=2
 for m in mv:
  nb,nw,nk=mk(B,W,K,s,m)
  sc=-sr(nb,nw,nk,1-s,d-1,-b,-a,0 if m[2]else q+1)
  if sc>bs:bs=sc;bm=m
  if sc>a:a=sc
  if a>=b:
   if not m[2]:HS[m[0]*32+m[1]]+=d*d+1
   fl=1;break
 TT[key]=(d,fl,bs,bm)
 return bs
def best(B,W,K,s,mv,q):
 if len(mv)==1:return mv[0]
 ND[0]=0;TT.clear();bm=mv[0]
 for d in range(1,13):
  try:
   mv.sort(key=lambda m:(m==bm,-cv(m[2],K),-m[4],-HS[m[0]*32+m[1]]))
   bs=-10**9;a=-10**9;cb=mv[0]
   for m in mv:
    nb,nw,nk=mk(B,W,K,s,m);sc=-sr(nb,nw,nk,1-s,d-1,-10**9,-a,0 if m[2]else q+1)
    if sc>bs:bs=sc;cb=m
    if sc>a:a=sc
   bm=cb
  except AB:break
 return bm
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g["status"]=="your_move":
  s32,sd,nc=g["position"].split();B=W=K=0
  for i,ch in enumerate(s32):
   if ch=='.':continue
   if ch in'bB':B|=1<<i
   else:W|=1<<i
   if ch.isupper():K|=1<<i
  s=0 if sd=='b'else 1;mv=gen(B,W,K,s)
  g=post("/move",{"game":g["game"],"move":''.join(NM[q]for q in best(B,W,K,s,mv,int(nc))[3])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
