# Theorem 2', Steps 2-4, for k=1, d=1, E={0,...,M}: jets of order 0 = functions modulo constants, W_S = linear interpolation (constant outside).
# P^i(x)=sum_{t<x} eps_i(t)/sqrt(n), eps_i(t)=+-1 random, so |||P||| = max |P(x)-P(y)|/|x-y| <= 1.  All 2^n sign vectors xi are enumerated.
import numpy as np, itertools
from fractions import Fraction as F
rng=np.random.default_rng(7)
def interp(G,S):
    x=np.arange(len(G)); s=np.flatnonzero(S)
    return np.interp(x,s,G[s]) if len(s) else np.zeros(len(G))
def slopes(G):
    n=len(G); d=np.abs(np.subtract.outer(np.arange(n),np.arange(n))).astype(float); np.fill_diagonal(d,np.inf)
    return (np.abs(np.subtract.outer(G,G))/d).max(1)
def trip(P):   # P: n x (M+1)
    m=P.shape[1]; D=((P[:,:,None]-P[:,None,:])**2).sum(0); d=np.abs(np.subtract.outer(np.arange(m),np.arange(m))).astype(float); np.fill_diagonal(d,np.inf)
    return np.sqrt((D/d**2).max())
def step(P,A,Xi):
    n=P.shape[0]; h=np.zeros_like(P); mx=0; bad=np.zeros(P.shape[1]); Fs=[]
    for xi in Xi:
        G=xi@P; S=slopes(G)<=A+1e-12; f=interp(G,S); bad+=~S
        h+=np.outer(xi,f); mx=max(mx,slopes(f).max()); Fs.append(f)
    return h/len(Xi),mx,bad.max()/len(Xi),Fs
for n,M in ((4,64),(9,64),(12,32)):
    eps=rng.choice([-1,1],size=(n,M)); P=np.concatenate([np.zeros((n,1)),np.cumsum(eps,axis=1)],axis=1)/np.sqrt(n)
    Xi=np.array(list(itertools.product([-1,1],repeat=n)))
    print("n=%d M=%d |||P|||=%.3f"%(n,M,trip(P)))
    for A in (0.5,1,1.5,2,2.5,3):
        h,mx,bad,_=step(P,A,Xi)
        h=h-h[:,:1]
        print("   A=%.1f  max norm of F' %.3f  max_x P(x not in S_A)=%.4f   |||P-h|||=%.4f"%(A,mx,bad,trip(P-h)))
    # iteration (Step 4) with A=2
    A=2.0; Pj=P.copy(); tot=[np.zeros(M+1) for _ in Xi]
    for j in range(40):
        h,mx,bad,Fs=step(Pj,A,Xi)
        for t,f in enumerate(Fs): tot[t]=tot[t]+2.0**-j*(f-f[0])
        Pj=2*(Pj-(h-h[:,:1]))
        if trip(Pj)>1+1e-9: print("   iteration leaves the unit ball at j=%d: %.3f"%(j,trip(Pj))); break
    else:
        err=max(np.abs(sum(xi[i]*f for xi,f in zip(Xi,tot))/len(Xi)-(P[i]-P[i,0])).max() for i in range(n))
        print("   iteration with A=2: sup_xi ||F_xi||=%.3f (bound 2A=4), max|E[xi_i F_xi]-P^i|=%.2e"%(max(slopes(f).max() for f in tot),err))
