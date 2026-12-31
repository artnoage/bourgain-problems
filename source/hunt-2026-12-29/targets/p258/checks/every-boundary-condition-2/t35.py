# Lemma 3.5: covering of {E : int log^+(r/|E-x|) dsigma >= s} by its connected components, compared with 10 r^alpha/(alpha s).
# (Evidence only.)  sigma: M equal atoms far apart (explicit), random atomic, Cantor type.
import numpy as np
rng=np.random.default_rng(5)
worst=0;w2=0
# explicit extremal family: M atoms of mass 1/M, mutual distances > 2r: components = M intervals of length 2 r exp(-s M)
for al in (1,0.5,0.2,0.1,0.05):
    for s in (0.01,0.05,0.2,1,3):
        M=np.arange(1,200001); val=(M*2**al*np.exp(-al*s*M)).max()   # r=1
        worst=max(worst,val/(10/(al*s)))
print("separated atoms: max of (sum |I_i|^alpha)/(10 r^alpha/(alpha s)) = %.4f"%worst)
def comps(x,m,r,s):
    # components on an adaptive grid: near every atom geometric points
    g=np.unique(np.concatenate([x+sg*r*10**k for k in np.linspace(-14,0.0,90) for sg in (-1,1)]+[x]))
    F=np.empty(len(g))
    for i in range(0,len(g),2000):
        d=np.abs(g[i:i+2000,None]-x[None,:]); d=np.maximum(d,1e-300)
        F[i:i+2000]=(np.maximum(np.log(r/d),0)*m).sum(1)
    on=F>=s; res=[]; i=0
    while i<len(g):
        if on[i]:
            j=i
            while j+1<len(g) and on[j+1]: j+=1
            lo=g[i-1] if i>0 else g[i]; hi=g[j+1] if j+1<len(g) else g[j]   # outer approximation
            res.append(hi-lo); i=j+1
        else: i+=1
    return np.array(res)
for trial in range(300):
    kind=trial%3; M=int(rng.integers(1,120))
    if kind==0: x=np.sort(rng.uniform(-1,1,M)); m=rng.dirichlet(np.ones(M)*rng.choice([0.2,1,5]))
    elif kind==1:
        q=rng.uniform(0.02,0.45); x=np.array([0.0]); L=int(rng.integers(2,8))
        for l in range(L): x=np.concatenate([x,x+(1-q)*q**l])
        m=np.ones(len(x))/len(x)
    else: x=np.sort(rng.standard_cauchy(M)); m=np.ones(M)/M
    r=10**rng.uniform(-3,0.3); s=10**rng.uniform(-2,0.7); al=rng.choice([1,0.7,0.4,0.2,0.1])
    c=comps(x,m,r,s)
    if len(c):
        R=(c**al).sum()/(10*r**al/(al*s)); one=(c.sum()+0)  # components
        w2=max(w2,R)
print("300 random / Cantor / Cauchy measures: max ratio (outer approximation of the components) = %.4f (must be <=1)"%w2)
