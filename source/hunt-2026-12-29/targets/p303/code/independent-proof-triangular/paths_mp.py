# types B and C< (and all others) along the section-6 paths in 60-digit arithmetic, cusp coordinates (lambda,s1,s2)
from mpmath import mp, mpf, sqrt, atan2, asin, acos, cos, pi
import random
mp.dps=60; random.seed(7)
def data(c):
    l,s1,s2=c; s0=-s1*s2/(s1+s2); V=s0+s1+s2; q=-s0*s1*s2
    r=[sqrt(l*l+s*s) for s in (s0,s1,s2)]; a=[x*x for x in r]
    e1=sum(a); e2=a[0]*a[1]+a[1]*a[2]+a[0]*a[2]; se=r[0]*r[1]*r[2]; vM=e2/(2*se); kap=vM-(1-e1)**2/(8*se)
    bm=acos(max(kap,mpf(-1))) if kap<1 else None
    g=atan2(l*l*V+q,l**3)
    if bm is None: return r,e1,vM,V,None
    b1=g-asin(V) if V*V+l*l<1 else bm; b3=pi-g-asin(V) if V*V+9*l*l<1 else bm; b2=acos(min(vM,mpf(1)))
    return r,e1,vM,V,(bm,b1,b2,b3)
def typ(c,b):
    r,e1,vM,V,B=data(c); bm,b1,b2,b3=B
    if not (0<=b<=bm): return None
    if b<min(b1,b2): return 'A'
    if b1<b<b2: return 'B'
    if b2<b<b1: return 'D'
    if max(b1,b2)<b<b3: return 'C<' if e1<1 else 'C>'
    if b>b3: return 'E'
    return 'wall'
def bounds(T,c):
    bm,b1,b2,b3=data(c)[4]
    return {'A':(0,min(b1,b2)),'B':(b1,b2),'C<':(max(b1,b2),b3),'C>':(max(b1,b2),b3),'D':(b2,b1),'E':(b3,bm)}[T]
def tool(x,xs,N,ts):
    out=[]; n0=N(x)
    for t in ts:
        y=[(1-t)*a+t*b for a,b in zip(x,xs)]; nu=(1-t)*n0+t; k=nu/N(y); out.append([k*a for a in y])
    return out
Vf=lambda s:(s[0]**2+s[0]*s[1]+s[1]**2)/(s[0]+s[1])
two=mpf(2)/3; star=[mpf(0),two,two]
ts=[mpf(k)/20 for k in range(20)]+[1-mpf(10)**(-mpf(k)/2) for k in range(3,17)]
cnt={}; bad={}; endd={}
while min(cnt.get(k,0) for k in ('A','B','C<','C>','D','E'))<40:
    c=[mpf(random.uniform(0,.6))]+sorted(mpf(random.uniform(0,1)) for _ in range(2))
    d=data(c)
    if d[4] is None or d[0][2]>=1 or d[0][1]+d[0][2]>=1+d[0][0]: continue
    b=mpf(random.random())*d[4][0]; T=typ(c,b)
    if T in (None,'wall') or cnt.get(T,0)>=80: continue
    lo,hi=bounds(T,c); u=(b-lo)/(hi-lo)
    e=lambda c:sqrt(data(c)[1])
    if T=='A': P=tool(c,star,lambda c:max(data(c)[0][1]+data(c)[0][2]-data(c)[0][0],data(c)[2]),ts)
    elif T=='E': P=tool(c,star,lambda c:sqrt(data(c)[3]**2+9*c[0]**2),ts)
    elif T=='C<': P=tool(c,star,e,ts)
    elif T=='B':
        f=min(mpf(1),mpf('0.999')/e(c)); pre=[[a*(1+(f-1)*mpf(k)/20) for a in c] for k in range(21)]; P=pre+tool(pre[-1],star,e,ts)
    elif T=='C>':
        y=c[0]**2/(1-Vf(c[1:])**2); P=[[sqrt((1-Vf(s)**2)*y)]+s for s in tool(c[1:],star[1:],Vf,ts)]
    elif T=='D':
        t1=1/sqrt(Vf(c[1:])**2+c[0]**2); pre=[[a*(1+(t1-1)*mpf(k)/20) for a in c] for k in range(21)]
        P=pre+[[sqrt(1-Vf(s)**2)]+s for s in tool(pre[-1][1:],star[1:],Vf,ts)]
    ok=True
    for x in P:
        if data(x)[4] is None: ok=False; print('S<=0',T); break
        lo,hi=bounds(T,x); bt=lo+u*(hi-lo)
        if not hi>lo or typ(x,bt)!=T:
            ok=False; print(T,[float(v) for v in x],float(hi-lo),typ(x,bt)); break
    cnt[T]=cnt.get(T,0)+1; bad[T]=bad.get(T,0)+(not ok)
    endd[T]=max(endd.get(T,0),float(sum(abs(a-b) for a,b in zip(P[-1],star))+bt))
print('paths',cnt); print('failures',bad); print('end distance',endd)
