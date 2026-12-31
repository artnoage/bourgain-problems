# Lemma 5.2 (b),(c) in the true regime theta=1/100, X ~ 2^{10100...20000} (big integers, mpmath with high precision),
# near legs small random integers, far legs constructed from the momentum relation. All cases of the proof are generated,
# also two equal far legs, far legs n and -n, and the borderline D_2 ~ X^{1-theta}.
import random, mpmath as mp
from collections import Counter
random.seed(3)
def run(theta_inv, bits, trials):
    mp.mp.prec=max(4*bits,2000)//2*2
    th=mp.mpf(1)/theta_inv
    worst=mp.mpf(0); worstb=None; minT=None; stat=Counter()
    for tr in range(trials):
        near=Counter()
        q0=random.randint(1,8); Q=random.choice([5,50,1000,10**6])
        for _ in range(q0): near[random.randint(-Q+1,Q-1)]+=random.choice([-1,1])
        R1=sum(n*c for n,c in near.items()); 
        typ=random.choice(['same2','same3','opp2','three','three','three','threeborder','threeclose'])
        X0=random.getrandbits(bits)|(1<<(bits-1)); sgn=random.choice([-1,1])
        far=Counter()
        if typ=='opp2':
            # f1-f2=-R1
            if R1==0: continue
            f1=sgn*X0; f2=f1+R1; far[f1]+=1; far[f2]-=1
        elif typ=='same2':
            f1=X0; far[f1]+=1; far[-R1-f1]+=1
        elif typ=='same3':
            f1=X0; f2=random.choice([-1,1])*random.getrandbits(bits-random.choice([0,1,5,bits//2])); far[f1]+=1; far[f2]+=1; far[-R1-f1-f2]+=1
        else:
            if typ=='three': g2=random.choice([-1,1])*random.getrandbits(random.choice([bits-1,bits-3,bits//2,bits-bits//50]))
            elif typ=='threeborder': g2=random.choice([-1,1])*random.getrandbits(int(bits*(1-1.0/theta_inv))+random.randint(-3,3))
            else: g2=random.choice([-1,1])*random.randint(Q,20*Q)
            g1=sgn*X0; g3=g1+g2+R1; far[g1]+=1; far[g2]+=1; far[g3]-=1
        k=Counter()
        for n,c in near.items(): k[n]+=c
        ok=all(abs(n)>=Q for n in far)
        if not ok: continue
        for n,c in far.items(): k[n]+=c
        k={n:c for n,c in k.items() if c}
        # gauge condition sum k =0: add near leg at modes with total momentum 0: adjust with mode 0
        s=sum(k.values()); 
        k[0]=k.get(0,0)-s; k={n:c for n,c in k.items() if c}
        if not k: continue
        assert sum(k.values())==0 and sum(n*c for n,c in k.items())==0
        farn=sum(abs(c) for n,c in k.items() if abs(n)>=Q)
        if farn>3 or farn==0: continue
        q=sum(map(abs,k.values())); X=max(abs(n) for n in k)
        if X<12*q*q*Q*Q: continue
        T=abs(sum(c*n*n for n,c in k.items()))
        if T<X: print('VIOLATION of (b)',typ,k if bits<100 else ''); 
        lam=lambda n: 2*mp.mpf(abs(n))**th if n else mp.mpf(0)
        LX=lam(X)
        S=abs(mp.fsum(c*mp.e**(lam(n)-LX) for n,c in k.items()))
        ratio=S*mp.mpf(1+X)**(2-th)/T
        stat[typ]+=1
        if ratio>worst: worst=ratio; worstb=typ
        r=mp.mpf(T)/X
        if minT is None or r<minT: minT=r
    print('theta=1/%d bits=%d'%(theta_inv,bits),'cases',dict(stat),'max of |sum k_n/a_n| a_X <X>^{2-theta}/|k.n^2| =',mp.nstr(worst,6),'(',worstb,'), min |k.n^2|/X =',mp.nstr(minT,6))
run(100,10200,400); run(100,14000,300); run(100,20000,200); run(10,2000,800); run(5,1200,1500); run(3,600,2000)
