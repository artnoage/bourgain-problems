# Lemma 4.2 on random mass trees (b: all scales; a: one scale, slabs), many depths.  Bounds must not grow with the depth.
import numpy as np, math, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
# 1) statement (b) along trees with branching k; masses m and e are independent cascades; A',A'' = children 0 and k-1.
def cascade(depth,k,kind):
    m=np.array([1.0]); lev=[m]
    for d in range(depth):
        n=len(m)
        if kind=='uniform': w=np.ones((n,k))/k
        elif kind=='dirichlet': w=rng.dirichlet(np.full(k,0.3),size=n)
        elif kind=='skew':
            w=np.full((n,k),0.0); eps=rng.uniform(0,0.2,size=n); big=rng.integers(0,k,size=n); w[:]=eps[:,None]/(k-1); w[np.arange(n),big]=1-eps
        elif kind=='slow':   # x_A ~ 1/depth : the critical case for many scales in one layer
            eps=1.0/depth; w=np.full((n,k),eps/(k-1)); w[:,0]=1-eps
        elif kind=='slowalt':
            eps=1.0/(1+d); w=np.full((n,k),eps/(k-1)); w[:,0]=1-eps
        m=(m[:,None]*w).ravel(); lev.append(m)
    return lev
def test(depth,k,km,ke):
    m=cascade(depth,k,km); e=cascade(depth,k,ke)
    Q=np.array([1.0]); S1={};S2={};S3={}
    for d in range(depth):
        n=len(m[d]); ch=m[d+1].reshape(n,k); ce=e[d+1].reshape(n,k)
        a,b=ch[:,0],ch[:,-1]; tot=a+b
        plus_first=a>=b
        mp=np.where(plus_first,a,b); mm=np.where(plus_first,b,a)
        ep=np.where(plus_first,ce[:,0],ce[:,-1]); em=np.where(plus_first,ce[:,-1],ce[:,0])
        ok=mp>0; x=np.where(ok,mm/np.where(tot>0,tot,1),0)
        lay=np.where(Q>0,np.floor(-np.log2(np.where(Q>0,Q,1))+1e-12),-1).astype(int)
        for w in np.unique(lay[ok&(Q>0)]):
            sel=ok&(Q>0)&(lay==w)
            S1[w]=S1.get(w,0)+mm[sel].sum(); S2[w]=S2.get(w,0)+em[sel].sum(); S3[w]=S3.get(w,0)+(x*ep)[sel].sum()
        f=np.ones((n,k)); 
        f[:,0]=np.where(ok,np.where(plus_first,1-x,x),1); f[:,-1]=np.where(ok,np.where(plus_first,x,1-x),1)
        Q=(Q[:,None]*f).ravel()
    return max(S1.values()),max(S2.values()),max(S3.values())
print("(b): max over layers of sum m(A-), sum e(A-), sum x_A e(A+)   (claimed <=1, <=1, <=log2+1/2=%.3f)"%(math.log(2)+.5))
for km in ('uniform','dirichlet','skew','slow','slowalt'):
    for ke in ('uniform','slow','dirichlet'):
        out=[]
        for depth in (4,8,12,16,20):
            k=2
            out.append("%d:(%.2f,%.2f,%.2f)"%((depth,)+test(depth,k,km,ke)))
        print(km,ke,' '.join(out))
print("with k=4:")
for km in ('uniform','dirichlet','slow'):
    print(km,' '.join("%d:(%.2f,%.2f,%.2f)"%((depth,)+test(depth,4,km,'slow')) for depth in (4,7,10)))
