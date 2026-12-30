# Lemma 3: E N_I <= n|I|/W, E N_I(N_I-1) <= (n|I|/W)^2, for the worst interval I of the given length; and the interlacing N_I(H)<=1+N_I(H^{x,tau})
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(11)
bad=0
for W in (0.2,1.,4.):
    for n in (3,10,50):
        S=20000 if n<50 else 4000
        E=np.array([eigh_tridiagonal(rng.uniform(0,W,n),np.ones(n-1),eigvals_only=True) for _ in range(S)])
        for L in (0.02,0.2,1.0):
            a=np.arange(-2.2,W+2.2,L/4); N=np.stack([((E>=x)&(E<=x+L)).sum(1) for x in a]).astype(float)
            m1=N.mean(1); m2=(N*(N-1)).mean(1); r1=m1.max()/(n*L/W); r2=m2.max()/(n*L/W)**2
            print('W=%g n=%d |I|=%g: max E N_I / bound = %.3f, max E N_I(N_I-1) / bound = %.4f'%(W,n,L,r1,r2))
for _ in range(20000):
    n=int(rng.integers(2,9)); W=rng.choice([.2,1.,4.]); V=rng.uniform(0,W,n); V2=V.copy(); V2[rng.integers(n)]=rng.uniform(0,W)
    a=rng.uniform(-2,W+2); L=rng.uniform(0,2); f=lambda v:((lambda e:((e>=a)&(e<=a+L)).sum())(eigh_tridiagonal(v,np.ones(n-1),eigvals_only=True)))
    bad+= f(V)>1+f(V2)
print('interlacing violated in',bad,'of 20000 random cases')
