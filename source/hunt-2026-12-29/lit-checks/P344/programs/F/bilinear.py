"""T6 (floating point, plausibility only): Lemma 2.2 for lattice caps.
f = n^{-d/2} sum_{k in [0,n)^d} e(k.x+|k|^2 t), g = the same block moved by N in the first coordinate.
Caps of width s_*=1, l = n, D = N >= 10 n.  Lemma 2.2 (q=a, d_0=d):  mean |f g|^a <= C (1+n^2/N)^{a/2}.
We print mean|fg|^a / (1+n^2/N)^{a/2}.  The means are Monte Carlo means over (x,t) in the torus."""
import numpy as np
rng=np.random.default_rng(7)
def gauss(n,x,t,shift):
    k=np.arange(n)
    return np.exp(2j*np.pi*(np.outer(x,k)+np.outer(t,(k*k+2*shift*k)%(1<<40)))).sum(1)/np.sqrt(n)
def mean(d,n,N,a,S=400000,B=20000):
    tot=0.;cnt=0
    for _ in range(S//B):
        t=rng.random(B); x=rng.random((B,d))
        f=np.ones(B,complex); g=np.ones(B,complex)
        for i in range(d):
            f*=gauss(n,x[:,i],t,0); g*=gauss(n,x[:,i],t,N if i==0 else 0)
        tot+=(np.abs(f*g)**a).sum(); cnt+=B
    return tot/cnt
for d,a in ((1,1.5),(1,1.9),(2,1.5),(2,1.9),(3,1.6)):
    print('d=%d a=%.1f (critical 1+2/d = %.2f)'%(d,a,1+2/d))
    for n in (8,16,32,64):
        row=[]
        for N in (10*n, max(10*n,n*n//2), 4*n*n, 64*n*n):
            m=mean(d,n,N,a); row.append('N=%d: %.2f / %.2f = %.2f'%(N,m,(1+n*n/N)**(a/2),m/(1+n*n/N)**(a/2)))
        print('  n=%2d '%n,'; '.join(row))
