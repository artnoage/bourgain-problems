import random, math
import numpy as np
random.seed(5); rng=np.random.default_rng(5)
# (B.13) in logarithms (base 2)
bad=0; mx=-1e9
for _ in range(500000):
    mn=random.randint(1,2000); mn1=-(-5*mn//4)
    ltau=-random.uniform(0,3*mn1)
    gn=max(0,-mn-ltau); gn1=max(0,-mn1-ltau); chi=-0.99*mn1
    A=3+mn+chi+gn
    L=gn1+min(0,A); mx=max(mx,L-A); bad+= L>A+1e-9
print('(B.13): violations',bad,'  max log2(lhs/rhs) =',mx)
# Lemma 24(b): P(|l.omega|<=chi) <= 4*2^{m_n} g_n(l) chi, omega_j = v_j + zeta_j, sum_i sup|d_i zeta_j| <= 1/2
worst=0
for trial in range(300):
    n=random.randint(1,5); mn=random.choice([2,3,4])
    # tau_j arbitrary <= 1/4 (m_0=2); b_{n,j} = tau_j 2^{-i} <= 2^{-mn}
    tau=[2.0**(-random.uniform(2,7)) for _ in range(n)]
    b=[]
    for t in tau:
        i=0
        while t*2.0**-i>2.0**-mn: i+=1
        b.append(t*2.0**-i)
    b=np.array(b); g=[max(1,2.0**-mn/t) for t in tau]
    l=np.zeros(n,int)
    while not l.any(): l=rng.integers(-3,4,size=n)
    v0=rng.uniform(-1,1,size=n)
    # adversarial zeta: zeta_j = -(1/2)*sum_i p_{ji} s_i (v_i) with sum_i |p_ji| = 1/2, reduces the derivative along sgn(l)
    P=np.zeros((n,n))
    for j in range(n):
        w=rng.dirichlet(np.ones(n))*0.5
        P[j]=-np.sign(l[j])*np.sign(l)*w if random.random()<0.7 else w*rng.choice([-1,1],size=n)
    # best centre: choose constant such that l.omega vanishes inside the box
    M=400000
    v=v0+rng.uniform(-1,1,size=(M,n))*b
    om=v+ (np.sin(3*(v-v0))/3)@P.T*0 + (v-v0)@P.T
    val=om@l
    c=np.median(val)
    gl=max([g[j] for j in range(n) if l[j]!=0])
    width=np.abs(val-c).max()
    for frac in (0.02,0.1,0.3):
        chi=frac*width
        p=np.mean(np.abs(val-c)<=chi)
        worst=max(worst,p/min(1e9,(4*2.0**mn*gl*chi)))
print('Lemma 24(b): largest ratio probability/bound =',worst)
