# Lemma 4.2(b),(c) at the places where Sections 7, 9 use them: random k in the lattice with at most three far legs.
# (b): |k.n^2|>=X ; (c): |sum k_n G(n)|/G(X) <= p X^{theta-2} |k.n^2| with p = const*(q^2Q^2+1): measure the smallest const.
import random
from collections import Counter
from mpmath import mp, mpf, exp, log
mp.dps=80
random.seed(4)
res={}
bad=0; tot=0; mx=Counter(); arg={}
for trial in range(60000):
    theta=mpf(random.choice(['0.01','0.005','0.002']))
    Q=random.choice([5,20,100,10**4,10**8]); half=random.choice([2,3,3,4,6]); q=2*half
    nfar=random.choice([1,2,2,3,3,3])
    near=[random.randint(-Q+1,Q-1) for _ in range(q-nfar)]
    # signs: far legs get signs, near legs the rest, total zero
    sg=[1]*half+[-1]*half; random.shuffle(sg)
    sf=sg[:nfar]; sn=sg[nfar:]
    X0=12*q*q*Q*Q
    far=[]
    for _ in range(nfar-1): far.append(random.choice([-1,1])*int(X0*mp.mpf(10)**random.uniform(-3,30)))
    if nfar==3 and random.random()<0.3: far[1]=far[0]+random.randint(-5,5)
    if nfar==3 and random.random()<0.2: far[1]=-far[0]+random.randint(-5,5)
    # last far leg from momentum
    R=sum(a*b for a,b in zip(sf,far))+sum(a*b for a,b in zip(sn,near))
    far.append(-R*sf[-1])
    k=Counter()
    for a,b in zip(sf+sn,far+near): k[b]+=a
    k={n:c for n,c in k.items() if c}
    if not k: continue
    assert sum(k.values())==0 and sum(n*c for n,c in k.items())==0
    if sum(abs(c) for n,c in k.items() if abs(n)>=Q)>3: continue
    qq=sum(abs(c) for c in k.values()); X=max(abs(n) for n in k)
    if X<12*qq*qq*Q*Q: continue
    kn2=abs(sum(c*n*n for n,c in k.items()))
    tot+=1
    if kn2<X: bad+=1; print('violation of (b)',k)
    # growth condition used in (c): e^{(1-2^{-theta})x^theta}>=x^3 for x>=p/4 ; take lambda_0-free test only when X large enough
    xt=mpf(X)**theta
    if (1-mpf(2)**(-theta))*(mpf(X)/4)**theta<3*log(mpf(X)/4): 
        continue
    S=sum(c*exp(2*(abs(mpf(n))**theta if n else 0)-2*xt) for n,c in k.items())
    ratio=abs(S)/(mpf(X)**(theta-2)*kn2)/(qq*qq*Q*Q+1)
    nf=sum(abs(c) for n,c in k.items() if abs(n)>=Q)
    if ratio>mx[nf]: mx[nf]=ratio; arg[nf]=(float(theta),Q,qq,float(log(mpf(X))))
print('cases',tot,'violations of (b):',bad,' sup of ratio/(q^2Q^2+1) by number of far legs:',{a:float(b) for a,b in mx.items()},arg)
