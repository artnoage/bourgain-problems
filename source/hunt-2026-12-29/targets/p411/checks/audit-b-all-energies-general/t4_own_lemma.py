# Own proof of the quotient lemma (replacement of AE Lemma 5.2 without Hall's theorem): exact test with rationals
from fractions import Fraction as Fr
import random
random.seed(11)
def defect(pi,ze):
    pts=sorted(set(pi)); w=0
    for a in range(len(pts)):
        for b in range(a,len(pts)):
            g=sum(pts[a]<=x<=pts[b] for x in pi); f=sum(pts[a]<=x<=pts[b] for x in ze)
            w=max(w,g-f)
    return w
tests=0; maxdef=0; unb=0
for _ in range(4000):
    P=random.randint(1,14); Z=random.randint(0,16)
    D=random.choice([7,20,1000])
    pi=sorted(Fr(random.randint(-D,D),D) for _ in range(P)); ze=sorted(Fr(random.randint(-D,D),D) for _ in range(Z))
    n=max(defect(pi,ze),1)
    pts=sorted(set(pi)|set(ze))
    Dv=0; I=0; prevE=0; prevI=0
    atoms=[]; opened={}; ints={j:[] for j in range(1,n+1)}
    for x in pts:
        Dv+=ze.count(x)-pi.count(x)
        I=max(I,Dv); E=I-Dv
        assert 0<=E<=n,(E,n)
        atoms+= [x]*(I-prevI)
        for j in range(1,n+1):
            if prevE<j<=E: opened[j]=x
            if E<j<=prevE: ints[j].append((opened.pop(j),x))
        prevE=E; prevI=I
    assert len(opened)<=n
    unb=max(unb,len(opened))
    # divisor identity: zeros-poles
    from collections import Counter
    lhs=Counter(); 
    for z in ze: lhs[z]+=1
    for q in pi: lhs[q]-=1
    rhs=Counter()
    for a in atoms: rhs[a]+=1
    for j in ints:
        for (a,b) in ints[j]: rhs[a]-=1; rhs[b]+=1
    for j,a in opened.items(): rhs[a]-=1
    assert all(lhs[k]==rhs[k] for k in set(lhs)|set(rhs))
    # residues of R_j=prod (u-a)/(u-b) at b: positive, sum <= 2
    for j in ints:
        L=ints[j]; tot=Fr(0)
        for i,(a,b) in enumerate(L):
            c=b-a
            for k,(a2,b2) in enumerate(L):
                if k!=i: c*=(b-a2)/(b-b2)
            assert c>0; tot+=c
        assert tot==sum(b-a for a,b in L) and tot<=2
    tests+=1; maxdef=max(maxdef,n)
print("ok:",tests,"random configurations, largest defect",maxdef,", largest number of unbounded intervals",unb)
