import os,json,urllib.request as u
M=4294967295
E=252645135
O=~E&M
A=0x1010101
H=A<<7
PM=[(0,2,5,9,14,20,28,40)[i//4]+(i//4+1 if i%4 in(1,2)else 0)for i in range(32)]
PK=[(0,2,4,6,6,4,2,0)[i//4]+(0,4,4,0)[i%4]for i in range(32)]
PR=PM[::-1]
KR=PK[::-1]
def NE(x):return((x&E&~H)<<4|(x&O&~H)<<5)&M
def NW(x):return((x&E&~A)<<3|(x&O&~A)<<4)&M
def SE(x):return((x&E&~H)>>4|(x&O&~H)>>3)&M
def SW(x):return((x&E&~A)>>5|(x&O&~A)>>4)&M
D=((NE,SW),(NW,SE),(SE,NW),(SW,NE))
F=(NE,NW,SE,SW)
ND=[0]
TT={}
RB=[0]
class Bud(Exception):pass
def cq(mn,mk,op,em,fw):
 return any((x:=d(pc)&op)and d(x)&em for pc,ds in((mn,fw),(mk,F))for d in ds)
def j(c,g,mn,mk,om,ok,fr,cp,pa,ou,bl,ds):
 em=~(mn|mk|om|ok)&M
 f=0
 for d in ds:
  a=d(c)&(om|ok)
  if a:
   b=d(a)&em
   if b:
    f=1
    i=b.bit_length()-1
    if g:nm,nk=mn,(mk^c)|b
    elif b&(15<<28 if bl else 15):
     ou.append((fr,i,cp|a,pa+(i,)))
     continue
    else:nm,nk=(mn^c)|b,mk
    j(b,g,nm,nk,om&~a,ok&~a,fr,cp|a,pa+(i,),ou,bl,ds)
 if not f and len(pa)>1:ou.append((fr,pa[-1],cp,pa))
def gen(bm,bk,wm,wk,bl):
 if bl:mn,mk,om,ok,fw=bm,bk,wm,wk,(NE,NW)
 else:mn,mk,om,ok,fw=wm,wk,bm,bk,(SE,SW)
 em=~(bm|bk|wm|wk)&M
 ou=[]
 if cq(mn,mk,om|ok,em,fw):
  for pc,g,ds in((mn,0,fw),(mk,1,F)):
   p=pc
   while p:
    b=p&-p
    p^=b
    s=b.bit_length()-1
    j(b,g,mn,mk,om,ok,s,0,(s,),ou,bl,ds)
  return ou
 md=D[:2] if bl else D[2:]
 for pc,ds in((mn,md),(mk,D)):
  for f,iv in ds:
   t=f(pc)&em
   while t:
    b=t&-t
    t^=b
    i=b.bit_length()-1
    s=iv(b).bit_length()-1
    ou.append((s,i,0,(s,i)))
 return ou
def mk(bm,bk,wm,wk,bl,f,t,cp,nc):
 a=1<<f;z=1<<t
 x,y=(bm,bk)if bl else(wm,wk)
 if x&a:
  x^=a
  if z&(15<<28 if bl else 15):y|=z
  else:x|=z
 else:y^=a;y|=z
 q=0 if cp else nc+1
 if bl:return x,y,wm&~cp,wk&~cp,q
 return bm&~cp,bk&~cp,x,y,q
def ps(x,t):
 s=0
 while x:
  b=x&-x
  x^=b
  s+=t[b.bit_length()-1]
 return s
def ev(bm,bk,wm,wk):
 a,b,c,e=bm.bit_count(),bk.bit_count(),wm.bit_count(),wk.bit_count()
 d=(a-c)*100+(b-e)*200
 return d+ps(bm,PM)-ps(wm,PR)+ps(bk,PK)-ps(wk,KR)+d*(24-a-b-c-e)//32
def sr(bm,bk,wm,wk,bl,d,a,b,nc,pl):
 ND[0]+=1
 if ND[0]>20000:raise Bud
 if nc>=40:return 0
 k=(bm,bk,wm,wk,bl,nc)
 e=TT.get(k)
 if e and e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=b)or(e[2]==2 and e[1]<=a)):return e[1]
 if d<=0:
  if bl:mn,kg,op,fw=bm,bk,wm|wk,(NE,NW)
  else:mn,kg,op,fw=wm,wk,bm|bk,(SE,SW)
  em=~(bm|bk|wm|wk)&M
  if not cq(mn,kg,op,em,fw):
   if not any(d(mn)&em for d in fw)and not any(d(kg)&em for d in F):return -99999+pl
   s=ev(bm,bk,wm,wk)
   return s if bl else -s
 mv=gen(bm,bk,wm,wk,bl)
 if not mv:return -99999+pl
 if e and e[3] in mv:
  mv.remove(e[3])
  mv.insert(0,e[3])
 elif mv[0][2]:
  mv.sort(key=lambda m:-m[2].bit_count())
 ao=a
 bs=-10**9
 bv=None
 for f,t,cp,pa in mv:
  nb,nk,nw,nx,nn=mk(bm,bk,wm,wk,bl,f,t,cp,nc)
  s=-sr(nb,nk,nw,nx,not bl,d-1,-b,-a,nn,pl+1)
  if s>bs:bs=s;bv=(f,t,cp,pa)
  if s>a:a=s
  if a>=b:break
 if pl==0:RB[0]=bv
 if d>0 and len(TT)<200000 and abs(bs)<99999-100:
  TT[k]=(d,bs,2 if bs<=ao else(1 if bs>=b else 0),bv)
 return bs
def think(bm,bk,wm,wk,bl,nc,mv):
 ND[0]=0
 RB[0]=mv[0]
 for d in range(1,30):
  try:sr(bm,bk,wm,wk,bl,d,-10**9,10**9,nc,0)
  except Bud:break
 return RB[0]
def choose(g):
 lg=g['legal_moves']
 if len(lg)==1:return lg[0]
 p=g['position'].split()
 B=[0,0,0,0]
 for i,ch in enumerate(p[0]):
  q='bBwW'.find(ch)
  if q+1:B[q]|=1<<i
 bm,bk,wm,wk=B
 bl=p[1]=='b'
 nc=int(p[2])
 mv=gen(bm,bk,wm,wk,bl)
 if not mv:return lg[0]
 b=mv[0] if len(mv)==1 else think(bm,bk,wm,wk,bl,nc,mv)
 s=''.join(chr(97+2*(i%4)+(i//4)%2)+str(i//4+1)for i in b[3])
 return s if s in lg else lg[0]
U=os.environ['MAKEFUN_ENV_URL']
def post(p,o):
 return json.load(u.urlopen(u.Request(U+p,json.dumps(o).encode(),{'Content-Type':'application/json'})))
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   try:
    g=post('/move',{'game':g['game'],'move':choose(g)})
   except Exception:
    try:post('/resign',{'game':g['game']})
    except Exception:pass
    break
if __name__=='__main__':main()
