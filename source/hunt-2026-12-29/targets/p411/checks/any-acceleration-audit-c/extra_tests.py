"""Extra numerical tests, auditor C.
A: Lemma 8.2 (two constants): extremal function u=-omega(z,T), omega = harmonic measure of T in the disc; need omega(t)>=1/(5 log(4e/p)) for |t|<=1/2.
B: Lemma 8.3 (iii): constants for random functions.
C: synthetic mirror potential V_{-k}=2 ehat-V_k for k<=q, arbitrary for k>q: change of n_L+n_R against p1L+p1R.
D: Lemma 9.4 (ii),(iii): losses of half boxes at a local eigenvalue of the site 0.
"""
import numpy as np, random, math, sys
rng=np.random.default_rng(7)

def testA(trials=200):
    worst=1e9
    for _ in range(trials):
        n=rng.integers(1,5); L=10**rng.uniform(-6,-0.3)
        # n intervals of total length L in [-1/2,1/2]
        w=rng.dirichlet(np.ones(n))*L; ints=[]
        for wi in w:
            for _ in range(1000):
                a=rng.uniform(-.5,.5-wi)
                if all(a+wi<c or a>d for c,d in ints): ints.append((a,a+wi)); break
        # elements with Chebyshev grading
        xs=[];hs=[]
        for a,b in ints:
            m=40; th=np.linspace(0,np.pi,m+1); g=(a+b)/2-(b-a)/2*np.cos(th)
            xs+=list((g[1:]+g[:-1])/2); hs+=list(np.diff(g))
        xs=np.array(xs);hs=np.array(hs)
        def G(z,s): return np.log(np.abs((1-z*np.conj(s))/(z-s)))
        Z=xs[:,None];S=xs[None,:]
        with np.errstate(divide='ignore'): M=np.where(np.eye(len(xs))>0,0,np.log(np.abs((1-Z*S)/np.where(Z==S,1,(Z-S)))))*hs[None,:]
        # diagonal: int over element of log(1/|x-s|)ds = h(1-log(h/2)), + smooth part
        for i in range(len(xs)): M[i,i]=hs[i]*(1-math.log(hs[i]/2))+hs[i]*math.log(1-xs[i]**2)
        dens=np.linalg.solve(M,np.ones(len(xs)))
        p=sum(b-a for a,b in ints)
        t=0.5*np.exp(1j*np.linspace(0,2*np.pi,181))
        om=[np.sum(dens*hs*G(z,xs)) for z in t]
        ratio=min(om)*5*math.log(4*math.e/p)
        worst=min(worst,ratio)
    return worst

print('A: min over trials of omega*5*log(4e/p) (must be >=1):',testA())

def testB(trials=300):
    # f = polynomial with n zeros in D(0,16) plus normalisation; R=1; h = a-log|f(t0)|
    res=[]
    for _ in range(trials):
        n=rng.integers(1,25); z=(rng.uniform(-3,3,n)+1j*rng.normal(0,.3,n))
        circ=16*np.exp(1j*np.linspace(0,2*np.pi,721)); lf=lambda t: np.sum(np.log(np.abs(t[:,None]-z[None,:])),axis=1)
        a=lf(circ).max(); t=np.linspace(-1,1,20001); v=lf(t); h=max(1,a-v.max())
        for H in (4,6,8):
            m=np.mean(v<a-H*h)*2
            if m>0: res.append((-math.log(m/2)/H,H))
    return min(res) if res else None
print('B: smallest -log(measure/2R)/H seen in Lemma 8.3 (iii):',testB())
