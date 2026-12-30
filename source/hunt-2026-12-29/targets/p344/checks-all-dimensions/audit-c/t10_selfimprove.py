# d=1, b=2: check of "kappa_Q(u0)<=th for all Q  =>  kappa_Q(u)<=th^k", k=#{j>=0: M^j u<=u0}, M=1+b/u0 (elementary lemma used in finding W7).
import numpy as np
rng=np.random.default_rng(3)
def kappa(m,u):                       # m on n=2^l equal intervals of [0,1), centres (k+1/2)/n, window |c-s|<=u
    n=len(m); w=int(np.floor(2*u*n+1e-9))+1; w=min(w,n)
    c=np.concatenate([[0],np.cumsum(m)]); return (c[w:]-c[:-w]).max()/c[-1]
bad=0; worst=0; cnt=0
for trial in range(60):
    J=11; m=np.ones(1); s=rng.uniform(0.2,3)
    for _ in range(J):
        x=rng.beta(s,s,len(m)); m=np.stack([m*x,m*(1-x)],1).ravel()
    if trial%3==0: m=m+1e-3*m.sum()/len(m)
    for u0 in (0.5,0.25,0.125):
        M=1+2/u0; th=0
        for i in range(J+1):
            n=2**(J-i)
            if 1/n<=u0:
                for q in range(2**i): th=max(th,kappa(m[q*n:(q+1)*n],u0))
        for i in range(J+1):
            n=2**(J-i)
            for q in range(0,2**i,max(1,2**i//16)):
                for u in [v for v in 2.0**-np.arange(0,J-i+1)] :
                    k=0
                    while M**k*u<=u0: k+=1
                    v=kappa(m[q*n:(q+1)*n],u); cnt+=1
                    if v>th**k*(1+1e-9): bad+=1
                    worst=max(worst,v/th**k)
print('checked',cnt,'violations',bad,'largest quotient',worst)
