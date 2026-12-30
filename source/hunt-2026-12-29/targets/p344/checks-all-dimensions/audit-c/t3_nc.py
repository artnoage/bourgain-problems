# (a) NC constant of m=(Mg)^{1/s}, gamma=1-1/s, s=r/2, for d=1 (all intervals exactly) and d=2 (many directions, all relevant sigma)
# (b) NC for the counting measure of Cantor sets of caps (Cor E)
import numpy as np, itertools, math
rng=np.random.default_rng(3)
def dyadic_max(g,d,J):
    # g on grid (2^J)^d
    M=np.full_like(g,-np.inf); 
    for i in range(J+1):
        s=2**(J-i); sh=[]
        for _ in range(d): sh+= [2**i,s]
        a=g.reshape(sh).mean(axis=tuple(range(1,2*d,2)))
        for ax in range(d): a=np.repeat(a,s,axis=ax)
        M=np.maximum(M,a)
    return M
def nc_const(m,d,J,gam,dirs):
    # sup over Q in D_i, e, sigma, u in [2^{-(J-i)},1] of mass(slab)/(u^gam mass(Q)); for fixed e,Q sort c.e and use sliding windows
    best=0
    n=2**J; c=(np.arange(n)+.5)/n
    for i in range(J+1):
        s=2**(J-i)
        for q in itertools.product(range(2**i),repeat=d):
            sl=tuple(slice(a*s,(a+1)*s) for a in q)
            w=m[sl]; tot=w.sum()
            if tot<=0: continue
            C=np.meshgrid(*[c[x] for x in sl],indexing='ij')
            for e in dirs:
                pr=sum(ei*Ci for ei,Ci in zip(e,C)).ravel(); o=np.argsort(pr); pr=pr[o]; cs=np.concatenate([[0],np.cumsum(w.ravel()[o])])
                for u in 2.0**(-np.arange(0,J-i+1)):
                    # windows [x, x+2u 2^-i], left end at a point
                    hi=np.searchsorted(pr,pr+2*u*2.0**-i+1e-12,side='right')
                    v=(cs[hi]-cs[np.arange(len(pr))]).max()
                    best=max(best,v/(u**gam*tot))
    return best
def test(d,J,r,kind,dirs):
    s=r/2; n=2**J; sh=(n,)*d
    if kind=='rand': g=rng.random(sh)
    elif kind=='lognormal': g=np.exp(4*rng.normal(size=sh))
    elif kind=='spike': g=np.zeros(sh); g[(n//3,)*d]=1
    elif kind=='plane': g=np.zeros(sh); g[n//3]=1.0
    elif kind=='cascade':   # Mandelbrot-type cascade: concentration at all scales
        g=np.ones(sh)
        for i in range(1,J+1):
            f=rng.choice([0.05,1.95],size=(2**i,)*d)
            for ax in range(d): f=np.repeat(f,2**(J-i),axis=ax)
            g=g*f
    elif kind=='geom':  # a^s ~ dist to hyperplane^{-1}: borderline for L^1
        x=(np.arange(n)+.5)/n; g=np.ones(sh)*(1/x).reshape((n,)+(1,)*(d-1))
    m=dyadic_max(g,d,J)**(1/s)
    return nc_const(m,d,J,1-1/s,dirs), m.sum()/(n**(d*(1-1/s))*g.sum()**(1/s))
for d,Js in ((1,(4,6,8,10)),(2,(3,4,5))):
    dirs=[(1.0,)] if d==1 else [(1.0,0.0),(0.0,1.0)]+[(math.cos(t),math.sin(t)) for t in np.concatenate([[math.pi/4,math.atan(.5),math.atan(2)],rng.random(5)*math.pi])]
    for r in (2.2,3,4,8):
        for kind in ('rand','lognormal','spike','plane' if d>1 else 'geom','cascade','geom'):
            res=[test(d,J,r,kind,dirs) for J in Js]
            print(f"d={d} r={r} {kind:10s} NC-const:"," ".join(f"{x[0]:.2f}" for x in res),"  sum m/(N^(1-1/s)|g|^(1/s)):"," ".join(f"{x[1]:.2f}" for x in res)," C_s=%.2f"%((r/2)/(r/2-1)),flush=True)
