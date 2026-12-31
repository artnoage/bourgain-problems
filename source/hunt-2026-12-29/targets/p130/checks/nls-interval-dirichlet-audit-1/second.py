# Formulas of the second derivation (exact): shift lemma, product lemma, c_k(F') by the geometric series.
import random
from fractions import Fraction as Fr
from math import comb
from classG import Fun, Div, ks, pair, expansion, randlp, br
rng=random.Random(4); H=10**30; worst=0
for t in range(4000):                          # shift lemma
    Q=rng.randint(1,60); S=rng.randint(0,60); s=rng.randint(-S,S); e=rng.choice((1,-1)); c=[Fr(rng.randint(-9,9),9)*Q**k for k in range(6)]
    cs=[c[0]]+[e**m*sum((-1)**(m-k)*comb(m-1,k-1)*Fr(s)**(m-k)*c[k] for k in range(1,m+1)) for m in range(1,6)]
    assert all(abs(cs[m])<=Fr(Q+S)**m for m in range(6))
    for h in (2*(Q+S),-2*(Q+S),7*(Q+S)+3,-10**6):
        rem=abs(sum(c[k]/Fr(e*h+s)**k for k in range(6))-sum(cs[m]/Fr(h)**m for m in range(6)))
        assert rem<=2*(Fr(Q+S)/abs(h))**6; worst=max(worst,float(rem/(Fr(Q+S)/abs(h))**6))
print('shift lemma ok, worst constant',worst); worst=0
for t in range(1500):                          # product lemma
    n=rng.randint(1,6); Q=rng.randint(1,30); C=[[Fr(rng.choice((-1,1))*rng.randint(5,9),9)*Q**k for k in range(6)] for _ in range(n)]
    p=[Fr(1)]
    for c in C:
        q=[Fr(0)]*(len(p)+5)
        for i,a in enumerate(p):
            for j,b in enumerate(c): q[i+j]+=a*b
        p=q
    assert all(abs(p[k])<=comb(k+n-1,k)*Fr(Q)**k for k in range(6))
    for h in (4*Q,-4*Q,9*Q+1): assert abs(sum(p[k]/Fr(h)**k for k in range(6,len(p))))<=2**(n+6)*(Fr(Q)/abs(h))**6
print('product lemma ok')
bad=0; n=0
for t in range(400):                           # c_k(F') for F'=F/D (without -i)
    mu=rng.choice((0,1,2,3)); F=Fun('S%d'%t,mu,(4,6)); lp=randlp(rng,rng.choice((4,6)),rng.choice((1,3,9,40))); c,p,Dp=ks(lp)
    if c==0 and p==0: continue
    q=(len(lp)+2)*max(br(x) for x,_ in lp); cF=expansion(F,lp,H,1); cG=expansion(Div(F,lambda x:True),lp,H,-1)
    if c==0:
        tau=Fr(p*p+Dp,2*p); assert abs(tau)<=Fr(q*q,8)
        pred=[-Fr(1,2*p)*sum(tau**(k-1-l)*cF[l] for l in range(k)) for k in range(6)]
    else:                                      # 1/D = -+ (z^2/2) sum a_j z^j
        sg=-1 if c==2 else 1; A,Bq=(Fr(p),-Fr(p*p-Dp,2)) if c==2 else (Fr(-p),-Fr(p*p+Dp,2))
        a=[Fr(1),A]; 
        for j in range(2,6): a.append(A*a[-1]+Bq*a[-2])
        assert all(abs(a[j])<=Fr(137*q,100)**j for j in range(6))
        pred=[Fr(sg,2)*sum(a[k-2-l]*cF[l] for l in range(k-1)) for k in range(6)]
    n+=1
    for k in range(6):
        assert abs(pred[k])<=Fr(4,7)*Fr(q)**(2*k-2)*(1+Fr(1,10**6)); assert abs(pred[k]-cG[k])*Fr(H)**(6-k)<=10**5*Fr(q)**12
print("c_k(F') by the geometric series:",n,'cases ok (compared with the expansion for h<0)')
