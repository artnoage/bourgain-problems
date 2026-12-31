# brute-force / random test of Lemma 15.1 (general convex L, slope >= 2) and Lemma 14.3
import random, math, itertools
random.seed(1)
def make_L(kind, M0, Cst, al, rnd):
    # returns L (function of t>=0) and slope bound M(w)
    if kind=='power':
        M=M0
        return (lambda t: M*t)
    if kind=='pow2':
        # L' = M0*(1+t)^al
        return (lambda t: M0*((1+t)**(1+al)-1)/(1+al))
    if kind=='jump':
        # piecewise constant slope with jumps, bounded by Cst(1+t)^al
        ts=sorted([0]+[rnd.uniform(0,6) for _ in range(4)])
        sl=[]
        cur=M0
        for tt in ts:
            up=Cst*(1+tt)**al
            cur=max(cur, rnd.uniform(M0,up))
            sl.append(cur)
        def L(t):
            s=0
            for i,tt in enumerate(ts):
                hi=ts[i+1] if i+1<len(ts) else float('inf')
                if t>tt:
                    s+=sl[i]*(min(t,hi)-tt)
            return s
        return L
def rand_lambda(r, R, rnd):
    # random letters (mode,sign) with sum sign=0, sum sign*mode=0
    while True:
        h=r//2
        signs=[1]*h+[-1]*h
        modes=[rnd.choice([rnd.randint(-R,R), rnd.randint(-5,5)]) for _ in range(r-1)]
        s=sum(a*b for a,b in zip(signs[:-1],modes))
        modes.append(s)   # last sign -1: sum - s =0
        if abs(s)<=5*R:
            return list(zip(modes,signs))
def reduce(lam):
    from collections import Counter
    c=Counter()
    for n,s in lam: c[n]+=s
    out=[]
    for n,k in c.items():
        out+= [(n,1 if k>0 else -1)]*abs(k)
    return out
worst=0
cnt=0
rnd=random.Random(5)
for it in range(400000):
    r=rnd.choice([4,4,4,6,6,8])
    R=rnd.choice([3,6,20,200,3000])
    lam=rand_lambda(r,R,rnd)
    red=reduce(lam)
    if not red: continue
    D=sum(s*n*n for n,s in red)
    if D==0: continue
    kind=rnd.choice(['power','pow2','jump'])
    M0=rnd.choice([2,2.5,4,10]); al=rnd.choice([0,0.3,0.9]); Cst=M0*rnd.choice([1,2,5])
    L=make_L(kind,M0,Cst,al,rnd)
    if kind=='pow2': Cst=M0
    if kind=='power': al=0; Cst=M0
    red.sort(key=lambda x:-abs(x[0]))
    w=[max(1,abs(n)) for n,_ in red]
    W=lambda x: L(math.log(x))
    # scaled by exp(-L(log w1))
    ref=W(w[0])
    Psi=sum(s*math.exp(W(max(1,abs(n)))-ref) for n,s in red)
    Mw=Cst*(1+math.log(w[0]))**al
    rhs=r*Mw/w[0]**2*w[2]**2
    q=abs(Psi)/abs(D)/rhs
    cnt+=1
    if q>worst:
        worst=q; print(it,kind,M0,Cst,al,red,D,"ratio",q)
print("tests",cnt,"worst ratio",worst)
