import random, math
from collections import defaultdict
random.seed(5); s=0.1
def test_weights(T=200000):
    bad=0
    for _ in range(T):
        n=random.randint(1,7); I=[10**random.uniform(-12,0) for _ in range(n)]; g=[max(1,10**random.uniform(-3,6)) for _ in range(n)]
        A=set(random.sample(range(n),random.randint(0,n))); B=set(random.sample(range(n),random.randint(0,n))); k=random.randrange(n)
        Wk=lambda A:max((I[k]/I[j])**s for j in A|{k})*max(g[j]**2/g[k]**2 for j in A|{k})
        Wb=lambda A:max((I[k]/I[j])**(s/2) for j in A|{k})
        W=lambda A:max(I[j]**-s for j in A)*max(g[j]**2 for j in A)
        g0=lambda A:max([1.0]+[g[j] for j in A]) if A else 1.0
        t=1+1e-12
        if Wk(A|B)>Wk(A)*Wk(B)*t: bad+=1
        if Wb(A)>Wk(A)*t: bad+=1
        if Wb(A)*g0(B)**s>g[k]**s*Wk(A|B)*t: bad+=1
        if g0(B)>g[k]*Wk(B)**0.5*t: bad+=1
        if k in A and I[k]**-s*Wb(A)>max(I[j]**-s for j in A)*t: bad+=1
        if k in A and I[k]**-s*Wb(A)*g0(A)*g0(B)**s>W(A|B)*t: bad+=1
    print("weight inequalities, violations:",bad)
test_weights()
def test_bracket(T=300):
    worst=0
    for _ in range(T):
        n=10; I=[10**random.uniform(-14,0) for _ in range(n)]; L=random.randint(0,3); Lp=random.randint(0,3)
        def rnd(L):
            F={}
            for _ in range(60):
                a=random.randrange(n); S=[j for j in range(a,min(n,a+L+1)) if random.random()<0.7] or [a]
                l=[0]*n;m=[0]*n
                for j in S: l[j]=random.randint(-2,2); m[j]=random.randint(0,3)
                if not any(l) and not any(m): continue
                sup=[j for j in range(n) if l[j] or m[j]]
                F[(tuple(l),tuple(m))]=min(I[j] for j in sup)*10**random.uniform(-4,0)*(1+random.random())*random.choice([1,1j,-1])
            return F
        F=rnd(L);G=rnd(Lp); sig=random.uniform(0.3,2); d=random.uniform(0.05,min(1,sig))
        H=defaultdict(complex)
        for (l,m),f in F.items():
            for (lp,mp),g in G.items():
                for k in range(n):
                    w=l[k]*mp[k]-m[k]*lp[k]
                    if w: H[(tuple(x+y for x,y in zip(l,lp)),tuple(m[i]+mp[i]-(i==k) for i in range(n)))]+=1j*w*f*g/I[k]
        def N(F,sig):
            r=[0]*n
            for (l,m),f in F.items():
                a=abs(f)**s*math.exp(s*sig*(sum(map(abs,l))+sum(m)))
                for k in range(n):
                    if l[k] or m[k]: r[k]+=a*I[k]**-s
            return r
        NF=N(F,sig);NG=N(G,sig);NH=N(H,sig-d)
        for i in range(n):
            b=(4/d)**2*(NF[i]*sum(NG[k] for k in range(n) if abs(k-i)<=L)+NG[i]*sum(NF[k] for k in range(n) if abs(k-i)<=Lp))
            if NH[i]>0: worst=max(worst,NH[i]/b if b>0 else float('inf'))
    print("Lemma 3.1(b): max of lhs/rhs over random F,G:",worst)
test_bracket()
