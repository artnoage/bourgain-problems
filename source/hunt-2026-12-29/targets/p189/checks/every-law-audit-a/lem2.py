# Lemma 2(a): for every eigenpair, every x and l with 2l+1<=n: tau_max = largest tau for which the box is (E,tau)-regular (g cancels);
# assertion: |phi(x)| <= (4/tau_max) e^{-g l} max_{|y-x|<=l+1}|phi(y)|. Ratio printed must be <=1. Also checks (2.3).
import mpmath as mp, numpy as np
from hp import eigs
mp.mp.dps=60
def tm(e,V,a,b):   # A_[a,b](e), sites a..b (python indices), identity if empty
    A=[[mp.mpf(1),mp.mpf(0)],[mp.mpf(0),mp.mpf(1)]]
    for z in range(a,b+1):
        t=e-V[z]
        A=[[t*A[0][0]-A[1][0],t*A[0][1]-A[1][1]],[A[0][0],A[0][1]]]
    return A
def det_direct(e,V,a,b):
    if b==a-1: return mp.mpf(1)
    if b<a-1: return mp.mpf(0)
    m=mp.matrix(b-a+1)
    for i in range(a,b+1):
        m[i-a,i-a]=e-V[i]
        if i<b: m[i-a,i-a+1]=-1; m[i-a+1,i-a]=-1
    return mp.det(m)
rng=np.random.default_rng(3)
# (2.3)
err=0
for _ in range(40):
    V=[mp.mpf(int(x)) for x in rng.integers(0,2,9)]; e=mp.mpf(float(rng.uniform(-3,4)))
    a=int(rng.integers(0,8)); b=int(rng.integers(a,9))
    A=tm(e,V,a,b)
    B=[[det_direct(e,V,a,b),-det_direct(e,V,a+1,b)],[det_direct(e,V,a,b-1),-det_direct(e,V,a+1,b-1)]]
    err=max(err,max(abs(A[i][j]-B[i][j]) for i in (0,1) for j in (0,1)))
print("(2.3) max error",mp.nstr(err,3))
hs=lambda M:mp.sqrt(sum(x*x for r in M for x in r))
worst=mp.mpf(0); worst_cut=mp.mpf(0); viol=0; cnt=0
for trial in range(12):
    n=int(rng.integers(5,24)); sigma=[1,2,0.3,5][trial%4]
    V=[mp.mpf(sigma)*int(x) for x in rng.integers(0,2,n)]
    E,P=eigs(V,60)
    for e,f in zip(E,P):
        fe=lambda y: abs(f[y])
        for x in range(n):
            for l in range(1,(n-1)//2+1):
                a=max(0,x-l); b=min(n-1,x+l); cl=x-l<0; cr=x+l>n-1
                assert not(cl and cr)
                Aab=tm(e,V,a,b); Al=tm(e,V,a,x-1); Ar=tm(e,V,x+1,b)
                taus=[]
                if not cr:
                    if cl: N=mp.hypot(Aab[0][0],Aab[1][0]); D=mp.hypot(Al[0][0],Al[1][0])
                    else: N=hs(Aab); D=hs(Al)
                    taus.append(N/D)
                if not cl:
                    if cr: N=mp.hypot(Aab[0][0],Aab[0][1]); D=mp.hypot(Ar[0][0],Ar[0][1])
                    else: N=hs(Aab); D=hs(Ar)
                    taus.append(N/D)
                tau=min(taus)   # tau e^{g l}
                m=max(fe(y) for y in range(max(0,x-l-1),min(n-1,x+l+1)+1))
                ratio=fe(x)/(4/tau*m); cnt+=1
                if ratio>1: viol+=1
                if cl or cr: worst_cut=max(worst_cut,ratio)
                else: worst=max(worst,ratio)
print("boxes tested",cnt,"violations",viol,"worst ratio uncut",mp.nstr(worst,6),"cut",mp.nstr(worst_cut,6)," (cut boxes: proof gives sqrt2/4=0.3536)")
