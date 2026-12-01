import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
S=[[(r+1)*4+((f-1)>>1)if r<7 and f>0 else -1,(r+1)*4+((f+1)>>1)if r<7 and f<7 else -1,(r-1)*4+((f-1)>>1)if r>0 and f>0 else -1,(r-1)*4+((f+1)>>1)if r>0 and f<7 else -1]for r in range(8)for f in range(8)if(r+f)%2==0]
J=[[(S[S[q][d]][d]if S[q][d]>=0 else -1)for d in range(4)]for q in range(32)]
DR=((0,1),(2,3),(0,1,2,3))
PM=(-2,8,4,8,0,0,0,-2,1,7,7,3,6,10,10,4,8,14,14,10,15,19,19,13,20,22,22,22,0,0,0,-2)
PK=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
KV=250;NB=8000;N=[0,0,0];D={};H=[0]*2048;KL=[0]*100;I=100000
def jmp(q,kg,oc,th,tk,fr,o,sd):
 a=0
 for d in DR[2 if kg else sd]:
  l=J[q][d]
  if l<0 or oc>>l&1:continue
  m=S[q][d]
  if not th>>m&1:continue
  a=1;t=tk|1<<m
  if not kg and(l>27 if sd==0 else l<4):o.append(fr|l<<5|t<<10)
  else:jmp(l,kg,oc&~(1<<m),th&~(1<<m),t,fr,o,sd)
 if not a and tk:o.append(fr|q<<5|tk<<10)
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=us|th;o=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;jmp(q,K>>q&1,oc&~l,th,0,q,o,sd)
 if o:return o
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1
  for d in DR[2 if kg else sd]:
   t=S[q][d]
   if t>=0 and not oc>>t&1:o.append(q|t<<5)
 return o
def ev(B,W,K,sd):
 mt=ps=pc=0
 for m,g in((B,1),(W,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;pc+=1
   if K>>q&1:mt+=g*KV;ps+=g*(PK[q]if g>0 else PK[31-q])
   else:mt+=g*100;ps+=g*(PM[q]if g>0 else PM[31-q])
 s=mt+ps+mt*(24-pc)//96
 return s if sd==0 else -s
def mk(B,W,K,sd,mv):
 f=mv&31;t=mv>>5&31;tk=mv>>10
 if sd==0:B=B^(1<<f)|(1<<t);W&=~tk
 else:W=W^(1<<f)|(1<<t);B&=~tk
 k=K&~tk
 if K>>f&1:k=k^(1<<f)|(1<<t)
 elif t>27 if sd==0 else t<4:k|=1<<t
 return B,W,k
def sr(B,W,K,sd,d,al,be,pl,qt,gp):
 N[0]+=1
 if N[1]and N[0]>=N[1]:N[2]=1;return 0
 if qt>=40:return 0
 ms=gen(B,W,K,sd)
 if not ms:return -I+pl
 if gp>=400:return 0
 cp=ms[0]>>10
 if pl>=100 or d<=0 and not cp:return ev(B,W,K,sd)
 kk=B|W<<32|K<<64|sd<<96|(qt<<97 if qt>30 else 0)
 e=D.get(kk);tm=-1
 if e and e[0]>=d:
  s=e[1];s=s-pl if s>I-200 else s+pl if s<-I+200 else s
  if e[2]==1 or e[2]==2 and s>=be or e[2]==3 and s<=al:return s
  tm=e[3]
 def ok(mv):
  if mv==tm:return 1<<30
  c=mv>>10;f=mv&31;t=mv>>5&31;kg=K>>f&1
  if c:return(1<<28)+c.bit_count()+(c&K).bit_count()*3+(4 if not kg and(t>27 if sd==0 else t<4)else 0)
  if not kg and(t>27 if sd==0 else t<4):return 1<<27
  if mv==KL[pl]:return 1<<26
  return H[sd*1024+(mv&1023)]
 ms.sort(key=ok,reverse=True)
 a0=al;bs=-I-1;bm=ms[0]
 for mv in ms:
  B2,W2,K2=mk(B,W,K,sd,mv)
  sc=-sr(B2,W2,K2,1-sd,d-1,-be,-al,pl+1,0 if mv>>10 else qt+1,gp+1)
  if N[2]:return 0
  if sc>bs:bs=sc;bm=mv
  if sc>al:al=sc
  if al>=be:
   if not mv>>10:KL[pl]=mv;H[sd*1024+(mv&1023)]+=d*d+1
   break
 ss=bs+pl if bs>I-200 else bs-pl if bs<-I+200 else bs
 D[kk]=(d,ss,3 if bs<=a0 else 2 if bs>=be else 1,bm)
 if len(D)>300000:D.clear()
 return bs
def root(B,W,K,sd,lg,qt,gp):
 if len(lg)==1:return lg[0][0]
 for d in range(1,13):
  N[0]=0;N[2]=0;N[1]=0 if d==1 else NB;al=-I-1
  for r in lg:
   B2,W2,K2=mk(B,W,K,sd,r[1])
   r[2]=-sr(B2,W2,K2,1-sd,d-1,-I-1,-al,1,0 if r[1]>>10 else qt+1,gp+1)
   if N[2]:break
   if r[2]>al:al=r[2]
  if N[2]:break
  lg.sort(key=lambda x:-x[2])
  if lg[0][2]>=I-200:break
 return lg[0][0]
def cv(t):
 q=[(ord(t[i+1])-49)*4+((ord(t[i])-97)>>1)for i in range(0,len(t),2)]
 tk=0
 for a,b in zip(q,q[1:]):
  ra=a>>2;rb=b>>2
  if abs(ra-rb)==2:
   fa=(a&3)*2+(ra&1);fb=(b&3)*2+(rb&1);r=(ra+rb)//2;f=(fa+fb)//2;tk|=1<<(r*4+(f>>1))
 return q[0]|q[-1]<<5|tk<<10
def choose(g):
 p=g["position"].split();B=W=K=0
 for i,ch in enumerate(p[0]):
  if ch!='.':
   b=1<<i
   if ch in'bB':B|=b
   else:W|=b
   if ch.isupper():K|=b
 return root(B,W,K,p[1]!='b',[[t,cv(t),0]for t in g["legal_moves"]],int(p[2]),g["plies"])
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode())
 with u.urlopen(r)as x:return json.load(x)
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g)})
main()
