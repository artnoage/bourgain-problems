# brute force / random checks of Lemma 3.2, its consequence |k|>=6, and (a'),(b') of Section 3.7 (not a proof)
import itertools, random
from fractions import Fraction as Q
br=lambda n:max(1,abs(n))
print('--- (a),(a\') : all quadruples a+b=c+d, |.|<=R')
for e,R in ((1,60),(2,40),(3,40),(4,30),(5,20)):
    ce=min(Q(1,8),Q(2)**(3-2*e)) if e>1 else None
    worst=None; bad=0; cnt=0
    for a in range(-R,R+1):
        for b in range(a,R+1):
            for c in range(-R,R+1):
                d=a+b-c
                if abs(d)>R or c>d or {a,b}=={c,d}: continue
                cnt+=1
                D=a**(2*e)+b**(2*e)-c**(2*e)-d**(2*e)
                w1=max(map(br,(a,b,c,d)))
                assert D%2==0 and abs(D)>=2
                if e==1:
                    ok = 8*abs(D)>=w1 or all(2*br(x)>=w1 for x in (a,b,c,d))
                else:
                    ok = abs(D)>=ce*w1
                    r=Q(abs(D),w1)
                    if worst is None or r<worst[0]: worst=(r,(a,b,c,d))
                if not ok: bad+=1
    print('e=',e,'quadruples',cnt,'violations',bad,'min |D|/w1:',worst and (float(worst[0]),worst[1]),'c_e=',ce and float(ce))
print('--- |k|=4 with D=0 does not exist, |k|=6 exists: smallest box with a six-wave resonance')
for e in (1,2):
    found=None
    for R in range(1,60 if e==1 else 40):
        S={}
        for t in itertools.combinations_with_replacement(range(-R,R+1),3):
            key=(sum(t),sum(x**(2*e) for x in t))
            for u in S.get(key,()):
                if not set(t)&set(u): found=(R,t,u); break
            if found: break
            S.setdefault(key,[]).append(t)
        if found: break
    print('e=',e,found)
print('--- (b),(b\'): random letters with w4<=w1^(1/2)/(8r)')
random.seed(1)
for e in (1,2,3):
    n=0;bad=0;minratio=1e99
    for _ in range(300000):
        r=random.choice([4,6,8,10])
        w1=int((8*r)**2*random.uniform(1,40))
        h=int((w1**0.5)/(8*r)); 
        if h<1: continue
        rest=[random.randint(-h,h) for _ in range(r-3)]
        sg=[random.choice([1,-1]) for _ in range(r-1)]
        n1=random.choice([1,-1])*w1; 
        n2=random.choice([random.randint(-w1,w1),n1+random.randint(-3,3),-n1+random.randint(-3,3),n1//2+random.randint(-3,3)])
        if abs(n2)>w1: continue
        # letters: +n1, sg0*n2, sg1*n3, rest ; total charge 0, momentum 0
        s0,s1=sg[0],sg[1]; srest=sg[2:]
        if 1+s0+s1+sum(srest)!=0: continue
        n3=-s1*(n1+s0*n2+sum(a*b for a,b in zip(srest,rest)))
        if abs(n3)>w1: continue
        L=[(1,n1),(s0,n2),(s1,n3)]+list(zip(srest,rest))
        k={}
        for a,b in L: k[b]=k.get(b,0)+a
        k={a:b for a,b in k.items() if b}
        if not k: continue
        W1=max(br(a) for a in k)
        w=sorted((br(b) for a,b in L),reverse=True)
        if not (w[3]*8*r)**2<=W1: continue
        D=sum(b*a**(2*e) for a,b in k.items())
        n+=1
        if 2*abs(D)<W1: bad+=1
        minratio=min(minratio,abs(D)/W1)
    print('e=',e,'samples',n,'violations of |D|>=w1/2:',bad,'min |D|/w1 =',minratio)
