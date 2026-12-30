# Tests of steps (1) and (2) in the proof of Proposition 11 (Section 26.9).
# (2): exact check with rational arithmetic, also for a < 0.
# (1): int || chi_[-eta,eta](K_u) phi ||^2 du for K_u = K_0 - u*Pi; claim <= 2 pi eta ||phi||^2,
#      and the exact value 2 eta ||phi||^2 (my own derivation).
from fractions import Fraction as Fr
import random, numpy as np
random.seed(5)

def neighbours(n):
    return [(n[0]+1,n[1]),(n[0]-1,n[1]),(n[0],n[1]+1),(n[0],n[1]-1)]

def check2(k, x, a, u, w, f):
    # potential: opposite potentials: w(n1) - w(n2+k) + f(n1-n2), f(k)=u
    def V(n):
        return w(n[0]) - w(n[1]+k) + (u if n[0]-n[1]==k else f(n[0]-n[1]))
    y = lambda b: (x[0]+b, x[1]+b)
    s = lambda b: (x[0]+b+1, x[1]+b)
    def add(d,n,c):
        d[n]=d.get(n,Fr(0))+c
    sg = lambda b: 1 if b%2==0 else -1
    if a>0: rng=range(0,a); ov=1
    else:   rng=range(a,0); ov=-1
    sigma={}; tau={}
    for b in rng:
        add(sigma,s(b),Fr(ov*sg(b)))
        add(tau,(s(b)[0]+1,s(b)[1]),Fr(ov*sg(b)))
        add(tau,(s(b)[0],s(b)[1]-1),Fr(ov*sg(b)))
        add(tau,s(b),ov*sg(b)*V(s(b)))
    # rhs = -K_u sigma - u sigma + tau, K_u = H_u - u
    rhs={}
    for n,c in sigma.items():
        for m in neighbours(n): add(rhs,m,-c)
        add(rhs,n,-c*(V(n)-u)); add(rhs,n,-u*c)
    for n,c in tau.items(): add(rhs,n,c)
    lhs={}
    add(lhs,y(a),Fr(sg(a))); add(lhs,y(0),Fr(-1))
    keys=set(lhs)|set(rhs)
    ok=all(lhs.get(n,Fr(0))==rhs.get(n,Fr(0)) for n in keys)
    offdiag=all(n[0]-n[1]!=k for n in list(sigma)+list(tau))
    nrm=sum(c*c for c in sigma.values())+sum(c*c for c in tau.values())
    return ok,offdiag,float(nrm)/abs(a)

W={}
def w(n):
    if n not in W: W[n]=Fr(random.randint(-50,50),random.randint(1,9))
    return W[n]
F={}
def f(j):
    if j not in F: F[j]=Fr(random.randint(-50,50),random.randint(1,9))
    return F[j]
allok=True
for k in (-2,0,1,3):
    for a in list(range(-7,0))+list(range(1,8)):
        r=check2(k,(4+k,4),a,Fr(random.randint(-30,30),7),w,f)
        allok&=r[0] and r[1]
print("(2) exact identity, k in {-2,0,1,3}, a = -7..7, a != 0:", allok)

# (1)
rng=np.random.default_rng(3)
def average(N,r,eta,umax=4000.,pts=400001):
    A=rng.normal(size=(N,N)); K0=(A+A.T)/2
    P=np.zeros(N); P[:r]=1
    phi=np.zeros(N); phi[:r]=rng.normal(size=r)
    # exact in finite dimension: eigenvalues mu_j(u) are strictly decreasing where Pi psi != 0;
    # integrate with a graded grid in u = tan-type variable
    s=np.linspace(-1,1,pts); s=(s[1:]+s[:-1])/2; ds=2/(pts-1)
    # u = c*s/(1-s^2)
    c=2.0
    us=c*s/(1-s**2); jac=c*(1+s**2)/(1-s**2)**2
    tot=0.0
    B=20000
    for i in range(0,len(us),B):
        u=us[i:i+B]
        M=K0[None]-u[:,None,None]*np.diag(P)[None]
        e,v=np.linalg.eigh(M)
        c2=np.einsum('i,kij->kj',phi,v)**2
        tot+=np.sum(np.sum(c2*(np.abs(e)<=eta),axis=1)*jac[i:i+B])*ds
    return tot/(2*eta*np.dot(phi,phi))
for (N,r,eta) in ((5,3,0.1),(6,2,0.3),(7,5,0.05),(6,5,1.0)):
    print("(1) N,rank,eta =",N,r,eta," integral/(2 eta |phi|^2) =",round(average(N,r,eta),4))
