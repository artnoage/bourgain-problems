# exact (rational) test of the greedy resonance lemma: final |P_W J|^2 <= delta_s^2 and delta_s <= delta_0 (K+4r)^s
from fractions import Fraction as Q
import random, itertools, math
def proj_coeffs(basis_orth, x):
    # basis_orth: list of orthogonal vectors (Fractions)
    out=[Q(0)]*len(x)
    for b in basis_orth:
        nb=sum(t*t for t in b); c=sum(s*t for s,t in zip(x,b))/nb
        out=[o+c*t for o,t in zip(out,b)]
    return out
def run(d,r,K,J,delta0,ks):
    orth=[]; prod2=Q(1); delta2=Q(delta0)**2; s=0
    while True:
        found=None
        for k in ks:
            kp=[Q(a)-p for a,p in zip(k,proj_coeffs(orth,[Q(a) for a in k]))]
            if all(t==0 for t in kp): continue
            kJ=sum(a*x for a,x in zip(k,J))
            if kJ*kJ < K*K*delta2:
                found=(k,kp); break
        if not found: break
        k,kp=found; nk2=sum(t*t for t in kp)
        prod2*=nk2; delta2=delta2*Q((K+4*r)**2)/nk2; orth.append(kp); s+=1
        PJ=proj_coeffs(orth,J)
        assert sum(t*t for t in PJ)<=delta2, "projection bound violated"
        assert prod2.denominator==1 and prod2>=1, ("Gram",prod2)
    assert delta2<=Q(delta0)**2*Q((K+4*r)**2)**s
    return s, float(delta2)**.5, float(prod2)
random.seed(3)
for d,r in [(3,2),(4,2),(5,1),(4,3)]:
    rng=range(-2*r,2*r+1)
    ks=[k for k in itertools.product(rng,repeat=d) if 0<sum(map(abs,k))<=2*r]
    random.shuffle(ks)
    for trial in range(6):
        base=[Q(random.randint(1,8),8) for _ in range(d)]
        J=[x+Q(random.randint(-9,9),10**random.randint(2,9)) for x in base]
        print(d,r,run(d,r,2,J,Q(1,10**7),ks), end=' | ')
    print()
