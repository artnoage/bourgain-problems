import numpy as np
rng=np.random.default_rng(7)
def samp(E,lam,M,burn):
    m=np.zeros(M); neg=0;
    for k in range(burn): m=1/(lam*(2*rng.integers(0,2,M)-1)-E-m)
    return m
def ids(E,lam,M,burn,T):
    m=samp(E,lam,M,burn); c=0
    for k in range(T):
        m=1/(lam*(2*rng.integers(0,2,M)-1)-E-m); c+=(m<0).sum()
    return c/(M*T)
lam=0.5;M=60000
for E,Ep in [(0.3,0.5),(1.0,1.2),(-1.9,-1.6),(2.0,2.4),(0.0,0.4)]:
    X=samp(Ep,lam,M*5,150); Y=samp(E,lam,M*5,150); v=2*rng.integers(0,2,M*5)-1
    s=lam*v-E-X-Y; rhs=((s>=0)&(s<Ep-E)).mean()
    lhs=ids(Ep,lam,M,150,120)-ids(E,lam,M,150,120)
    print(E,Ep,'N(E\')-N(E)=%.5f  formula of Prop 12.1: %.5f'%(lhs,rhs))
