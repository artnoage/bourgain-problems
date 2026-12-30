# Lemma 5: sublevel measure for uniform and Cantor law.  Lemma 7: derivative formulas and covering bound.
import numpy as np, random, math, itertools, time, sys
from mpmath import mp, mpf
import schur as S
rng=np.random.default_rng(5)
# ---------- Lemma 5
def cantor_grid(depth):
    x=np.zeros(1)
    for j in range(1,depth+1): x=np.concatenate([x,x+2*3.0**(-j)])
    return np.sort(x)          # left end points of the level-depth intervals, each of measure 2^-depth
def lemma5(N,a3,m,B,sig,law,trials=40):
    # worst sublevel measure found among random and structured choices (c_j,tau_j)
    worst=0; al=1.0 if law=='uniform' else math.log(2)/math.log(3)
    if law=='uniform': grid=np.linspace(-B,B,2_000_001)
    else: grid=2*B*(cantor_grid(20)-.5)
    for t in range(trials):
        q=rng.integers(2,m+1)
        if t%3==0:                                  # equally spaced poles, alternating signs (high order cancellation)
            tau=(np.arange(q)-q/2+.5)*max(sig,B/ (2.0*q))*rng.uniform(.3,1); c=np.array([(-1)**j*math.comb(int(q)-1,j) for j in range(q)],float); c/=abs(c).max()
        elif t%3==1: tau=np.sort(rng.uniform(-2*B,2*B,q)); c=rng.uniform(-1,1,q); c/=abs(c).max()
        else: tau=np.arange(q)*sig*1.001+rng.uniform(-B,B); c=np.array([(-1)**j*math.comb(int(q)-1,j) for j in range(q)],float); c/=abs(c).max()
        if q>1 and np.min(np.diff(np.sort(tau)))<sig: continue
        f=np.zeros_like(grid)
        with np.errstate(all='ignore'):
            for cj,tj in zip(c,tau): f+=cj/(tj-grid)**2
        worst=max(worst,float(np.mean(abs(f)<=N**(-a3*m))))
    C1=1/(2*B) if law=='uniform' else 1/(2*B)**al*2       # Hoelder constant (a crude admissible one for Cantor)
    K=2*B+B; bound=2*m*C1*(12*K)**al*(2*K)**(2*al)*sig**(-al)*N**(-al*a3/2)
    return worst,bound,al
print('Lemma 5: worst measure found / bound of the lemma (bound with K=max|tau|+B)')
for law in ('uniform','cantor'):
    for N,a3,m in ((100,1.0,3),(100,2.0,3),(100,2.0,5),(1000,1.0,4),(1000,2.0,6)):
        w,b,al=lemma5(N,a3,m,2.0,N**-0.5,law); print('  %-7s N=%d a3=%.1f m=%d: worst %.2e  bound %.2e  %s'%(law,N,a3,m,w,b,'ok' if w<=b else 'VIOLATED'))
# ---------- Lemma 7
def H(R,V,pts,idx):
    A=np.zeros((len(pts),)*2)
    for p in pts:
        A[idx[p],idx[p]]=V[p]
        for q in ((p[0]+1,p[1]),(p[0],p[1]+1)):
            if q in idx: A[idx[p],idx[q]]=A[idx[q],idx[p]]=1
    return A
def derivs(R=4,W=4.,seed=0,m=4,name='uniform'):
    r=random.Random(seed); pts=S.box(R); idx={p:i for i,p in enumerate(pts)}; V={p:r.uniform(-W,W) if name=='uniform' else W*math.tan(math.pi*(r.random()-.5)) for p in pts}
    A=H(R,V,pts,idx); n=len(pts); x=r.randrange(n); k=np.zeros(n)
    for _ in range(m): k[r.randrange(n)]+=r.choice([-1,1])
    if not k.any(): k[0]=1
    E,P=np.linalg.eigh(A); gap=np.diff(E).min(); w=P[x]**2
    d1=float(k@w); d2=float(sum(k[i]*2*sum(w[i]*w[j]/(E[i]-E[j]) for j in range(n) if j!=i) for i in range(n) if k[i]))
    h=gap*1e-2
    def f(t):
        B=A.copy(); B[x,x]+=t; return float(k@np.linalg.eigvalsh(B))
    c=[f(j*h) for j in (-2,-1,0,1,2)]; n1=(c[0]-8*c[1]+8*c[3]-c[4])/(12*h); n2=(-c[0]+16*c[1]-30*c[2]+16*c[3]-c[4])/(12*h*h)
    bd=2*abs(k).sum()/gap; return d1,n1,d2,n2,bd,h
print('Lemma 7: f_k\' = alpha_k(x) and f_k\'\' (perturbation formula) against finite differences; bound 2|k|/gap')
bad=0; rel=[]
for s in range(60):
    d1,n1,d2,n2,bd,h=derivs(seed=s,name='uniform' if s%2 else 'cauchy'); rel.append((abs(d1-n1),abs(d2-n2)/(abs(d2)+1e-3*bd))); bad+=abs(d2)>bd
print('  max |f\' - FD| %.1e,  median rel. dev. of f\'\' %.1e, max %.1e, violations of |f\'\'|<=2|k|/gap: %d'%(max(a for a,b in rel),np.median([b for a,b in rel]),max(b for a,b in rel),bad))
def cover(R=3,W=4.,seed=0,m=3,npts=20001):
    r=random.Random(seed); pts=S.box(R); idx={p:i for i,p in enumerate(pts)}; V={p:r.uniform(-W,W) for p in pts}; A=H(R,V,pts,idx); n=len(pts); x=r.randrange(n)
    vs=np.linspace(-W,W,npts); E=np.zeros((npts,n)); w=np.zeros((npts,n))
    for a in range(0,npts,2000):
        B=np.repeat(A[None],len(vs[a:a+2000]),0); B[:,x,x]=vs[a:a+2000]; e,P=np.linalg.eigh(B); E[a:a+2000]=e; w[a:a+2000]=P[:,x,:]**2
    gap=np.diff(E,axis=1).min(1); g=np.quantile(gap,.05)/2; out=[]
    for t in range(200):
        k=np.zeros(n)
        for _ in range(m): k[r.randrange(n)]+=r.choice([-1,1])
        if not k.any(): continue
        f=E@k; al=w@k
        # shift so that f_k has a zero for sure at a random v (worst case over all levels): use f - f(v0)
        f=f-f[r.randrange(npts)]
        for k1 in (1e-3,1e-2,1e-1):
            for kap in (1e-3*k1,1e-2*k1):
                M=(gap>=2*g)&(abs(f)<=kap)&(abs(al)>k1); meas=M.mean()
                eta=k1*g/(4*m); bd=(2*W/eta+1)*(1/(2*W))*(4*kap/k1); out.append(meas/bd)
    return max(out)
print('  covering bound: max over random k, levels, kappa_1, kappa of measure/bound = %.2e (must be <=1; the grid cannot resolve smaller sets)'%max(cover(seed=s) for s in range(6)))
