"""(A) Second derivation of Step 1 of Lemma 5.2: explicit matching without Hall's theorem.
D = N_f - N_g (counting functions on [-u_*,u_*]).  (5.1) <=> D(y) >= D(x)-n for x<y and D >= -n.
Delete from the zeros of f one zero at each new record of max(0, running max of D).  The remaining
zeros zeta_1<=zeta_2<=... satisfy  pi_i <= zeta_i <= pi_{i+n}  for i <= P-n.   (exact integer/rational test)
(B) Lemma 5.3 on explicit functions in the annulus u_m/2<|u|<rho."""
import random, math
from fractions import Fraction as Fr
import numpy as np

def defect(f,g):
    """smallest n>=0 with #f(J) >= #g(J)-n for all compact J"""
    pts=sorted(set(f)|set(g)); D=0; M=0; worst=0
    for p in pts:
        # intervals starting at or before p and ending at p: worst drop below the running max of D before p
        D+=f.count(p)-g.count(p)
        worst=max(worst,M-D); M=max(M,D)
    return worst
def defect_brute(f,g):
    pts=sorted(set(f)|set(g)); w=0
    for i in range(len(pts)):
        for j in range(i,len(pts)):
            w=max(w,sum(pts[i]<=x<=pts[j] for x in g)-sum(pts[i]<=x<=pts[j] for x in f))
    return w
def matching(f,g):
    pts=sorted(set(f)|set(g)); D=0; M=0; z=[]
    for p in pts:
        a=f.count(p); D+=a-g.count(p)
        newM=max(M,D); z+= [p]*(a-(newM-M)); assert a-(newM-M)>=0
        M=newM
    return z
random.seed(1); bad=0; tests=0; maxn=0
for _ in range(20000):
    P=random.randint(1,14); R=random.choice((3,6,20,200))
    g=sorted(Fr(random.randint(-R,R),R) for _ in range(P))
    f=[x+Fr(random.randint(-2,2),R) if random.random()<.8 else x for x in g if random.random()<.85]
    f+= [Fr(random.randint(-R,R),R) for _ in range(random.randint(0,4))]
    f=sorted(max(Fr(-1),min(Fr(1),x)) for x in f)
    n=defect(f,g); assert n==defect_brute(f,g)
    z=matching(f,g); tests+=1; maxn=max(maxn,n)
    if len(z)<P-n: bad+=1; continue
    for i in range(P-n):
        if not (g[i]<=z[i]<=g[i+n]): bad+=1; break
print("(A) explicit matching: tests",tests,"failures",bad,"largest defect",maxn)

# (B)
rng=np.random.default_rng(5); worst=0; rows=[]
for trial in range(300):
    rho=1.0; um=10.0**rng.uniform(-9,-2); um=min(um,rho/64)
    nz=rng.integers(0,12); npole=rng.integers(0,12)
    # zeros anywhere in the annulus (log-uniform, many of them real), poles inside |u|<=u_m/2
    z=np.exp(rng.uniform(np.log(um),0,nz))*np.where(rng.random(nz)<.7,rng.choice([-1,1],nz),np.exp(2j*np.pi*rng.random(nz)))
    p=um/2*rng.random(npole)*np.exp(2j*np.pi*rng.random(npole))
    F=lambda u: np.sum(np.log(np.abs(u[...,None]-z)+1e-300),-1)-np.sum(np.log(np.abs(u[...,None]-p)+1e-300),-1)
    th=np.exp(2j*np.pi*np.arange(400)/400)
    up=max(F(um*.5000001*1.02*th).max(),F(rho*.999*th).max())
    u1=rho/32*(1+rng.random())*np.exp(2j*np.pi*rng.random())
    F1=F(np.array([u1]))[0]
    # normalise: log|F|<=Xi and log|F(u1)|>=-Xi
    c=-(up+F1)/2; Xi=max(1.0,(up-F1)/2)
    u=np.exp(np.linspace(np.log(um),np.log(rho/16),200001)); du=np.gradient(u)
    v=np.concatenate([F(u),F(-u)])+c; w=np.concatenate([du,du])
    for K in (1,2,4,8):
        meas=w[v< -1.0*K*Xi*math.log(rho/um)].sum()        # constant C_0 replaced by 1 in the exponent
        worst=max(worst,meas/(rho*math.exp(-K)))
print("(B) Lemma 5.3 with C_0=1 in the exponent: largest measure/(rho e^{-K}) = %.3g (claim: bounded by an absolute C_0)"%worst)
