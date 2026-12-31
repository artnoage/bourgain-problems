"""Test of Theorem 3 (a) / Theorem 1 (b) for ONE factor.
F = {0,1,3} in Z (and the translate {1,2,4}, 0 not in F, for N_delta), reduction modulo p,
kappa = Fejer kernel of order R, p >= 2R+1, rho = delta_0 + sum (1/hat kappa(k) - 1) k dx.
Checked:  S(F) <= S(F mod p) <= ||rho|| S(F);
          N_d(F) <= ||rho|| N_d(F mod p),  N_d(F mod p) <= ||rho||^2 N_d(F).
S is computed by alternating maximisation (a lower bound for the maximum, many starts); for three elements the exact value
in Z is sec(pi/(2n)), n = max difference / gcd  (Neuwirth, arXiv:math/0102145v1, 19 February 2001, Theorem 4.3), that is,
2/sqrt 3 for {0,1,3}.
N_d in Z is replaced by N_d in Z/q with a large q (q = 161). Floating point; not a part of a proof.
"""
import numpy as np, cvxpy as cp, warnings
warnings.filterwarnings("ignore")
rng=np.random.default_rng(1)

def chars(F,p):                       # matrix [g,k] of characters on Z/p
    g=np.arange(p)
    return np.exp(2j*np.pi*np.outer(g,F)/p)

class Sidon:
    def __init__(s,F,p):
        s.C=chars(F,p); n=len(F)
        s.a=cp.Variable(n,complex=True); s.er=cp.Parameter(n); s.ei=cp.Parameter(n)
        obj=s.er@cp.real(s.a)-s.ei@cp.imag(s.a)     # Re sum eps_k a_k
        s.pr=cp.Problem(cp.Maximize(obj),[cp.abs(s.C@s.a)<=1])
    def step(s,eps):
        s.er.value=eps.real; s.ei.value=eps.imag
        s.pr.solve(solver=cp.CLARABEL); return s.pr.value,s.a.value
def sidon(F,p,starts=12):
    P=Sidon(F,p); best=0
    for _ in range(starts):
        eps=np.exp(2j*np.pi*rng.random(len(F))); old=0
        for _ in range(60):
            v,a=P.step(eps); val=np.abs(a).sum()/np.abs(P.C@a).max()
            eps=np.conj(a)/np.maximum(np.abs(a),1e-12)
            if val<old+1e-9: break
            old=val
        best=max(best,val)
    return best

def Nd(F,p,deltas,starts=10):
    C=chars(F,p); n=len(F)
    full=np.exp(-2j*np.pi*np.outer(np.arange(1,p//2+1),np.arange(p))/p)    # transforms at k=1..p/2
    P=Sidon(F,p)
    nu=cp.Variable(p,nonneg=True); d=cp.Parameter(nonneg=True); wr=cp.Parameter(p)
    Q=cp.Problem(cp.Maximize(wr@nu),[cp.sum(nu)==1,cp.abs(full@nu)<=d])
    out=[]
    for dl in deltas:
        d.value=dl; best=0
        for _ in range(starts):
            c=np.exp(2j*np.pi*rng.random(n)); old=0
            for _ in range(40):
                v,a=P.step(c)                       # best polynomial for the functional c
                a=a/np.abs(C@a).max()
                wr.value=(C@a).real                 # best measure for this polynomial
                Q.solve(solver=cp.CLARABEL)
                m=np.maximum(nu.value,0); m/=m.sum()
                c=(C*m[:,None]).sum(0)              # int k dnu
                val=abs((a*c).sum())
                if val<old+1e-8: break
                old=val
                c=c*np.exp(-1j*np.angle((a*c).sum()))
            best=max(best,val)
        out.append(best)
    return np.array(out)

def rhobound(F,R):
    return 1+sum(1/(1-abs(k)/(R+1))-1 for k in F)

print("Sidon constant of {0,1,3}: exact value in Z 2/sqrt3 = %.6f"%(2/np.sqrt(3)))
SZ=2/np.sqrt(3)
for p in [4,5,7,9,11,13,17,21,31,41,61,101]:
    R=(p-1)//2
    s=sidon([0,1,3],p)
    if R>=4 or R==3: b=rhobound([0,1,3],R) if R>3 or True else np.inf
    else: b=float('inf')
    ok = (SZ<=s+1e-6) and (s<=b*SZ+1e-6)
    print("p=%4d R=%3d  S(F mod p)=%.6f  ratio=%.6f  bound ||rho||<=%.4f  ok=%s"%(p,R,s,s/SZ,b,ok))

F=[1,2,4]; deltas=[0.1,0.3,0.5,0.7,0.9]
print("\nN_delta of {1,2,4}; delta =",deltas)
ref=Nd(F,161,deltas); print("Z (q=161):",np.round(ref,5))
for p in [9,11,13,21,41,81]:
    R=(p-1)//2; v=Nd(F,p,deltas); b=rhobound(F,R)
    ok=np.all(ref<=b*v+1e-5) and np.all(v<=b*b*ref+1e-5)
    print("p=%3d R=%2d:"%(p,R),np.round(v,5)," ||rho||<=%.4f  ok=%s"%(b,ok))
