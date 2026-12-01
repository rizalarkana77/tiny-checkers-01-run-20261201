# Tiny checkers engine for make.fun - fresh implementation
import os,json,urllib.request as H
E=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
CAP=15000
XY=[];NB=[];HP=[]
def at(f,r):return r*4+f//2 if 0<=f<8 and 0<=r<8 else-1
for i in range(32):
 r,k=divmod(i,4);f=2*k+(r&1);XY.append((f,r));a=[];b=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  a.append(at(f+df,r+dr));u,v=f+2*df,r+2*dr
  b.append((at(f+df,r+dr),at(u,v))if 0<=u<8 and 0<=v<8 else None)
 NB.append(a);HP.append(b)
SQ=[chr(97+f)+str(r+1)for f,r in XY]
MP=[-4,5,5,5,4,9,9,0,4,13,13,13,13,18,18,9,15,24,24,24,26,31,31,22,30,39,39,39,0,5,5,-4]
KP=[0]*8+[0,8,8,0]*4+[0]*8
def sc(bd):
 m=p=n=0
 for i,c in enumerate(bd):
  if c=='.':continue
  n+=1
  if c=='b':m+=100;p+=MP[i]
  elif c=='B':m+=185;p+=KP[i]
  elif c=='w':m-=100;p-=MP[31-i]
  else:m-=185;p-=KP[31-i]
 return m+m*(24-n)//16+p
def wy(c):return(0,1,2,3)if c.isupper()else((0,1)if c=='b'else(2,3))
def mn(c,s):return c in('bB'if s=='b'else'wW')
def en(c,s):return c in('wW'if s=='b'else'bB')
def crn(c,i):return(c=='b'and XY[i][1]==7)or(c=='w'and XY[i][1]==0)
def op(s):return'w'if s=='b'else'b'
def jf(bd,i,s,path,acc):
 c=bd[i];x=0
 for d in wy(c):
  h=HP[i][d]
  if h:
   m,l=h
   if en(bd[m],s)and bd[l]=='.':
    x=1;n=bd[:];n[i]='.';n[m]='.';n[l]=c
    if crn(c,l):acc.append(path+(l,))
    else:jf(n,l,s,path+(l,),acc)
 if not x and len(path)>1:acc.append(path)
def ac(bd,s):
 a=[]
 for i in range(32):
  if mn(bd[i],s):jf(bd,i,s,(i,),a)
 return a
def lm(bd,s):
 c=ac(bd,s)
 if c:return c
 a=[]
 for i in range(32):
  if mn(bd[i],s):
   for d in wy(bd[i]):
    t=NB[i][d]
    if t>=0 and bd[t]=='.':a.append((i,t))
 return a
def md(a,c):
 fa,ra=XY[a];fc,rc=XY[c];return(ra+rc)//2*4+((fa+fc)//2)//2
def dm(bd,mv):
 n=bd[:];c=n[mv[0]];n[mv[0]]='.'
 for a,c2 in zip(mv,mv[1:]):
  if abs(XY[c2][0]-XY[a][0])==2:n[md(a,c2)]='.'
 n[mv[-1]]=c.upper()if crn(c,mv[-1])else c
 return n
ND=0;TB={}
class Stop(Exception):pass
def rk(bd,ms,tm):
 def k(m):
  v=10**6 if m==tm else 0
  for a,c in zip(m,m[1:]):
   if abs(XY[c][0]-XY[a][0])==2:v+=300 if bd[md(a,c)].isupper()else 100
  if crn(bd[m[0]],m[-1]):v+=50
  return-v
 return sorted(ms,key=k)
def qc(bd,s,al,be,ply):
 global ND;ND+=1
 if ND>CAP:raise Stop
 ms=ac(bd,s)
 if not ms or ply>40:
  e=sc(bd);return e if s=='b'else-e
 best=-10**9
 for m in rk(bd,ms,None):
  v=-qc(dm(bd,m),op(s),-be,-al,ply+1)
  if v>best:best=v
  if v>al:al=v
  if al>=be:break
 return best
def se(bd,s,depth,al,be,ply):
 global ND;ND+=1
 if ND>CAP:raise Stop
 if depth<=0:return qc(bd,s,al,be,ply)
 key=''.join(bd)+s;e=TB.get(key);tm=None
 if e:
  tm=e[3]
  if e[0]>=depth:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]<=al:return e[1]
   if e[2]==2 and e[1]>=be:return e[1]
 ms=lm(bd,s)
 if not ms:return-100000+ply
 best=-10**9;bm=ms[0];a0=al
 for m in rk(bd,ms,tm):
  v=-se(dm(bd,m),op(s),depth-1,-be,-al,ply+1)
  if v>best:best=v;bm=m
  if v>al:al=v
  if al>=be:break
 TB[key]=(depth,best,0 if a0<best<be else(1 if best<=a0 else 2),bm)
 return best
def ch(pos,legal):
 p0,side=pos.split()[:2];bd=list(p0);ms=lm(bd,side)
 mp={''.join(SQ[x]for x in m):m for m in ms}
 if legal:
  pool=[mp[s]for s in legal if s in mp]
  if not pool:return legal[0]
  ms=pool
 if len(ms)==1:return''.join(SQ[x]for x in ms[0])
 global ND;ND=0;TB.clear();bm=ms[0]
 try:
  for depth in range(1,65):
   al=-10**9;cur=bm;bv=-10**9
   for m in rk(bd,ms,bm):
    v=-se(dm(bd,m),op(side),depth-1,-10**9,-al,1)
    if v>bv:bv=v;cur=m
    if v>al:al=v
   bm=cur
   if ND>CAP:break
 except Stop:pass
 return''.join(SQ[x]for x in bm)
def ce(path,obj):
 q=H.Request(E+path,json.dumps(obj).encode(),{'Content-Type':'application/json'})
 with H.urlopen(q,timeout=30)as r:return json.loads(r.read())
def go():
 g=ce('/game',{})
 for _ in range(9999):
  if g.get('status')=='done':return
  if g.get('status')=='your_move':
   g=ce('/move',{'game':g['game'],'move':ch(g['position'],g.get('legal_moves'))})
  else:g=ce('/game',{})
go()
