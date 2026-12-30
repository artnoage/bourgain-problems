# second derivation of the weight inequality of Lemma 4.7: psi(x)=(1+x/A)/(1+x/B); claim Omega<=4|mu| (<=2 if |mu|=1), and the text's Omega<=3|mu|. exact rationals
import random
from fractions import Fraction as Fr
random.seed(5)
def phi(j,A,B): return min(max(Fr(1),Fr(j)/A),Fr(B)/A)
def psi(x,A,B): return (1+Fr(x)/A)/(1+Fr(x)/B)
w1=w2=w3=w4=w5=Fr(0); wO=Fr(0); wT=Fr(0)
def cand(A,B):
    r=random.random()
    if r<.25: return random.randint(1,max(1,int(A)))
    if r<.5: return random.randint(1,int(B)+1)
    if r<.75: return int(B)*random.randint(1,50)+random.randint(0,3)
    return random.randint(1,int(B)**2)
for it in range(150000):
    A=Fr(random.choice([1,1,2,3,7,20,100,Fr(3,2)])); B=A*random.choice([Fr(3,2),2,5,16,100,1000])
    x,y=[Fr(random.randint(0,int(3*B)+3),random.randint(1,4)) for _ in range(2)]
    a=random.choice([1,2,3,5,10,40])
    assert psi(x+y,A,B)<=psi(x,A,B)*psi(y,A,B)
    assert psi(a*x,A,B)<=a*psi(x,A,B)
    k=cand(A,B); assert phi(k,A,B)<=2*psi(k,A,B); assert psi(k,A,B)<=2*phi(k,A,B)
    # monomial with d_k=1
    q=random.randint(0,6); d={}
    for _ in range(q):
        i=cand(A,B) if random.random()<.7 else max(1,k+random.randint(-3,3))
        if i==k: continue
        l,m=d.get(i,(0,0)); 
        if random.random()<.8: d[i]=(l+random.choice([-1,1])*random.choice([1,1,2,9]),m)
        else: d[i]=(l,m+1)
    sgn=random.choice([-1,1]); p=sgn*k+sum(i*l for i,(l,m) in d.items())
    if random.random()<.4 and p!=0:        # compensate the momentum by a high mode
        i=abs(p)
        if i!=k:
            l,m=d.get(i,(0,0)); d[i]=(l-(1 if p>0 else -1),m); p=sgn*k+sum(i*l for i,(l,m) in d.items())
    mu=1+sum(abs(l)+2*m for l,m in d.values())
    Om=phi(k,A,B)**2/phi(k,A,B)
    for i,(l,m) in d.items(): Om/=phi(i,A,B)**(abs(l)+2*m)
    Om*=(1+abs(p)/B)/(1+abs(p)/A)
    if Om/(4*mu)>wO: wO=Om/(4*mu)
    if Om/(3*mu)>wT: wT=Om/(3*mu)
    if mu==1: assert Om<=2
print("psi properties ok; worst Omega/(4|mu|) =",float(wO)," worst Omega/(3|mu|) =",float(wT))
