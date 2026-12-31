# S.6 Case 2: lower bounds of |D(lambda)| for real e>=2 and bounded V with the constants claimed; also x^e-y^e>=(x-y)x^{e-1}
import random
from mpmath import mp, mpf
mp.dps=50
random.seed(7)
def trial():
    e=mpf(random.choice([2,2.0001,2.5,3,4,7.3,20]))
    r=random.choice([4,5,6,8,10])
    w1min=(8*r)**2
    w1=random.choice([w1min,w1min+random.randint(0,50),random.randint(w1min,10**6)])
    Vn=mpf(random.random())*mpf(w1)**mpf('0.5')   # ||V||<=w1^{1/2}
    h=int((mpf(w1)**mpf('0.5'))/(8*r))
    t=random.choice([2]+[x for x in range(2,r-1)])  # number of letters with i>=3
    # total number of remaining letters t+2<=r, even; charges sum 0; momentum 0
    if (t+2)%2: t-=1
    if t<2: return None
    n1=w1
    s1=1
    s2=random.choice([-1,1])
    sg=[random.choice([-1,1]) for _ in range(t)]
    # adjust charges: sum must be zero
    tot=s1+s2+sum(sg)
    idx=list(range(t)); random.shuffle(idx)
    for i in idx:
        if tot>0 and sg[i]==1: sg[i]=-1; tot-=2
        elif tot<0 and sg[i]==-1: sg[i]=1; tot+=2
    if tot!=0: return None
    ns=[random.randint(-h,h) for _ in range(t)]
    sig=sum(a*b for a,b in zip(sg,ns))
    # s1 n1+s2 n2=-sig
    n2=-s2*(sig+s1*n1)
    if abs(n2)>n1: 
        return None
    # no conjugate pairs
    L=[(n1,s1),(n2,s2)]+list(zip(ns,sg))
    for i in range(len(L)):
        for j in range(i):
            if L[i][0]==L[j][0] and L[i][1]==-L[j][1]: return None
    V={}
    D=mpf(0)
    worst=mpf(0)
    k={}
    for n,s in L:
        k[n]=k.get(n,0)+s
    D0=sum(s*mpf(abs(n))**e for n,s in L)
    # adversarial V: V_n=-sign(D0)*sign(k_n)*||V||
    sD=1 if D0>=0 else -1
    D=D0+sum(kk*(-sD*(1 if kk>0 else -1)*Vn) for n,kk in k.items() if kk!=0)
    if s2==-s1:
        claim=mpf(1)/2*abs(sig)*w1
        assert sig!=0
        assert n1*n2>0
    else: claim=mpf(1)/2*mpf(w1)**2
    return (s2,abs(D)/claim if sD*D>0 else -abs(D)/claim)
res={1:[],-1:[]}
c=0
while c<200000:
    t=trial()
    c+=1
    if t: res[t[0]].append(t[1])
for s in res: print('sigma2=%d'%s,'trials',len(res[s]),'min |D|/claimed bound',mp.nstr(min(res[s]),8) if res[s] else None)
mn=mpf('inf')
for _ in range(100000):
    e=2+mpf(random.random())*20; x=mpf(random.random())*1000; y=x*mpf(random.random())
    d=(x**e-y**e)-(x-y)*x**(e-1); mn=min(mn,d/(x**e))
print('min (x^e-y^e-(x-y)x^(e-1))/x^e =',mp.nstr(mn,5))
