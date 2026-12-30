# AE Lemma 5.2: Hall injection, c_i>0, sum c_i, Boole identity (exact via polynomial roots), bounds (5.3); random tests in high precision
import mpmath as mp, random, itertools
mp.mp.dps=60
random.seed(3)
def matching(J,zer):
    # Hall / augmenting paths: assign to each interval a zero (with multiplicity)
    match={}
    def aug(i,seen):
        for z in range(len(zer)):
            if J[i][0]<=zer[z]<=J[i][1] and z not in seen:
                seen.add(z)
                if z not in match or aug(match[z],seen):
                    match[z]=i; return True
        return False
    ok=all(aug(i,set()) for i in range(len(J)))
    return ok,{i:z for z,i in match.items()}
def defect_ok(pi,ze,nn):
    pts=sorted(set(pi))
    for a in range(len(pts)):
        for b in range(a,len(pts)):
            g=sum(pts[a]<=x<=pts[b] for x in pi); f=sum(pts[a]<=x<=pts[b] for x in ze)
            if f<g-nn: return False
    return True
cnt=0; tried=0
while cnt<60:
    tried+=1
    P=random.randint(3,16); nn=random.randint(1,4); us=1
    pi=sorted(random.choice([random.uniform(-1,1),round(random.uniform(-1,1),1)]) for _ in range(P))
    ze=sorted(random.choice([random.uniform(-1,1),random.choice(pi)]) for _ in range(random.randint(max(P-nn,0),P+3)))
    if not defect_ok(pi,ze,nn): continue
    cnt+=1
    n1=nn+1
    J=[(pi[i],pi[i+n1]) for i in range(P-n1)]
    ok,m=matching(J,ze)
    assert ok, (pi,ze,nn)
    for j in range(n1):
        I=[i for i in range(P-n1) if i%n1==j]
        if not I: continue
        p=[mp.mpf(pi[i]) for i in I]; z=[mp.mpf(ze[m[i]]) for i in I]
        # strict interlacing up to a tiny perturbation
        if any(p[a]==z[a] for a in range(len(I))) or any(z[a]==p[a+1] for a in range(len(I)-1)): continue
        c=[]
        for a in range(len(I)):
            t=z[a]-p[a]
            for b in range(len(I)):
                if b!=a: t*=(z[a]-p[b])/(z[a]-z[b])
            c.append(t)
        assert all(x>0 for x in c), c
        assert abs(sum(c)-sum(z[a]-p[a] for a in range(len(I))))<mp.mpf(10)**-40
        assert sum(c)<=2
print("Hall + positivity of residues: ok in",cnt,"random cases (",tried,"tried)")
# Boole: |{|sum c/(u-z)|>L}| = 2 sum c / L
for _ in range(20):
    n=random.randint(1,6); z=sorted(mp.mpf(random.uniform(-1,1)) for _ in range(n)); c=[mp.mpf(random.random()) for _ in range(n)]; L=mp.mpf(10)**random.randint(0,3)
    def roots(Lam):
        # Lam*prod(u-z)-sum c_i prod_{k!=i}(u-z_k)=0
        import functools
        def mul(a,b):
            r=[mp.mpf(0)]*(len(a)+len(b)-1)
            for i,x in enumerate(a):
                for j,y in enumerate(b): r[i+j]+=x*y
            return r
        prod=lambda zs: functools.reduce(mul,[[mp.mpf(1),-x] for x in zs],[mp.mpf(1)])
        A=[Lam*x for x in prod(z)]
        for i in range(n):
            q=prod(z[:i]+z[i+1:])
            for k in range(len(q)): A[k+1]-=c[i]*q[k]
        return sorted(mp.re(r) for r in mp.polyroots(A,maxsteps=500,extraprec=400))
    r1=roots(L); r2=roots(-L)
    meas=sum(a-b for a,b in zip(r1,z))+sum(b-a for a,b in zip(r2,z))
    assert abs(meas-2*sum(c)/L)<mp.mpf(10)**-30
print("Boole identity ok")
