"""
Test 3.  Lemma A.1(c): w4(lambda) <= w1^{1/2}/(8r), w1 >= N_* = max(1,||V||^2)  ==>  |D(lambda)| >= w1/4.

Worst case in V: |D(k)| >= |D0(k)| - |k| v with v = sqrt(w1) (the largest ||V|| that is allowed for this w1).
(1) exhaustive for r=4 (w4 = 1) and w1 in a range, all n2,n3;
(2) exhaustive over (n2,n3 | small letters) for r=6,8, for w1 near the threshold (8 r w4)^2;
(3) random for larger r, larger w4.
Exact scaled integers for |n|^e (rigorous error r units of 2^-S).
"""
import mpmath as mp, random, itertools, time, sys
mp.mp.dps = 60
S = 120; one=1<<S
random.seed(7)
t0=time.time()
def table(e,N):
    e=mp.mpf(e)
    return [int(mp.floor(mp.power(n,e)*one)) if n>0 else 0 for n in range(N+1)]

def check(letters,pw):
    """letters: list of (sign,mode), no conjugate pair assumed not yet; returns ratio (|D0|-|k|v)/(w1/4) or None"""
    k={}
    for s,n in letters: k[n]=k.get(n,0)+s
    k={n:c for n,c in k.items() if c}
    if not k: return None
    assert sum(k.values())==0 and sum(n*c for n,c in k.items())==0
    w1=max(max(1,abs(n)) for n in k)
    r=len(letters)
    w4=sorted((max(1,abs(n)) for s,n in letters),reverse=True)[3]
    if (8*r*w4)**2>w1: return None
    absk=sum(abs(c) for c in k.values())
    D0=abs(sum(c*pw[abs(n)] for n,c in k.items()))/one
    v=w1**0.5
    return (D0-absk*v)/(w1/4), D0/w1, k, w1

# (1)
for es_ in ('2','2.2','3','4.5'):
    pw=table(es_,1200)
    best=(1e99,)
    cnt=0
    for w1 in list(range(1024,1031))+[1090,1100]:
        n1=w1
        for n4 in (-1,0,1):
            for signs in ((1,-1,-1),(-1,1,-1),(-1,-1,1)):   # signs of n2,n3,n4 ; total charge 0 with n1:+
                s2,s3,s4=signs
                # n1 + s2 n2 + s3 n3 + s4 n4 = 0
                for n2 in range(-w1,w1+1):
                    n3=-(n1+s2*n2+s4*n4)*s3
                    if abs(n3)>w1: continue
                    res=check([(1,n1),(s2,n2),(s3,n3),(s4,n4)],pw)
                    if res is None: continue
                    cnt+=1
                    if res[0]<best[0]: best=res
    print(f"r=4 e={es_}: {cnt} monomials, min (|D0|-|k|sqrt(w1))/(w1/4) = {best[0]:.3f}, |D0|/w1={best[1]:.3f} at k={best[2]}",flush=True)
    assert best[0]>=1

# (2)
for r in (6,8):
    base=(8*r)**2
    for es_ in ('2','2.5','3'):
        pw=table(es_,base+40)
        best=(1e99,); cnt=0
        for w1 in (base,base+1,base+7):
            for small in itertools.combinations_with_replacement([(s,n) for s in (1,-1) for n in (-1,0,1)], r-3):
                ch=sum(s for s,n in small); mom=sum(s*n for s,n in small)
                for s2,s3 in ((1,1),(1,-1),(-1,1),(-1,-1)):
                    if 1+s2+s3+ch!=0: continue
                    for n2 in list(range(-w1,-w1+30))+list(range(-30,31))+list(range(w1-30,w1+1))+list(range(w1//2-10,w1//2+10)):
                        n3=-(w1+s2*n2+mom)*s3
                        if abs(n3)>w1: continue
                        res=check([(1,w1),(s2,n2),(s3,n3)]+list(small),pw)
                        if res is None: continue
                        cnt+=1
                        if res[0]<best[0]: best=res
        print(f"r={r} e={es_}: {cnt} monomials, min ratio = {best[0]:.3f}, |D0|/w1={best[1]:.3f}, k={best[2]}",flush=True)
        assert best[0]>=1

# (3)
best=(1e99,); cnt=0
for trial in range(200000):
    r=random.choice((4,6,8,10,12,14,20))
    w4=random.choice((1,1,2,3,5,8))
    w1=(8*r*w4)**2+random.choice((0,1,2,5,17,random.randrange(1,10**5)))
    es_=random.choice((2.0,2.0,2.1,2.5,3.0,4.0,6.0))
    small=[(random.choice((1,-1)),random.randint(-w4,w4)) for _ in range(r-3)]
    ch=sum(s for s,n in small); mom=sum(s*n for s,n in small)
    opts=[(a,b) for a in (1,-1) for b in (1,-1) if 1+a+b+ch==0]
    if not opts: continue
    s2,s3=random.choice(opts)
    t=random.random()
    if t<.4: n2=w1-random.randint(0,3)
    elif t<.6: n2=-w1+random.randint(0,3)
    elif t<.8: n2=random.randint(-5,5)
    else: n2=random.randint(-w1,w1)
    n3=-(w1+s2*n2+mom)*s3
    if abs(n3)>w1: continue
    letters=[(1,w1),(s2,n2),(s3,n3)]+small
    k={}
    for s,n in letters: k[n]=k.get(n,0)+s
    k={n:c for n,c in k.items() if c}
    if not k: continue
    W1=max(max(1,abs(n)) for n in k)
    ww4=sorted((max(1,abs(n)) for s,n in letters),reverse=True)[3]
    if (8*r*ww4)**2>W1: continue
    D0=abs(mp.fsum(c*mp.power(abs(n),es_) if n else 0 for n,c in k.items()))
    absk=sum(abs(c) for c in k.values())
    q=float((D0-absk*mp.sqrt(W1))/(mp.mpf(W1)/4)); cnt+=1
    if q<best[0]: best=(q,float(D0/W1),k,W1,r,es_)
    assert q>=1,(k,W1,r,es_,q)
print(f"random: {cnt} monomials, min ratio {best}",flush=True)
print("time",time.time()-t0)
