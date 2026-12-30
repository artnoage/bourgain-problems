# Own tests for audit B: Lemma 1 with a set B, (5.5) with F(T(x)) and with the travelling weights of 7.3, finite speed (Lemma 6(a)).
import numpy as np, itertools, math
rng=np.random.default_rng(189)

def make(D,Lbox,P,eps,cap,nmon=12):
    """periodic box Lbox^D is not used: finite box with zero values outside, padded by 3"""
    N=[(0,)*D]+[tuple(s*(1 if i==l else 0) for i in range(D)) for l in range(D) for s in (1,-1)]
    mons=[]
    for _ in range(nmon):
        d=rng.integers(3,P+1); idx=rng.integers(0,len(N),size=d); mons.append((rng.normal(),tuple(idx)))
    return N,mons

class Lat:
    def __init__(s,D,n,P,eps,c0=0.7,B=9.0,G=None):
        s.D,s.n,s.eps=D,n,eps; s.pad=3; s.sh=(n+2*s.pad,)*D
        s.N,s.mons=make(D,n,P,eps,None) if G is None else G
        s.V=rng.uniform(2*D+c0,B,size=s.sh); s.c0=c0
        s.mask=np.zeros(s.sh,bool); s.mask[(slice(s.pad,-s.pad),)*D]=True
        s.g=sum(abs(c) for c,_ in s.mons)
    def S(s,f,v):  # (S f)(x)=f(x+v)
        return np.roll(f,shift=tuple(-a for a in v),axis=tuple(range(s.D)))
    def lap(s,f): return sum(s.S(f,v) for v in s.N[1:])
    def Gx(s,q):
        Q=[s.S(q,v) for v in s.N]; r=np.zeros(s.sh)
        for c,idx in s.mons: r+=c*np.prod([Q[i] for i in idx],axis=0)
        return r
    def dG(s,q):   # list over k in N of d G_x / d z_k evaluated at x
        Q=[s.S(q,v) for v in s.N]; out=[np.zeros(s.sh) for _ in s.N]
        for c,idx in s.mons:
            for pos,i in enumerate(idx):
                out[i]+=c*np.prod([Q[j] for l,j in enumerate(idx) if l!=pos]+[np.ones(s.sh)],axis=0)
        return out
    def grad(s,q):  # d/dq_x sum_w G_w = sum_k (d_k G)(x-v_k)
        d=s.dG(q); return sum(s.S(d[k],tuple(-a for a in v)) for k,v in enumerate(s.N))
    def rhs(s,q,p): return p,-(s.V*q+s.eps*s.lap(q))-s.grad(q)
    def e(s,q,p): return .5*p*p+.5*s.V*q*q+.5*s.eps*q*s.lap(q)+s.Gx(q)
    def step(s,q,p,h):
        k1=s.rhs(q,p);k2=s.rhs(q+h/2*k1[0],p+h/2*k1[1]);k3=s.rhs(q+h/2*k2[0],p+h/2*k2[1]);k4=s.rhs(q+h*k3[0],p+h*k3[1])
        return q+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),p+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])

# ---------- (1) Lemma 1 with B ----------
worst=1e9; cnt=0
for trial in range(4000):
    D=int(rng.integers(1,3)); n=int(rng.integers(5,14 if D==1 else 8)); P=int(rng.integers(3,6)); eps=rng.choice([-1.,1.])
    A=Lat(D,n,P,eps); c0=A.c0
    s1=min(1.,c0/(4*(2*D+1)*(1+A.g))); c2=.25*min(1,c0); eta0=c0/(8*D+2*c0)
    q=np.zeros(A.sh);p=np.zeros(A.sh)
    q[A.mask]=rng.uniform(-s1,s1,size=A.mask.sum()); p[A.mask]=rng.normal(size=A.mask.sum())*rng.choice([0,s1,1.])
    for _ in range(int(rng.integers(0,4))):       # a few large values
        i=tuple(rng.integers(A.pad,A.pad+n,size=D)); q[i]=rng.normal()*rng.choice([1,3,10])
    if rng.random()<.5: q=np.where(A.mask,np.sign(-eps*1.)**0*q,0)
    # weight: exp(-eta*random 1-Lipschitz function) with e^eta-1<=eta0
    eta=math.log(1+eta0)*rng.uniform(.3,1); X=np.indices(A.sh)
    c=[rng.integers(0,A.sh[0]) for _ in range(3)]
    f=np.min([sum(abs(X[a]-ci) for a in range(D))+rng.integers(0,4) for ci in c],axis=0)*rng.choice([1,-1])
    W=np.exp(-eta*f)
    G=A.Gx(q); small=np.max([np.abs(A.S(q,v)) for v in A.N],axis=0)<=s1
    Bset=~(small|(G>=0))
    core=np.ones(A.sh,bool)
    lhs=c2/2*np.sum(W*(q*q+p*p)); r=np.sum(W*A.e(q,p))+np.sum(W[Bset]*np.abs(G[Bset]))
    cnt+=1; worst=min(worst,(r-lhs)/max(lhs,1e-300))
print('Lemma 1 with B: trials',cnt,' min (rhs-lhs)/lhs =',worst)

# ---------- (2) (5.5) with weights F(T(x)), and travelling weights of 7.3, integrated over time ----------
def Tdist(A,active,z):
    import heapq
    D=A.D; T=np.full(A.sh,10**9); T[z]=0; h=[(0,z)]
    while h:
        d,x=heapq.heappop(h)
        if d>T[x]: continue
        for v in A.N[1:]:
            y=tuple(a+b for a,b in zip(x,v))
            if min(y)<0 or max(y)>=A.sh[0]: continue
            nd=d+int(active[y])
            if nd<T[y]: T[y]=nd; heapq.heappush(h,(nd,y))
    return T
def current(A,q,p,v):   # j_{x->b}, b=x+v, as an array in x
    kv=A.N.index(v); mv=tuple(-a for a in v); km=A.N.index(mv)
    d=A.dG(q); qb,pb=A.S(q,v),A.S(p,v)
    dqx_Gb=A.S(d[km],v)          # d/dq_x of G_b : component -v of G at b
    dqb_Gx=d[kv]                 # d/dq_b of G_x : component  v of G at x
    return A.eps/2*(qb*p-q*pb)+p*dqx_Gb-pb*dqb_Gx
for D,n in ((1,24),(2,9)):
    # weak pinning, eps=-1, q>=0 and p small: then many e_x are negative (q_x small next to larger neighbours)
    A=Lat(D,n,4,-1.,c0=.05,B=2*D+.4); q=np.zeros(A.sh);p=np.zeros(A.sh)
    q[A.mask]=.05*rng.random(size=A.mask.sum()); p[A.mask]=.003*rng.normal(size=A.mask.sum())
    # zero boundary: keep support inside by strong pinning at the pad (large V) -> just use periodic wrap; identity (4.1) is local
    act=rng.random(A.sh)<.6; z=(A.sh[0]//2,)*D
    # periodic T: compute with wrap
    def TT():
        import heapq
        T=np.full(A.sh,10**9); T[z]=0; h=[(0,z)]
        while h:
            d,x=heapq.heappop(h)
            if d>T[x]: continue
            for v in A.N[1:]:
                y=tuple((a+b)%A.sh[0] for a,b in zip(x,v)); nd=d+int(act[y])
                if nd<T[y]: T[y]=nd; heapq.heappush(h,(nd,y))
        return T
    T=TT(); ok=True
    for v in A.N[1:]:
        Tb=A.S(T,v); ab=A.S(act,v); ok&=bool(np.all((Tb<=T)|((Tb==T+1)&ab)))
    eta=.4; vel=.03; y0=1.3; F=lambda s:1/(1+np.exp(-eta*s)); dF=lambda s:eta*F(s)*(1-F(s))
    h=2e-3; nst=1500; S=[];rate=[];neg=0;tot=0;emin=0.;emax=0.
    for k in range(nst+1):
        tau=k*h; zt=T-y0-vel*tau
        ee=A.e(q,p); S.append(np.sum(F(zt)*ee)); neg+=int((ee<0).sum()); tot+=ee.size; emin=min(emin,ee.min()); emax=max(emax,ee.max())
        r=-vel*np.sum(dF(zt)*A.e(q,p))
        for v in A.N[1:]:
            Tb=A.S(T,v); m=Tb==T+1
            r+=np.sum((A.S(F(zt),v)-F(zt))[m]*current(A,q,p,v)[m])
        rate.append(r); q,p=A.step(q,p,h)
    S=np.array(S);rate=np.array(rate); integ=np.zeros(nst+1)
    # Simpson
    I=h/3*(rate[0]+rate[-1]+4*rate[1:-1:2].sum()+2*rate[2:-1:2].sum())
    print('D=%d: (5.1) holds: %s;  S(t)-S(0)=%.12e, integral of the right-hand side=%.12e, diff %.1e; share of negative e_x: %.3f, min e_x=%.2e, max e_x=%.2e'%(D,ok,S[-1]-S[0],I,S[-1]-S[0]-I,neg/tot,emin,emax))

# ---------- (3) finite speed, Lemma 6(a): h(t)<=h(0)exp(Ct), D=1 ----------
NN=[(0,),(1,),(-1,)]; MM=[(.25,(0,0,0,0)),(.1,(0,0,1,1)),(.05,(0,1,2)),(.1,(0,0,2,2))]   # confining G (a random G can blow up: then nu is infinite)
A=Lat(1,120,4,1.,G=(NN,MM)); q=np.zeros(A.sh);p=np.zeros(A.sh)
q[A.mask]=.3*rng.normal(size=120)*np.exp(-np.arange(120)/40.);p[A.mask]=.3*rng.normal(size=120)*np.exp(-np.arange(120)/40.)
x=np.arange(A.sh[0]); x0=70; lo,hi=45,95
qt=np.where((x>=lo)&(x<=hi),q,0);pt=np.where((x>=lo)&(x<=hi),p,0); w=np.exp(-np.abs(x-x0))
h0=np.sum(w*((q-qt)**2+(p-pt)**2)); rates=[];hh=h0
for k in range(3000):
    q,p=A.step(q,p,2e-3);qt,pt=A.step(qt,pt,2e-3)
    hn=np.sum(w*((q-qt)**2+(p-pt)**2)); rates.append(math.log(hn/hh)/2e-3); hh=hn
print('energy nu bound: sup of |x|^2+|p|^2 at the end %.3f'%np.sum(q*q+p*p))
print('finite speed: h(0)=%.2e h(6)=%.2e, max of h\'/h = %.2f; |difference at x0|^2=%.2e; packet at x0: %.2e, restricted packet: %.2e'%(h0,hh,max(rates),(q[x0]-qt[x0])**2+(p[x0]-pt[x0])**2,q[x0]**2+p[x0]**2,qt[x0]**2+pt[x0]**2))
