"""Test of Steps 2 and 3 of Lemma 2: decomposition, |lam-gamma|_M <= M/4 for big indices, and formula (3.3).
(A) exact (rational numbers): for k=1,2,3 and every (g,a,b) the numbers beta_u, the Lagrange coefficients and 2^b are computed exactly;
    for all tuples (M_i,lam_i), i <= a+b, in a range, the combination sum_Q B_Q int chi dkappa^Q_z is expanded with (3.1) into
    characters of z and must be EXACTLY 1*chi~. The mean over v^(2k+1)=1 is used in the exact form: sum over v of v^(c-d-b)/(2k+1) = 1 if
    2k+1 divides c-d-b, else 0.
(B) floating point, independent of (3.1): the measures kappa^Q_z are built as arrays on H = R_M1 x ... x R_Mn from their densities,
    with complex v, for n = 1, 2, 3 and all chi with at most k components; sum_Q B_Q int chi dkappa^Q_z is compared with chi~(z).
"""
from fractions import Fraction as Fr
from collections import defaultdict
import itertools, numpy as np, random, sys
random.seed(7); rng=np.random.default_rng(7)
def pos(a): return a if a>0 else a*0
def dist(l,M): r=l%M; return min(r,M-r)
def star(l,M): r=l%M; return r if 2*r<=M else r-M
def solve(A,b):
    n=len(A); A=[r[:]+[x] for r,x in zip(A,b)]
    for i in range(n):
        p=next(r for r in range(i,n) if A[r][i]!=0); A[i],A[p]=A[p],A[i]
        A[i]=[x/A[i][i] for x in A[i]]
        for r in range(n):
            if r!=i and A[r][i]!=0: A[r]=[x-A[r][i]*y for x,y in zip(A[r],A[i])]
    return [r[-1] for r in A]
def s(k): return [Fr(1,3)+Fr(j,15*(k+1)) for j in range(k+2)]        # s_0=1/3 < ... < s_{k+1}=2/5
def lagr0(pts):                                                        # L_mu(0)
    out=[]
    for i,p in enumerate(pts):
        c=Fr(1)
        for j,q in enumerate(pts):
            if j!=i: c*=(0-q)/(p-q)
        out.append(c)
    return out
def params(k,g,a,b):
    S=s(k); n=a+b
    al=[Fr(u,n) if n else Fr(1,2) for u in range(n+1)]
    A=[[al[u]**ap*(1-al[u])**(n-ap) for u in range(n+1)] for ap in range(n+1)]
    be=solve(A,[Fr(int(ap==a)) for ap in range(n+1)])
    lo,hi=1/S[g+1],1/S[g]; T0=[lo+(hi-lo)*Fr(j,k) for j in range(k+1)]; T1=[3+Fr(j,k) for j in range(k+1)]
    return al,be,T0,lagr0(T0),T1,lagr0(T1)
def classify(k,comp):                                                  # comp: list of (M,lam), lam != 0 mod M
    S=s(k); t=[Fr(dist(l,M),M) for M,l in comp]
    g=next(g for g in range(k+1) if not any(S[g]<=x<S[g+1] for x in t))
    big=[x>=S[g+1] for x in t]; assert all(x<S[g] for x,B in zip(t,big) if not B)
    return g,sum(not B for B in big),sum(big),big
def terms(M,lam,al,t0,t1):                                             # the four terms of (3.1): (kind, coefficient, exponents)
    g=M//2
    return [(0,al*pos(1-t0*Fr(dist(lam,M),M)),(star(lam,M),0,0)),(1,(1-al)*pos(1-t1*Fr(dist(lam,M),M)),(0,star(lam,M),0)),
            (2,(1-al)/2*pos(1-t1*Fr(dist(lam-g,M),M)),(0,star(lam-g,M),1)),(3,(1-al)/2*pos(1-t1*Fr(dist(lam+g,M),M)),(0,star(lam+g,M),-1))]
def tilde(comp,big): return tuple((0,star(l-M//2,M),1) if B else (star(l,M),0,0) for (M,l),B in zip(comp,big))
cache={}
def exact(k,comp):
    g,a,b,big=classify(k,comp)
    for (M,l),B in zip(comp,big):
        if B: assert 4*dist(l-M//2,M)<=M                              # the estimate of Step 2
    key=(k,g,a,b)
    if key not in cache: cache[key]=params(*key)
    al,be,T0,L0,T1,L1=cache[key]; out=defaultdict(Fr)
    for u,bu in zip(al,be):
        for t0,l0 in zip(T0,L0):
            for t1,l1 in zip(T1,L1):
                w=bu*l0*l1*2**b
                if w==0: continue
                for ch in itertools.product(*[terms(M,l,u,t0,t1) for M,l in comp]):
                    c=sum(x[0]==2 for x in ch); d=sum(x[0]==3 for x in ch)
                    if (c-d-b)%(2*k+1): continue
                    q=w
                    for x in ch: q*=x[1]
                    if q: out[tuple(x[2] for x in ch)]+=q
    out={x:y for x,y in out.items() if y!=0}
    assert out=={tilde(comp,big):1},(k,comp,g,a,b,out)
    return key
def comps(Mmax): return [(M,l) for M in range(2,Mmax+1) for l in range(1,M)]
def runA():
    for k,m,Mmax,sample in [(1,1,80,None),(2,1,60,None),(2,2,13,None),(2,2,60,1500),(3,1,40,None),(3,2,40,500),(3,3,40,250)]:
        C=comps(Mmax); seen=set(); cnt=0
        it=itertools.product(C,repeat=m) if sample is None else ([random.choice(C) for _ in range(m)] for _ in range(sample))
        for comp in it: seen.add(exact(k,list(comp))[1:]); cnt+=1
        print("(A) k=%d, %d components, M<=%d: %6d elements chi, (3.3) exact in all cases; classes (g,a,b) met: %s"%(k,m,Mmax,cnt,sorted(seen)))
        sys.stdout.flush()
    for k in (1,2,3):
        cs=[]
        for g in range(k+1):
            for a in range(k+1):
                for b in range(k+1-a):
                    al,be,T0,L0,T1,L1=params(k,g,a,b)
                    cs.append(float(2**b*sum(map(abs,be))*sum(map(abs,L0))*sum(map(abs,L1))))
        print("    k=%d: the constant C of the proof (these points): %.3g"%(k,max(cs)))
def om(M,th,u): return sum(max(0.,1-th*abs(j)/M)*u**j for j in range(-M,M+1))
def runB():
    worst=0; neg=0; cnt=0
    for k,Ms in [(1,(2,)),(1,(3,)),(1,(5,)),(1,(12,)),(1,(4,7)),(2,(2,3)),(2,(5,5)),(2,(6,9)),(2,(2,2,3)),(2,(3,4,5)),(2,(5,6,7))]:
        n=len(Ms); R=[np.exp(2j*np.pi*np.arange(M)/M) for M in Ms]
        z=np.exp(2j*np.pi*rng.random((n,3)))                          # rows (x0,x1,y); r=1: w
        w=np.exp(2j*np.pi*rng.random()); 
        chis=[l for l in itertools.product(*[range(M) for M in Ms]) if 0<sum(x!=0 for x in l)<=k]
        vs=np.exp(2j*np.pi*np.arange(2*k+1)/(2*k+1)); meas={}
        for lam in chis:
            sup=[i for i in range(n) if lam[i]]; comp=[(Ms[i],lam[i]) for i in sup]
            g,a,b,big=classify(k,comp); al,be,T0,L0,T1,L1=params(k,g,a,b); val=0
            char=1
            for i in range(n): char=np.multiply.outer(char,R[i]**lam[i])
            for u,bu in zip(al,be):
                for t0,l0 in zip(T0,L0):
                    for t1,l1 in zip(T1,L1):
                        for v in vs:
                            key=(u,t0,t1,complex(v))
                            if key not in meas:
                                m=1.
                                for i,M in enumerate(Ms):
                                    x0,x1,y=z[i]; y=y*v; th0,th1=float(t0),float(t1); A=float(u)
                                    d=A*om(M,th0,np.conj(x0)*R[i])+(1-A)*(1+(y*R[i]**(-(M//2))).real)*om(M,th1,np.conj(x1)*R[i])
                                    d=d.real/M; neg=min(neg,d.min()); assert abs(d.sum()-1)<1e-10
                                    m=np.multiply.outer(m,d)
                                meas[key]=m
                            val+=float(bu*l0*l1*2**b)*v**(-b)/(2*k+1)*(char*meas[key]).sum()
            ti=1
            for i,B in zip(sup,big):
                x0,x1,y=z[i]; ti*= y*x1**star(lam[i]-Ms[i]//2,Ms[i]) if B else x0**star(lam[i],Ms[i])
            worst=max(worst,abs(val-ti)); cnt+=1
    print("(B) measures built on H, k=1,2, n=1,2,3: %d characters, max |sum B_Q int chi dkappa^Q_z - chi~(z)| = %.1e, min density %.1e"%(cnt,worst,neg))
runA(); runB()
