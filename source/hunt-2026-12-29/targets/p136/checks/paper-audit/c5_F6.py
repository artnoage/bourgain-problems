# brute force: degree 6 part of F = -R_6 o Phi^{-1}+..., coefficient of |w_0|^4|w_n|^2; exact arithmetic (lambda = 1)
from fractions import Fraction as Fr
from collections import defaultdict
import itertools
R=9   # modes -R..R ; the monomial |w0|^4|wn|^2 only needs modes 0,+-n
modes=range(-R,R+1)
# polynomial: dict {(sorted ns),(sorted ms)} -> complex rational (re,im) ; use pair of Fractions
class P(dict): pass
def add(p,key,c):
    a=p.get(key,(Fr(0),Fr(0))); s=(a[0]+c[0],a[1]+c[1])
    if s==(0,0): p.pop(key,None)
    else: p[key]=s
def cm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
P4=P()
for n1,n2,m1 in itertools.product(modes,repeat=3):
    m2=n1+n2-m1
    if abs(m2)<=R: add(P4,(tuple(sorted((n1,n2))),tuple(sorted((m1,m2)))),(Fr(1,2),Fr(0)))
D=lambda k:sum(n*n for n in k[0])-sum(m*m for m in k[1])
Z4=P({k:c for k,c in P4.items() if D(k)==0})
chi=P({k:cm((Fr(0),Fr(1,D(k))),c) for k,c in P4.items() if D(k)!=0})
def dw(p,l,bar):
    out=defaultdict(lambda:(Fr(0),Fr(0)))
    for (n,m),c in p.items():
        t=m if bar else n; mult=t.count(l)
        if mult:
            t=list(t); t.remove(l); key=(n,tuple(t)) if bar else (tuple(t),m)
            a=out[key]; out[key]=(a[0]+mult*c[0],a[1]+mult*c[1])
    return out
def bracket_coeff(p,q,target):
    # coefficient of the monomial target in {p,q} = -i sum_l (d_{w_l}p d_{wbar_l}q - d_{wbar_l}p d_{w_l}q)
    tot=(Fr(0),Fr(0))
    for l in modes:
        for sgn,(A,B) in ((1,(dw(p,l,False),dw(q,l,True))),(-1,(dw(p,l,True),dw(q,l,False)))):
            for (n,m),c in A.items():
                # need key2 = target - (n,m)
                tn=list(target[0]); tm=list(target[1]); ok=True
                for x in n:
                    if x in tn: tn.remove(x)
                    else: ok=False;break
                if not ok: continue
                for x in m:
                    if x in tm: tm.remove(x)
                    else: ok=False;break
                if not ok: continue
                d=B.get((tuple(tn),tuple(tm)))
                if d: e=cm(c,d); tot=(tot[0]+sgn*e[0],tot[1]+sgn*e[1])
    return cm((Fr(0),Fr(-1)),tot)
for n in (1,2,3,4,-5):
    tgt=(tuple(sorted((0,0,n))),tuple(sorted((0,0,n))))
    S=P(P4)
    for k,c in Z4.items(): add(S,k,c)
    c=bracket_coeff(S,chi,tgt)
    F6=(-c[0]/2,-c[1]/2)
    print("n=%d coefficient of |w0|^4|wn|^2 in F_6: %s  expected lambda^2/(2n^2)=%s"%(n,F6,Fr(1,2*n*n)))
print("max |chi coefficient, symmetrized| <= 1/2:",max(abs(c[1])/( (2 if k[0][0]!=k[0][1] else 1)*(2 if k[1][0]!=k[1][1] else 1)) for k,c in chi.items()))
