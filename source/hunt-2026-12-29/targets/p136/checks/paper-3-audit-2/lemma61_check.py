# Lemma 6.1: run the construction for random J with many near relations; check all claims (exact rational arithmetic for the projections).
import itertools, random, math
from fractions import Fraction as Fr
random.seed(5)
def kappas(m,k):
    def rec(i,left):
        if i==m: yield (); return
        for v in range(-left,left+1):
            for r in rec(i+1,left-abs(v)): yield (v,)+r
    return [q for q in rec(0,k) if any(q)]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def construct(J,r0,k,Ks):
    m=len(J); Ji=list(J); r2=r0*r0; V=[]; chosen=[]; steps=0
    while True:
        lim=4*k*k*r2
        bad=[q for q in Ks if dot(q,Ji)!=0 and dot(q,Ji)**2<=lim]
        if not bad: return Ji,r2,steps,chosen,V
        q=random.choice(bad); qp=[Fr(x) for x in q]
        for v in V:
            c=dot(qp,v)/dot(v,v); qp=[a-c*b for a,b in zip(qp,v)]
        assert any(qp), "kappa in V_i"
        d2=dot(qp,qp); assert d2<=k*k and dot(qp,Ji)==dot(q,Ji)
        c=dot(qp,Ji)/d2; Ji=[a-c*b for a,b in zip(Ji,qp)]
        V.append(qp); chosen.append(q); r2=r2*(1+4*k*k/d2); steps+=1
        D=[a-b for a,b in zip(J,Ji)]; assert dot(D,D)<=r2
        prod=Fr(1)
        for v in V: prod*=dot(v,v)
        assert prod.denominator==1 and prod>=1             # Gram determinant is a positive integer
        assert r2<=(5*k*k)**steps*r0*r0
        assert all(dot(v,Ji)==0 for v in V)
worst=0
for m,k in ((3,6),(4,6),(3,8),(5,6)):
    Ks=kappas(m,k); mx=0; st=0
    for trial in range(40 if m<5 else 8):
        base=random.choice([Fr(1,3),Fr(1,2),Fr(2,7)])
        J=[base*random.choice([1,1,2,Fr(1,2)])+Fr(random.randint(-9,9),10**random.randint(2,7)) for _ in range(m)]
        r0=Fr(1,10**random.randint(3,6))
        Js,r2,s,ch,V=construct(J,r0,k,Ks)
        assert all(dot(q,Js)==0 or dot(q,Js)**2>4*k*k*r2 for q in Ks)
        assert dot(Js,Js)<=dot(J,J)
        mx=max(mx,math.log(float(r2)/float(r0)**2)/2/math.log(k*math.sqrt(5))); st=max(st,s)
    print("modes %d, k=%d, %d vectors kappa: all claims of Lemma 6.1 hold; max steps %d, max log_A(r/r0)=%.2f (allowed %d)"%(m,k,len(Ks),st,mx,m))
