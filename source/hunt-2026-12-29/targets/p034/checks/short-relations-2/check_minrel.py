"""Samples: shortest relation in the random set A in (sqrt n,n] with sum q = K log n, against the first-moment bound.
   L0 = the largest L with qmax*sum_{l=2}^{L}(4S)^l/l! <= 1/8: then P(no relation of length <=L0) >= 7/8 by the text."""
import numpy as np, math, subprocess
rng=np.random.default_rng(5)
for n in (10**3,10**4,10**5,10**6,10**7):
    lo=math.isqrt(n)+1; ms=np.arange(lo,n+1)
    for name,f in (('m^-1/4',lambda m:m**-.25),('m^-1/2',lambda m:m**-.5),('1/m',lambda m:1.0/m)):
        for K in (1.0,2.0):
            w=f(ms.astype(float)); q=w*K*math.log(n)/w.sum(); S=q.sum(); qm=q.max()
            if qm>1: continue
            L0=1
            while qm*sum((4*S)**l/math.factorial(l) for l in range(2,L0+2))<=1/8: L0+=1
            N=60; sets=[ms[rng.random(len(ms))<q] for _ in range(N)]
            inp=f'{N}\n'+'\n'.join(str(len(A))+' '+' '.join(map(str,A)) for A in sets)
            Lm=8 if S<20 else 7
            r=[int(z) for z in subprocess.run(['./minrel',str(Lm)],input=inp,capture_output=True,text=True).stdout.split()]
            hist={L:r.count(L) for L in sorted(set(r))}
            viol=sum(1 for z in r if z and z<=L0)
            print(f'n=10^{round(math.log10(n))} {name:6s} K={K}: |A|~{S:.1f}, qmax={qm:.3g}, L0={L0}; shortest relation (0 = none up to {Lm}): {hist}; sets with a relation of length<=L0: {viol}/{N}')
