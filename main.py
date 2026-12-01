# Tiny checkers engine - make.fun entry
import os,json,urllib.request as R
U=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
FR=[];ST=[];JU=[]
def ix(a,b):return b*4+a//2 if 0<=a<8 and 0<=b<8 else -1
for i in range(32):
 r,k=divmod(i,4);f=2*k+(r&1);FR.append((f,r))
 s=[];j=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  a,b=f+df,r+dr;c,d=f+2*df,r+2*dr
  s.append(ix(a,b))
  j.append((ix(a,b),ix(c,d)) if 0<=c<8 and 0<=d<8 else None)
 ST.append(s);JU.append(j)
NM=[chr(97+f)+str(r+1)for f,r in FR]
PV=[-4,5,5,5,4,9,9,0,4,13,13,13,13,18,18,9,15,24,24,24,26,31,31,22,30,39,39,39,0,5,5,-4]
KV=[0]*8+[0,8,8,0]*4+[0]*8
def dirs(p):return(0,1,2,3)if p.isupper()else((0,1)if p=='b'else(2,3))
def own(p,s):return p in('bB'if s=='b'else'wW')
def cr(p,i):return(p=='b'and FR[i][1]==7)or(p=='w'and FR[i][1]==0)
def oth(s):return'w'if s=='b'else'b'
def cj(b,i,s,path,out):
 p=b[i];more=0
 for d in dirs(p):
  jm=JU[i][d]
  if jm:
   m,l=jm;q=b[m]
   if q!='.'and q in('wW'if s=='b'else'bB')and b[l]=='.':
    more=1;nb=b[:];nb[i]='.';nb[m]='.';nb[l]=p
    if cr(p,l):out.append(path+(l,))
    else:cj(nb,l,s,path+(l,),out)
 if not more and len(path)>1:out.append(path)
def caps(b,s):
 out=[]
 for i in range(32):
  if own(b[i],s):cj(b,i,s,(i,),out)
 return out
def moves(b,s):
 c=caps(b,s)
 if c:return c
 out=[]
 for i in range(32):
  p=b[i]
  if own(p,s):
   for d in dirs(p):
    t=ST[i][d]
    if t>=0 and b[t]=='.':out.append((i,t))
 return out
def mid(a,c):
 fa,ra=FR[a];fc,rc=FR[c];return(ra+rc)//2*4+((fa+fc)//2)//2
def apply(b,mv):
 nb=b[:];p=nb[mv[0]];nb[mv[0]]='.'
 for a,c in zip(mv,mv[1:]):
  if abs(FR[c][0]-FR[a][0])==2:nb[mid(a,c)]='.'
 nb[mv[-1]]=p
 if cr(p,mv[-1]):nb[mv[-1]]=p.upper()
 return nb
def ev(b):
 mat=0;pst=0;n=0
 for i,p in enumerate(b):
  if p=='.':continue
  n+=1
  if p=='b':mat+=100;pst+=PV[i]
  elif p=='B':mat+=185;pst+=KV[i]
  elif p=='w':mat-=100;pst-=PV[31-i]
  else:mat-=185;pst-=KV[31-i]
 return mat+mat*(24-n)//16+pst
N=0;LIM=15000;TT={}
class TO(Exception):pass
def order(b,ms,tm):
 def sc(m):
  v=10**6 if m==tm else 0
  for a,c in zip(m,m[1:]):
   if abs(FR[c][0]-FR[a][0])==2:v+=300 if b[mid(a,c)].isupper()else 100
  if cr(b[m[0]],m[-1]):v+=50
  return-v
 return sorted(ms,key=sc)
def qs(b,s,al,be,ply):
 global N;N+=1
 if N>LIM:raise TO
 ms=caps(b,s)
 if not ms or ply>40:
  e=ev(b);return e if s=='b'else-e
 best=-10**9
 for m in order(b,ms,None):
  v=-qs(apply(b,m),oth(s),-be,-al,ply+1)
  if v>best:best=v
  if v>al:al=v
  if al>=be:break
 return best
def sr(b,s,depth,al,be,ply):
 global N;N+=1
 if N>LIM:raise TO
 if depth<=0:return qs(b,s,al,be,ply)
 key=''.join(b)+s;ent=TT.get(key);tm=None
 if ent:
  tm=ent[3]
  if ent[0]>=depth:
   if ent[2]==0:return ent[1]
   if ent[2]==1 and ent[1]<=al:return ent[1]
   if ent[2]==2 and ent[1]>=be:return ent[1]
 ms=moves(b,s)
 if not ms:return-100000+ply
 best=-10**9;bm=ms[0];a0=al
 for m in order(b,ms,tm):
  v=-sr(apply(b,m),oth(s),depth-1,-be,-al,ply+1)
  if v>best:best=v;bm=m
  if v>al:al=v
  if al>=be:break
 TT[key]=(depth,best,0 if a0<best<be else(1 if best<=a0 else 2),bm)
 return best
def pick(pos,legal):
 p0,side,_=pos.split();b=list(p0)
 ms=moves(b,side)
 strs={''.join(NM[x]for x in m):m for m in ms}
 if legal:
  cand=[strs[s]for s in legal if s in strs]
  if not cand:return legal[0]
  ms=cand
 if len(ms)==1:return''.join(NM[x]for x in ms[0])
 global N;N=0;TT.clear()
 bm=ms[0]
 try:
  for depth in range(1,65):
   al=-10**9;cur=bm;bs=-10**9
   for m in order(b,ms,bm):
    v=-sr(apply(b,m),oth(side),depth-1,-10**9,-al,1)
    if v>bs:bs=v;cur=m
    if v>al:al=v
   bm=cur
   if N>LIM:break
 except TO:pass
 return''.join(NM[x]for x in bm)
def post(path,obj):
 req=R.Request(U+path,json.dumps(obj).encode(),{'Content-Type':'application/json'})
 with R.urlopen(req,timeout=30)as r:return json.loads(r.read())
def main():
 g=post('/game',{})
 for _ in range(9999):
  if g.get('status')=='done':return
  if g.get('status')=='your_move':
   g=post('/move',{'game':g['game'],'move':pick(g['position'],g.get('legal_moves'))})
  else:g=post('/game',{})
main()
