# Section 8 (and Lemma 10Z(b)): zero count (8.2), |phi|>=1 on the circle, ||K||<=5, and "a zero of phi has a site with lambda|v-e|<=5".
# lambda = 10^60, c_0 = 1/32 (M=2), box side b=5..6, regions [0,b)^2 and L-shaped regions; resonant sites at corners/edges/interior,
# up to three exactly resonant sites, and levels at which the two zeros of v(.,y)-e coincide (critical levels in x).
import random, math, sys
from flint import acb, arb, acb_mat, ctx, arb_mat
ctx.prec=900
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
a_,b_=arb('1.3'),arb('0.6')
pi2=2*arb.pi()
def v(x,y): return (pi2*x).cos()+a_*(pi2*y).cos()+b_*(pi2*(x+y)).cos()
def vx(x,y): return -pi2*((pi2*x).sin()+b_*(pi2*(x+y)).sin())
def vy(x,y): return -pi2*(a_*(pi2*y).sin()+b_*(pi2*(x+y)).sin())
def vxx(x,y): return -pi2*pi2*((pi2*x).cos()+b_*(pi2*(x+y)).cos())
def vxy(x,y): return -pi2*pi2*(b_*(pi2*(x+y)).cos())
def mid(t):
    return arb(t.mid()) if isinstance(t,arb) else acb(t.real.mid(),t.imag.mid())
lam=arb(10)**60; L10=60
c0=1/32
om=[(arb(5).sqrt()-1)/2, arb(2).sqrt()-1]
def P(s): return arb(10)**(arb(s)*L10)
def solve3(ks,om,rnd):
    # v(T^k z)=e for three sites: Newton in (x,y,e)
    x,y=arb(rnd.random()),arb(rnd.random()); e=v(x+ks[0][0]*om[0],y+ks[0][1]*om[1])
    for it in range(60):
        F=[];J=[]
        for k in ks:
            X,Y=x+k[0]*om[0],y+k[1]*om[1]
            F.append(v(X,Y)-e); J+= [vx(X,Y),vy(X,Y),arb(-1)]
        Jm=arb_mat(3,3,J)
        try: d=Jm.solve(arb_mat(3,1,F))
        except Exception: return None
        st=max(abs(float(d[i,0].mid())) for i in range(3))
        f=1 if st<0.2 else 0.2/st
        x,y,e=mid(x-arb(f)*d[0,0]),mid(y-arb(f)*d[1,0]),mid(e-arb(f)*d[2,0])
        if st<1e-200: return x,y,e
    return None
def crit(k,om,rnd):
    # y random, x a critical point of v(.,Y): v_x=0
    y=arb(rnd.random()); Y=y+k[1]*om[1]
    x=arb(rnd.random())+k[0]*om[0]
    for it in range(60):
        d=vx(x,Y)/vxx(x,Y); st=abs(float(d.mid())); 
        if st>0.1: d=d*(0.1/st)
        x=mid(x-d)
        if st<1e-220: return mid(x-k[0]*om[0]),y,mid(v(x,Y))
    return None
def nbrs(p): return [(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
def mats(Lam,V,x,y,e,om):
    idx={p:i for i,p in enumerate(Lam)}; n=len(Lam)
    A=acb_mat(n,n)
    for p,i in idx.items():
        A[i,i]=lam*(v(x+p[0]*om[0],y+p[1]*om[1])-e)
        for q in nbrs(p):
            if q in idx: A[i,idx[q]]=1
    return A,idx
def S_of(Lam,V,x,y,e,om):
    A,idx=mats(Lam,V,x,y,e,om)
    W=[p for p in Lam if p not in V]
    AW=acb_mat(len(W),len(W),[A[idx[p],idx[q]] for p in W for q in W])
    B=acb_mat(len(V),len(W),[A[idx[p],idx[q]] for p in V for q in W]); Bt=B.transpose()
    GB=AW.solve(Bt)
    S0=acb_mat(len(V),len(V),[A[idx[p],idx[q]] for p in V for q in V])
    S=S0-B*GB
    K=S-acb_mat(len(V),len(V),[A[idx[p],idx[p]] if p==q else 0 for p in V for q in V])
    return S,K
def zeros_x(y,e):
    # zeros of v(.,y)-e : |1+b e^{iY}| cos(2 pi x+arg)= e-a cos
    w=1+b_*acb(0,pi2*y).exp()
    r=abs(w); th=acb(w).log().imag
    c=acb((e-a_*(pi2*y).cos())/r)
    ac=c.acos()
    return [ (ac-th)/pi2, (-ac-th)/pi2 ]
stats=dict(cfg=0,mism=0,minphi=1e99,maxK=0,maxn=0,maxV=0,roots=0,maxroot=0,types={})
rnd=random
ncfg=int(sys.argv[2]) if len(sys.argv)>2 else 40
while stats['cfg']<ncfg:
    b=random.choice([5,6]); box=[(i,j) for i in range(b) for j in range(b)]
    if random.random()<0.5:
        c=random.randint(2,b-2); d=random.randint(2,b-2)
        Lam=[p for p in box if not(p[0]>=c and p[1]>=d)]
    else: Lam=box
    Ls=set(Lam)
    corn=[p for p in Lam if sum(q in Ls for q in nbrs(p))==2]; edge=[p for p in Lam if sum(q in Ls for q in nbrs(p))==3]; inte=[p for p in Lam if sum(q in Ls for q in nbrs(p))==4]
    w=[om,[om[0],om[0]]][random.randint(0,1)]
    typ=random.choice(['three','three','crit','adjacent'])
    if typ=='three':
        ks=list({random.choice(random.choice([corn,edge,inte])) for _ in range(6)})[:3]
        if len(ks)<3: continue
        r=solve3(ks,w,random)
    elif typ=='adjacent':
        p=random.choice(Lam); ns=[q for q in nbrs(p) if q in Ls]
        ks=[p]+random.sample(ns,2); r=solve3(ks,w,random)
    else:
        ks=[random.choice(random.choice([corn,edge,inte]))]; r=crit(ks[0],w,random)
    if r is None: continue
    x0,y0,e=r
    if abs(float(x0.mid()))>50 or abs(float(y0.mid()))>50: continue
    V=[p for p in Lam if abs(v(x0+p[0]*w[0],y0+p[1]*w[1])-e)<=P(-c0)]
    if not V or len(V)>6: continue
    # circle
    Z=[]
    for p in V:
        for z in zeros_x(y0+p[1]*w[1],e):
            t=acb(z)-p[0]*w[0]-x0
            t=t-acb(int(round(float(t.real.mid()))))
            Z.append((p,t))
    lo,hi=float(P(-3*c0).mid())/2,float(P(-3*c0).mid()); ex=float(P(-4*c0).mid())
    rx=None
    for _ in range(200):
        t=random.uniform(lo,hi)
        if all(abs(float(abs(z).mid())-t)>1.0*ex for _,z in Z): rx=t; break
    if rx is None: continue
    pred=sum(1 for _,z in Z if float(abs(z).mid())<rx)
    ry=P(-5*2*c0)
    for yy in (acb(y0), acb(y0)+acb(ry)*acb(0,arb(random.uniform(0,6.28))).exp()):
        npts=3000; tot=0.0; prev=None; first=None
        # adaptive: phases of phi
        def phase(t):
            x=acb(x0)+acb(arb(rx))*acb(0,arb(t)).exp()
            S,K=S_of(Lam,V,x,yy,e,w)
            ph=S.det()
            kn=float((sum((abs(K[i,j])**2 for i in range(len(V)) for j in range(len(V))),arb(0))).sqrt().upper())
            return ph,kn
        ts=[2*math.pi*i/400 for i in range(401)]
        vals=[phase(t) for t in ts[:-1]]; vals.append(vals[0])
        def turn(t1,p1,t2,p2,depth):
            q=p2/p1; ang=float(q.log().imag.mid())
            if abs(ang)<0.7 and depth>0: return ang
            if depth>14: return ang
            tm=(t1+t2)/2; pm,k=phase(tm)
            return turn(t1,p1,tm,pm,depth+1)+turn(tm,pm,t2,p2,depth+1)
        s=0
        for i in range(400): s+=turn(ts[i],vals[i][0],ts[i+1],vals[i+1][0],1)
        n=round(s/(2*math.pi))
        mp=min(float(abs(p).log().mid())/math.log(10) for p,_ in vals); mk=max(k for _,k in vals)
        stats['minphi']=min(stats['minphi'],mp); stats['maxK']=max(stats['maxK'],mk)
        if n!=pred or abs(s/(2*math.pi)-n)>1e-6: stats['mism']+=1; print("MISMATCH",typ,ks,V,n,pred,s/(2*math.pi))
    stats['cfg']+=1; stats['maxn']=max(stats['maxn'],pred); stats['maxV']=max(stats['maxV'],len(V)); stats['types'][typ]=stats['types'].get(typ,0)+1
    # roots of phi near x0 (scale lambda^-1 or lambda^-1/2): Newton with numerical derivative
    scale=P(-1.0) if typ!='crit' else P(-0.5)
    for _ in range(4):
        x=acb(x0)+acb(scale)*acb(arb(random.gauss(0,3)),arb(random.gauss(0,3)))
        ok=False
        for it in range(80):
            h=acb(scale)*acb(arb(10)**(-90))
            f0=S_of(Lam,V,x,acb(y0),e,w)[0].det(); f1=S_of(Lam,V,x+h,acb(y0),e,w)[0].det()
            df=(f1-f0)/h
            if df.contains(0): break
            dx=f0/df; x=mid(x-mid(dx))
            if float((abs(dx)/scale).upper())<1e-60: ok=True; break
        if ok and float(abs(x-x0).upper())<rx:
            m=min(float((lam*abs(v(x+p[0]*w[0],acb(y0)+p[1]*w[1])-e)).upper()) for p in V)
            stats['roots']+=1; stats['maxroot']=max(stats['maxroot'],m)
print(stats)
