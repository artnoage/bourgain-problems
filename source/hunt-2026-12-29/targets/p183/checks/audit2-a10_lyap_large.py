"""L(E) for 0<lambda<=1 and all real E (also outside the spectrum): Monte Carlo with 4000 chains; compare with lambda^2/20736,
and E||W_n||^{-1} <= exp(-lambda^2 floor(n/2)/10368) exactly for small n (all 2^n words)."""
import numpy as np
rng=np.random.default_rng(1)
def L_mc(E,l,n=20000,c=2000):
    x=np.ones(c);y=np.zeros(c);s=np.zeros(c)
    for t in range(n):
        v=rng.integers(0,2,c)*2-1
        x,y=(E-l*v)*x-y,x
        if t%8==7:
            r=np.hypot(x,y); x/=r;y/=r; s+=np.log(r)
    return s.mean()/n, s.std()/n/np.sqrt(c)
for l in (1.0,0.7,0.5,0.3):
    best=min(((L_mc(E,l)[0]/l**2),E) for E in np.linspace(0,4,33))
    print(f"lambda={l}: min over E in [0,4] of L/lambda^2 = {best[0]:.4f} at E={best[1]:.3f}  (claimed >= {1/20736:.2e})")
def worst(l,E,nmax=16):
    M=np.array([[1.,0,0,1]]); w=0
    for n in range(1,nmax+1):
        N=[]
        for v in (1,-1):
            a=E-l*v; N.append(np.stack([M[:,0]*a+M[:,1],-M[:,0],M[:,2]*a+M[:,3],-M[:,2]],1))
        M=np.concatenate(N); f=(M**2).sum(1); nr=np.sqrt((f+np.sqrt(np.maximum(f*f-4,0)))/2)
        val=(1/nr).mean(); w=max(w,val/np.exp(-l*l*(n//2)/10368))
    return w
print("max over n<=16 of E||W_n||^-1 / bound:",max((worst(l,E),l,E) for l in (0.05,0.2,0.5,1.0) for E in (0,0.3,1,1.7,2,2+l,3,5)))
