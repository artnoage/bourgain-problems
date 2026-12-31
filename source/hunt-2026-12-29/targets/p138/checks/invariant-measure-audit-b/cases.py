# exact integer test of the inequalities of Section 3 (Case 1 / Case 2, (3.6)) of NOTE-INVARIANT-MEASURE.md
import random, sys
from collections import Counter
def ang(n): return max(1,abs(n))
def test(letters,M,stat):
    # letters: list of (n,s), s=+1/-1 ; contribution of the letter to the index is s
    k=Counter()
    for n,s in letters: k[n]+=s
    k={n:v for n,v in k.items() if v}
    if not k: return
    if sum(k.values())!=0 or sum(n*v for n,v in k.items())!=0: return
    D=sum(n*n*v for n,v in k.items())
    if D==0: 
        stat['D=0']+=1; return
    r=len(letters)
    rem=[]
    for n,v in k.items(): rem+= [(n,1 if v>0 else -1)]*abs(v)
    rem.sort(key=lambda t:-abs(t[0]))
    assert len(rem)%2==0 and len(rem)>=4
    w=[ang(n) for n,_ in rem]
    assert abs(rem[0][0])>=1 and w[0]<=r*w[1]
    Psi=abs(sum(ang(n)**M*v for n,v in k.items()))   # = A|Psi|
    assert Psi<=r*w[0]**M
    # case 1: w3 > w1^(1/2)/(8r)  <=> 64 r^2 w3^2 > w1
    if 64*r*r*w[2]**2>w[0]:
        stat['case1']+=1
        # w2>=w1/r, w3>=w1^(1/2)/(8r) used; |D|>=1
        return
    stat['case2']+=1
    assert w[0]>=64*r*r>=1024
    s3=sum(s*n for n,s in rem[2:])
    assert 8*abs(s3)*8*abs(s3)<=w[0] and 256*abs(s3)<=w[0]
    assert 256*sum(n*n for n,_ in rem[2:])<=w[0]
    assert 2*w[1]>=w[0]
    assert (r*w[2]**M)**2<=w[0]**M
    e1,e2=rem[0][1],rem[1][1]
    if e1!=e2:
        stat['case2 opposite']+=1
        assert s3!=0
        assert abs(D)>=abs(s3)*w[0]
        assert Psi<=M*abs(s3)*w[0]**(M-1)+w[0]**(M-1)
        assert 2*Psi<=M*w[0]**(M-2)*(abs(D)+r*w[2]**2)+2*r*w[2]**M   # second derivation of (3.6)
        stat['second derivation']+=1
    else:
        stat['case2 equal']+=1
        assert abs(D)>=w[0]**2
        assert Psi<=3*w[0]**M
    assert Psi<=(M+1)*w[0]**(M-2)*abs(D)
    q=Psi/(w[0]**(M-2)*abs(D)); stat['max ratio M=%d'%M]=max(stat.get('max ratio M=%d'%M,0),q/(M+1))
random.seed(1)
stat=Counter()
for it in range(400000):
    r=random.choice([4,4,6,6,8,10,12])
    M=random.choice([2,3,4,6,10,25,60])
    typ=random.random()
    # big letter(s) and small ones
    B=10**random.choice([1,2,3,4,5,6,8,10])
    small=max(1,int((B**0.5)/(8*r))) if typ<0.7 else random.choice([1,3,10,100])
    n1=random.randint(1,B)*random.choice([1,-1])
    lets=[(n1,1)]
    signs=[1]*(r//2-1)+[-1]*(r//2)
    random.shuffle(signs)
    # letter 2 determined by momentum
    others=[(random.randint(-small,small),s) for s in signs[1:]]
    s2=signs[0]
    P=n1+sum(n*s for n,s in others)
    n2=-P*s2
    lets=lets+[(n2,s2)]+others
    # conserve charge
    if sum(s for _,s in lets)!=0: continue
    test(lets,M,stat)
print(dict(stat))
