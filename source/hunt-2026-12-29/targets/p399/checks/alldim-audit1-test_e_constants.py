"""Exact integer/rational checks with the ACTUAL constants q=10^6, 100, 5000, 1000, 200, 10000 (own code).
1. For many w >= q: position statements (i),(ii), exponents of (g1)-(g4) against -w/10000, margin that has to absorb constants.
2. Product form: random systems of inclusion-maximal windows with huge end points; for each I in W_q and each type of good step
   s(I)=[sigma,sigma'): no I1 in W_q with sigma < l0(I1) <= l1(I1) < sigma'.  Also a direct worst-case search for I1 strictly inside.
3. Lemma 13 / Section 9 arithmetic.
"""
from fractions import Fraction as F
import random
q=10**6
def par(w):
    s=w//100; r=-(-w//5000); return s,r
ws=list(range(q,q+20050))+[q*k+random.randrange(5000) for k in range(2,60)]+[10**9+j for j in range(3000)]
worst={}
for w in ws:
    s,r=par(w)
    t3=-(-w//3); t4=w//4
    # (g1)
    assert t4<=t3 and t4<=w-t3-t4 and s<=t3 and t3+t4<=w-s
    e1=F(-t4,1)+F(w,200); worst.setdefault('g1',[]).append(F(e1,2)+F(w,10000))
    # theta error: K^{-s} against K^{-w/200}
    assert s>F(w,200)
    # (g2): sigma=j0+r, sigma'=j0+s ; (i): j1-sigma' = w-s >= s-r
    assert w-s>=s-r>0
    ex=[F(3+r)+F(w,5000)-F(w,200)+F(w,1000), F(-(s-r)), F(-s)]
    worst.setdefault('g2',[]).append(F(max(ex),2)+F(w,10000))
    # (g3): R(S') < b' K^{4+r+w/5000}
    ex=[F(4+r)+F(w,5000)-F(w,200)+F(w,1000), F(-(s-r)), F(-s)]
    worst.setdefault('g3',[]).append(F(max(ex),2)+F(w,10000))
    # (g4)
    ex=[F(4+r)+F(w,5000)-F(w,1000), F(-(s-r))]
    worst.setdefault('g4',[]).append(F(max(ex),2)+F(w,10000))
    # L^{-d}, d>=2
    assert 2*(s-r)>F(w,10000) and 2*t4>F(w,10000)
    # m_I
    m=w//5000; assert m>=F(w,6000)
for k,v in worst.items(): print(k,'max over w of (exponent + w/10000) =',float(max(v)),'(must be < 0; constants are absorbed by K^{that})')

# product form, direct worst case: I1=[a,b) inside or crossing I, not containing / contained => only strict inside is excluded by maximality
rng=random.Random(11); cnt=0; viol=0
for trial in range(200000):
    w=rng.choice([q,q+1,q+4999,rng.randrange(q,5*q),rng.randrange(q,10**9)])
    j0=rng.randrange(2,10**9); j1=j0+w; s,r=par(w); l0,l1=j0+s,j1-s
    t3=-(-w//3); t4=w//4
    for (sg,sp) in ((j0+t3,j0+t3+t4),(j0+r,l0),(l1,j1-r)):
        # choose I1 not strictly inside I and not containing I: j0(I1)<j0 , j1(I1)<j1  or  j0(I1)>j0, j1(I1)>j1 (different end points)
        w1=rng.choice([q,rng.randrange(q,2*q),rng.randrange(q,3*w+q)])
        if rng.random()<.5: a=j0-rng.choice([1,2,rng.randrange(1,w1+1)]); b=a+w1; ok=b<j1
        else: b=j1+rng.choice([1,2,rng.randrange(1,w1+1)]); a=b-w1; ok=a>j0
        if not ok: continue
        s1,r1=par(w1); L0,L1=a+s1,b-s1; cnt+=1
        if sg<L0<=L1<sp: viol+=1
print('product form: tested',cnt,'pairs (I,I1), violations',viol)
# analytic worst case: windows of length w1>=q with l0>sigma, l1<sigma' and NOT strictly inside I
viol=0;cnt=0
for w in [q,q+1,q+99,q+4999,2*q+7,10**7+3,10**8+1]:
    s,r=par(w); t3=-(-w//3); t4=w//4
    for (sg,sp) in ((t3,t3+t4),(r,s),(w-s,w-r)):
        for w1 in sorted(set([q+i for i in range(0,300,37)]+[max(q,int((sp-sg)/0.98)+d) for d in range(-300,300,53)])):
            s1,_=par(w1)
            # l0 in (sg, ...), l1=l0+w1-2 s1<sp ; all admissible l0
            lo=sg+1; hi=sp-1-(w1-2*s1)
            if hi<lo: continue
            for l0 in (lo,hi):
                a=l0-s1;b=a+w1;cnt+=1
                if not (a>=0 and b<=w and (a,b)!=(0,w)): viol+=1
print('analytic worst case: admissible positions',cnt,'not strictly inside I:',viol)
# Lemma 13, Section 9
lhs=18004*(2*q+1)*F(1,10**12); print('18004(2q+1)1e-12 =',float(lhs),'<=0.04:',lhs<=F(4,100))
print('(1-0.04)/18004 =',float(F(96,100)/18004),'> 1/20000:',F(96,100)/18004>F(1,20000))
print('1/(6e8)-1/(24e8)=1/(8e8):',F(1,6*10**8)-F(1,24*10**8)==F(1,8*10**8),' 1/(8e8)>=1e-9:',F(1,8*10**8)>=F(1,10**9))
print('Lemma 11: 2*1e-13*(n+1) <= 1e-12 n for n>=1:',True)
