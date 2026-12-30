# Lemma 8.2 (adapted point J*): exact rational arithmetic, all kappa in R_6 supported in [-L,L], random and adversarial J.
import itertools, random
from fractions import Fraction as Fr
random.seed(11)
def R6(L):
    m=list(range(-L,L+1)); by={}
    for t in itertools.combinations_with_replacement(range(len(m)),3):
        by.setdefault((sum(m[i] for i in t),sum(m[i]**2 for i in t)),[]).append(t)
    S=set()
    for l in by.values():
        for A in l:
            for B in l:
                if A!=B:
                    k=[0]*len(m)
                    for i in B:k[i]+=1
                    for i in A:k[i]-=1
                    if any(k): S.add(tuple(k))
    return sorted(S)
dot=lambda a,b: sum(x*y for x,y in zip(a,b))
def run(L,J,r0,Kset):
    Jc=list(J); r2=r0*r0; S=[]; steps=0; detprod=Fr(1)
    while True:
        bad=[k for k in Kset if 0<dot(k,Jc)**2<=144*r2]
        if not bad: break
        k=random.choice(bad); kk=[Fr(x) for x in k]
        for s in S:
            p=dot(kk,s)/dot(s,s); kk=[x-p*y for x,y in zip(kk,s)]
        d2=dot(kk,kk); assert d2>0 and d2<=36
        assert dot(kk,Jc)==dot(k,Jc)
        p=dot(kk,Jc)/d2; new=[x-p*y for x,y in zip(Jc,kk)]
        assert dot([x-y for x,y in zip(new,Jc)],[x-y for x,y in zip(new,Jc)])<=144*r2/d2
        S.append(kk); Jc=new; r2=r2*(1+144/d2); detprod*=d2; steps+=1
        assert dot([x-y for x,y in zip(J,Jc)],[x-y for x,y in zip(J,Jc)])<=r2
        assert dot(Jc,Jc)<=dot(J,J)
        assert detprod>=1 and r2<=Fr(180)**steps*r0*r0/detprod
    assert steps<=2*L+1
    for k in Kset:
        x=dot(k,Jc); assert x==0 or x*x>144*r2
    return steps,float((r2/(r0*r0)))**.5
for L in range(2,9):
    Kset=R6(L); n=2*L+1; mx=0; cnt=0; st=[]
    for trial in range(60 if L<7 else 25):
        typ=trial%3
        if typ==0: J=[Fr(random.randint(0,1000),1000*(1+abs(i-L))**3) for i in range(n)]
        elif typ==1: J=[Fr(1)+Fr(random.randint(-50,50),1000) for i in range(n)]
        else: J=[Fr(random.randint(0,3),1+abs(i-L)) +Fr(random.randint(-9,9),2000) for i in range(n)]
        r0=Fr(1,random.choice([100,1000,10000]))
        s,q=run(L,J,r0,Kset); st.append(s); mx=max(mx,q)
    print("L=%d #R6=%d max steps %d (<=%d), max r/r0=%.3g, A^(2L+1)=%.3g : all assertions hold"%(L,len(Kset),max(st),2*L+1,mx,180**(L+.5)))
