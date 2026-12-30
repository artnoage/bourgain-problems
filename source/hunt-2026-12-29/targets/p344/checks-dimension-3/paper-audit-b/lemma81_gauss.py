# Gaussian tests of Lemma 8.1 with sw = 0.
# v_i(x) = sum over tubes of exp(-pi <A x,x>) with A >= 0 and A n = 0, n = e_i - mu c, |c_l| <= 2: then d_i v_i = mu sum_l d_l (c_l v_i), i.e. (8.2) with H_l = c_l v.
# single Gaussians: exact determinants. We maximise ratio  P_t(prod v_i^a)(x) / prod (P_t v_i(x))^a  over x, t, A_i, c_i.
import numpy as np
from scipy.optimize import minimize
a=0.5-2.0**-12
rng=np.random.default_rng(0)
def build(par,mu):
    # par: for each i: 3 numbers for a 2x2 Cholesky factor, 3 numbers c; then log t, x (3)
    As=[];
    for i in range(3):
        p=np.clip(par[6*i:6*i+6],-5,5)
        L=np.array([[np.exp(p[0]),0],[p[1],np.exp(p[2])]])
        c=2*np.tanh(p[3:6])
        n=np.eye(3)[i]-mu*c; n/=np.linalg.norm(n)
        # basis orthogonal to n
        Q,_=np.linalg.qr(np.column_stack([n,np.eye(3)[(i+1)%3],np.eye(3)[(i+2)%3]]))
        E=Q[:,1:]
        As.append(E@L@L.T@E.T)
    t=np.exp(np.clip(par[18],-8,8)); x=np.clip(par[19:22],-50,50)
    return As,t,x
def logP(A,t,x,center):
    # log of P_t exp(-<A(y-c),(y-c)>) at x:  det(1+4tA)^(-1/2) exp(-<A(1+4tA)^-1 (x-c),(x-c)>)
    M=np.eye(3)+4*t*A
    y=x-center
    return -0.5*np.linalg.slogdet(M)[1]-y@A@np.linalg.solve(M,y)
def neg(par,mu,a):
    As,t,x=build(par,mu)
    A=a*(As[0]+As[1]+As[2])
    lhs=logP(A,t,x,np.zeros(3))
    rhs=a*sum(logP(Ai,t,x,np.zeros(3)) for Ai in As)
    return -(lhs-rhs)
for mu in [0.0,0.01,0.05,0.1,0.2]:
    best=-9
    for trial in range(16):
        p0=rng.normal(size=22)*1.5
        r=minimize(neg,p0,args=(mu,a),method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,xatol=1e-6,fatol=1e-9))
        r=minimize(neg,r.x,args=(mu,a),method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,xatol=1e-6,fatol=1e-9))
        best=max(best,-r.fun)
    print(f"mu={mu}: max ratio over single Gaussians = {np.exp(best):.5f}  (Lemma 8.1 with sw=0 claims a bound 2 for small absolute mu)")
# a > 1/2: ratio must blow up for t->infinity (sanity check that a_* < 1/2 matters)
for aa in [0.5-2**-12,0.5,0.55,0.6]:
    vals=[]
    for lt in [0,2,4,6,8]:
        par=np.zeros(22); par[18]=lt
        vals.append(np.exp(-neg(par,0.0,aa)))
    print("a=",aa,"ratios for log t=0,2,4,6,8:",np.round(vals,4))
