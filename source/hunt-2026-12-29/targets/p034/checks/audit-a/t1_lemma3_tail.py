# Lemma 3 (constant 2^{j/2}), tail bound (4.2), moment bound (4.6), inequality in (b).
import numpy as np, itertools, math
from fractions import Fraction as Fr
from scipy.optimize import minimize
rng=np.random.default_rng(1)

def lemma3(N,j,trials):
    worst=0
    mons=[S for k in range(0,j+1) for S in itertools.combinations(range(N),k)]
    pts=np.array(list(itertools.product([1,1j,-1,-1j],repeat=N)))
    E4=np.array([[np.prod(p[list(S)]) if S else 1 for S in mons] for p in pts])
    for _ in range(trials):
        c=rng.normal(size=len(mons))+1j*rng.normal(size=len(mons))
        if rng.random()<.5: c*= (rng.random(len(mons))<.5)
        if np.all(c==0): continue
        m=np.abs(E4@c).max()
        def f(th):
            z=np.exp(1j*th); return -abs(sum(ci*np.prod(z[list(S)]) if S else ci for ci,S in zip(c,mons)))
        best=0
        for _ in range(6):
            r=minimize(f,rng.uniform(0,2*np.pi,N),method='BFGS',options={'maxiter':60})
            best=max(best,-r.fun)
        worst=max(worst,best/m)
    return worst
for N,j in ((1,1),(2,2),(3,2),(3,3)):
    print("Lemma 3: N=%d j=%d  worst ratio sup/max4 = %.4f  bound 2^(j/2)=%.4f"%(N,j,lemma3(N,j,40),2**(j/2)))
# product example prod(1+e^{i pi/4} z_i): ratio cos(pi/8)^{-j}
for j in (1,2,3,4):
    print("   product example j=%d ratio=%.4f <= %.4f"%(j,math.cos(math.pi/8)**(-j),2**(j/2)))

# I_0(l) <= exp(l^2/4)
for l in np.linspace(0,30,3001):
    s=0;t=1.0;k=0
    while t>1e-18*max(s,1) or k<5:
        s+=t;k+=1;t*=(l/2)**2/k**2
    assert s<=math.exp(l*l/4)*(1+1e-12)
print("I_0(l)<=exp(l^2/4) ok on grid")
for n in (1,2,5,20,100):
    Z=np.exp(2j*np.pi*rng.random((200000,n))).sum(1)
    for s in np.linspace(0,3*math.sqrt(n),25):
        assert (abs(Z)>=s).mean()<=4*math.exp(-s*s/(2*n))+3e-3
print("(4.2) consistent with simulation")
# (4.6) exact: E|S|^{2k}=d^{-k} sum (k!/alpha!)^2 <= k!, equality E|S|^2=1, E|S|^4=2-1/d
def mom(d,k):
    # coefficient extraction: sum over |alpha|=k of 1/(alpha!)^2 = [t^k] (sum t^i/(i!)^2)^d
    p=[Fr(1,math.factorial(i)**2) for i in range(k+1)]
    r=[Fr(1)]+[Fr(0)]*k
    for _ in range(d):
        r=[sum(r[i]*p[m-i] for i in range(m+1)) for m in range(k+1)]
    return r[k]*math.factorial(k)**2/Fr(d)**k
for d in (1,2,3,7,20,60):
    for k in range(0,9):
        m=mom(d,k); assert m<=math.factorial(k)
        if k==1: assert m==1
        if k==2: assert m==2-Fr(1,d)
print("(4.6) exact for d in {1,2,3,7,20,60}, k<=8")
s=np.linspace(0,50,5000001)
print("min over s of min(s,s^2)-(s^2-s^4/4):",(np.minimum(s,s*s)-(s*s-s**4/4)).min())
