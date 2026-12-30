# Lemma 2(d): number of components of {e in I : (x,l) not (e,tau)-regular}; exact polynomials with integer/rational coefficients, Sturm-type count by python-flint
from flint import fmpq_poly, fmpq
import random
from fractions import Fraction
random.seed(1)
e=fmpq_poly([0,1])
def tm(V):
    A=[[fmpq_poly([1]),fmpq_poly([0])],[fmpq_poly([0]),fmpq_poly([1])]]
    for v in V:
        t=e-fmpq(v.numerator,v.denominator)
        A=[[t*A[0][0]-A[1][0], t*A[0][1]-A[1][1]],[A[0][0],A[0][1]]]
    return A
def real_roots_with_sign(P,lo,hi):
    # isolate roots via complex_roots of squarefree part
    rts=[]
    for r,m in P.complex_roots():
        if abs(float(r.imag))<1e-18 and lo<float(r.real)<hi: rts.append(float(r.real))
    return sorted(rts)
def neg_components(P,lo,hi):
    r=real_roots_with_sign(P,lo,hi); pts=[lo]+r+[hi]; c=0; prev=False; comps=[]
    for u,v in zip(pts[:-1],pts[1:]):
        if v-u<1e-15: continue
        mid=Fraction((u+v)/2)
        s=P(fmpq(mid.numerator,mid.denominator))<0
        if s: comps.append((u,v))
    # merge adjacent
    m=[]
    for u,v in comps:
        if m and abs(m[-1][1]-u)<1e-15: m[-1]=(m[-1][0],v)
        else: m.append((u,v))
    return m
mx={}
for l in range(1,8):
    worst=0; worst2=0
    for t in range(60):
        B=1; V=[Fraction(random.choice([0,1])) for _ in range(2*l+1)]
        A=tm(V); Al=tm(V[:l]); Ar=tm(V[l+1:])
        fac=Fraction(random.choice([1,2,8,30]))**2
        # uncut box
        N=A[0][0]**2+A[0][1]**2+A[1][0]**2+A[1][1]**2
        NL=Al[0][0]**2+Al[0][1]**2+Al[1][0]**2+Al[1][1]**2
        NR=Ar[0][0]**2+Ar[0][1]**2+Ar[1][0]**2+Ar[1][1]**2
        f=fmpq(fac.numerator,fac.denominator)
        P1=N-f*NL; P2=N-f*NR
        c1=neg_components(P1,-4,4); c2=neg_components(P2,-4,4)
        worst=max(worst,len(c1),len(c2)); 
        allc=sorted(c1+c2); m=[]
        for u,v in allc:
            if m and u<=m[-1][1]: m[-1]=(m[-1][0],max(v,m[-1][1]))
            else: m.append((u,v))
        worst2=max(worst2,len(m))
    print("l=%d: max components per condition %d (bound %d), of the union %d (bound %d)"%(l,worst,2*l+2,worst2,8*l),flush=True)
