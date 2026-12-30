# Sanity experiment (floating point, not a proof): reflection groups in N disjoint balls of R^3; law of Z(b;q_a,p_a') under theta_{a,a'}.
import numpy as np, sys
rng=np.random.default_rng(7)
def R(v): v=v/np.linalg.norm(v); return np.eye(len(v))-2*np.outer(v,v)
def J(v): return v/np.dot(v,v)
def Jp(v): return R(v)/np.dot(v,v)
class El:
    __slots__=('p','q','l','O','w')
    def __init__(s,p,q,l,O,w): s.p,s.q,s.l,s.O,s.w=p,q,l,O,w
    def __call__(s,x): return s.p+s.l*s.O@J(x-s.q)
def mul(a,b):
    w=b.p-a.q; n=w@w
    return El(a(b.p), b.q+b.l*b.O.T@J(a.q-b.p), a.l*b.l/n, a.O@R(w)@b.O, a.w+b.w)
def words(C,r,tau):
    N=len(C); gens=[El(C[i],C[i],r[i]**2,np.eye(3),(i,)) for i in range(N)]
    out=[];st=list(gens)
    while st:
        g=st.pop()
        if g.l<=tau: out.append(g); continue
        for i in range(N):
            if i!=g.w[-1]: st.append(mul(g,gens[i]))
    return gens,out
def delta(C,r,n=5):
    # critical exponent estimate: spectral radius of sum over words of length n via partition function ratio
    N=len(C); gens=[El(C[i],C[i],r[i]**2,np.eye(3),(i,)) for i in range(N)]
    lev=[gens]
    for k in range(n-1): lev.append([mul(g,gens[i]) for g in lev[-1] for i in range(N) if i!=g.w[-1]])
    L1=np.array([g.l for g in lev[-1]]);L0=np.array([g.l for g in lev[-2]])
    lo,hi=0.01,3
    for _ in range(60):
        m=(lo+hi)/2
        if (L1**m).sum()>(L0**m).sum(): lo=m
        else: hi=m
    return m
def check_chain(gens,out,k=2):
    pass
def experiment(C,r,tau,name,npairs=60):
    gens,S=words(C,r,tau); d=delta(C,r); idx=rng.integers(0,len(S),(npairs,2))
    P=np.array([g.p for g in S]);Q=np.array([g.q for g in S]);L=np.array([g.l for g in S]);O=np.array([g.O for g in S])
    first=np.array([g.w[0] for g in S]); last=np.array([g.w[-1] for g in S])
    lam=[];dets=[]
    for i,j in idx:
        a,ap=S[i],S[j]
        ok=(first!=a.w[-1])&(last!=ap.w[0])
        y,x=a.q,ap.p
