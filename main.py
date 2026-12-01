import os,json,urllib.request as u
RC=[(r,2*k+(r&1))for r in range(8)for k in range(4)]
def A(r,c):
 return r*4+(c-(r&1))//2 if 0<=r<8 and 0<=c<8 and(r+c)%2==0 else-1
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for s,(r,c)in enumerate(RC):
 for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1)):
  t=A(r+dr,c+dc)
  if t>=0:S[s].append((t,dr))
  m=A(r+dr,c+dc);l=A(r+2*dr,c+2*dc)
  if m>=0 and l>=0:J[s].append((m,l,dr))
def G(b,s):
 me=(1,2)if s=='b'else(3,4);fo=(3,4)if s=='b'else(1,2);fw=1 if s=='b'else-1;C=[]
 def j(q,p,pa):
  k=p in(2,4);a=0
  for m,l,dr in J[q]:
   if b[m] in fo and not b[l] and(k or dr==fw):
    a=1;z=b[m];b[m]=0;b[l]=p;b[q]=0;r=RC[l][0]
    if(p==1 and r==7)or(p==3 and r==0):C.append(pa+[l])
    else:j(l,p,pa+[l])
    b[q]=p;b[l]=0;b[m]=z
  if not a and len(pa)>1:C.append(pa)
 for q,p in enumerate(b):
  if p in me:j(q,p,[q])
 if C:return C
 Q=[]
 for q,p in enumerate(b):
  if p in me:
   k=p in(2,4)
   for t,dr in S[q]:
    if not b[t] and(k or dr==fw):Q.append([q,t])
 return Q
def P(b,m):
 p=b[m[0]];c=[]
 for i in range(len(m)-1):
  r1,c1=RC[m[i]];r2,c2=RC[m[i+1]]
  if abs(r2-r1)==2:
   x=A((r1+r2)//2,(c1+c2)//2);c.append((x,b[x]));b[x]=0
 b[m[0]]=0;o=p;r=RC[m[-1]][0]
 if p==1 and r==7:p=2
 elif p==3 and r==0:p=4
 b[m[-1]]=p;return p,m[0],m[-1],c,o
def U(b,v):
 p,f,t,c,o=v;b[t]=0;b[f]=o
 for x,z in c:b[x]=z
def E(b,s):
 t=0;n=0
 for q,p in enumerate(b):
  if p:
   n+=1;r,c=RC[q]
   if p==1:v=100+r*8+(6 if r==0 else 0)
   elif p==3:v=100+(7-r)*8+(6 if r==7 else 0)
   else:v=300+12-abs(2*r-7)-abs(2*c-7)
   t+=v if p<3 else-v
 if s=='w':t=-t
 return t+t//4 if n<=10 else t
def K(x,s,t,b):
 return-(x==t)*100000-(abs(RC[x[1]][0]-RC[x[0]][0])==2)*300-len(x)*50-((s=='b' and RC[x[-1]][0]==7 and b[x[0]]==1)or(s=='w' and RC[x[-1]][0]==0 and b[x[0]]==3))*500
N=0;B=6000;T={};M=10000
class X(Exception):pass
def V(b,s,d,a,e,p):
 global N
 N+=1
 if N>B:raise X
 m=G(b,s)
 if not m:return-M+p
 if d<=0:
  c=[x for x in m if abs(RC[x[1]][0]-RC[x[0]][0])==2]
  if not c:return E(b,s)
  m=c;d=0
 else:d-=1
 f='w' if s=='b'else'b';k=bytes(b)+s.encode();t=T.get(k)
 m.sort(key=lambda x:K(x,s,t,b));y=None
 for x in m:
  v=P(b,x)
  try:z=-V(b,f,d,-e,-a,p+1)
  finally:U(b,v)
  if z>a:
   a=z;y=x
   if a>=e:break
 if y is not None:
  if len(T)>100000:T.clear()
  T[k]=y
 return a
def H(b,s):
 global N
 m=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 f='w' if s=='b'else'b';z=m[0];d=1
 m.sort(key=lambda x:K(x,s,None,b))
 while d<=12:
  N=0
  try:
   a=-10**9;e=10**9;y=None
   for x in m:
    v=P(b,x)
    try:w=-V(b,f,d-1,-e,-a,1)
    finally:U(b,v)
    if w>a:a=w;y=x
   if y is not None:
    z=y;m.remove(z);m.insert(0,z)
   d+=1
  except X:break
 return z
def D(o):
 z=o.split();q={'.':0,'b':1,'B':2,'w':3,'W':4}
 return[q[c]for c in z[0]],z[1]
def O(o):
 try:
  q=u.Request(os.environ['MAKEFUN_ENV_URL']+o[0],data=json.dumps(o[1]).encode(),headers={'Content-Type':'application/json'})
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:
  try:
   y=e.read();return json.loads(y)if y else{'error':str(e)}
  except Exception:return{'error':str(e)}
if __name__=='__main__':
 while 1:
  g=O(('/game',{}))
  if g.get('status')!='your_move':break
  while g.get('status')=='your_move':
   try:
    b,_=D(g['position']);v=H(b,g.get('colour','b'))
    w=''.join(chr(97+RC[q][1])+str(RC[q][0]+1)for q in v)if v else g['legal_moves'][0]
   except Exception:
    try:w=g['legal_moves'][0]
    except Exception:w=None
   if not w:
    O(('/resign',{'game':g['game']}));break
   r=O(('/move',{'game':g['game'],'move':w}))
   if r.get('status')not in('your_move','over'):
    try:w2=g['legal_moves'][0]
    except Exception:w2=None
    if w2:r=O(('/move',{'game':g['game'],'move':w2}))
    if r.get('status')not in('your_move','over'):
     O(('/resign',{'game':g['game']}));break
   g=r
