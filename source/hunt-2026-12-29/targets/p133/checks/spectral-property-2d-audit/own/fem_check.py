"""Non-rigorous plausibility test of Theorem 1 and Corollary 2 (own code, spectral elements, double precision; Q from mpmath/scipy).
For each sector: smallest value of h_l(w)/N_l(w) under the linear conditions."""
import numpy as np, scipy.integrate as si, scipy.linalg as sl
from numpy.polynomial.legendre import leggauss
import mpmath as mp
mp.mp.dps = 60
beta = mp.mpf('2.20620086465074607478363406457894019661027452060219')
# Q by a high precision Taylor method on [0,40]
def taylor_Q(beta, rend, h=mp.mpf(1)/8, N=60):
    out=[]; r=mp.mpf(0); a0=beta; a1=mp.mpf(0)
    while r<rend:
        a=[a0,a1]; sq=[]; F=[]
        for n in range(N-1):
            sq.append(mp.fsum(a[i]*a[n-i] for i in range(n+1)))
            F.append(a[n]-mp.fsum(a[i]*sq[n-i] for i in range(n+1)))
            if r==0: a.append(F[n]/((n+2)**2))
            else: a.append((r*F[n]+(F[n-1] if n else 0)-(n+1)**2*a[n+1])/(r*(n+1)*(n+2)))
        out.append((r,h,a))
        a0=mp.polyval(a[::-1],h); a1=mp.polyval([k*a[k] for k in range(len(a)-1,0,-1)],h)
        r+=h
    return out
seg=taylor_Q(beta,40)
starts=np.array([float(s[0]) for s in seg]); coefs=[np.array([float(c) for c in s[2]]) for s in seg]
def Qfun(r):
    r=np.atleast_1d(r); q=np.zeros_like(r); dq=np.zeros_like(r)
    idx=np.clip(np.searchsorted(starts,r,side='right')-1,0,len(starts)-1)
    for k in np.unique(idx):
        m=idx==k; t=r[m]-starts[k]; c=coefs[k]
        q[m]=np.polynomial.polynomial.polyval(t,c); dq[m]=np.polynomial.polynomial.polyval(t,np.arange(1,len(c))*c[1:])
    big=r>39
    q[big]=0; dq[big]=0
    return q,dq
print('Q(0)=',Qfun(0.)[0],' Q(1),Q\'(1)=',Qfun(1.),' Q(24)=',Qfun(24.))
# spectral elements: nodes = Lobatto
def lobatto(p):
    from numpy.polynomial.legendre import Legendre
    P=Legendre.basis(p); x=np.concatenate([[-1],np.sort(P.deriv().roots().real),[1]]); return x
p=10; xl=lobatto(p); xq,wq=leggauss(p+8)
V=np.array([[np.prod([(x-xl[k])/(xl[j]-xl[k]) for k in range(p+1) if k!=j]) for j in range(p+1)] for x in xq])
def dl(x,j):
    s=0
    for i in range(p+1):
        if i==j: continue
        s+=np.prod([(x-xl[k])/(xl[j]-xl[k]) for k in range(p+1) if k not in(i,j)])/(xl[j]-xl[i])
    return s
D=np.array([[dl(x,j) for j in range(p+1)] for x in xq])
def assemble(l,k,mesh):
    ne=len(mesh)-1; n=ne*p+1
    A=np.zeros((n,n)); B=np.zeros((n,n)); fs={}
    names=('Q','rQ','Q1','Q2','dQ'); F={a:np.zeros(n) for a in names}
    for e in range(ne):
        a,b=mesh[e],mesh[e+1]; J=(b-a)/2; r=(a+b)/2+J*xq; w=wq*J*r
        q,dq=Qfun(r); pot=k*q*r*dq
        ix=np.arange(e*p,e*p+p+1)
        G=D/J
        K=(G.T*w)@G+(V.T*(w*l*l/r**2))@V
        A[np.ix_(ix,ix)]+=K+(V.T*(w*pot))@V
        B[np.ix_(ix,ix)]+=K+(V.T*(w*np.exp(-r)))@V
        Q1=q+r*dq; Q2=q+2*r*dq+r**2*(q-q**3)
        for nme,f in zip(names,(q,r*q,Q1,Q2,dq)): F[nme][ix]+=V.T@(w*f)
    return A,B,F
mesh=np.concatenate([np.linspace(0,8,17),np.linspace(9,24,12),[28,34,42,56,80,120,200,400,1000,3000,10000]])
def best(l,k,conds):
    A,B,F=assemble(l,k,mesh)
    if l>0: A,B=A[1:,1:],B[1:,1:]; F={a:v[1:] for a,v in F.items()}
    if conds:
        C=np.array([sum(c*F[n] for n,c in cond.items()) for cond in conds])
        Z=sl.null_space(C)
        A,B=Z.T@A@Z,Z.T@B@Z
    ev=sl.eigh(A,B,eigvals_only=True,subset_by_index=[0,2])
    return ev
print('--- L1 (k=3) ---')
print('l=0 no condition      ',best(0,3,[]))
print('l=0 (w,Q)=0           ',best(0,3,[{'Q':1}]))
print('l=0 (w,Q)=(w,Q1)=0    ',best(0,3,[{'Q':1},{'Q1':1}]))
print('l=1 no condition      ',best(1,3,[]))
print('l=1 (w,rQ)=0          ',best(1,3,[{'rQ':1}]))
print('l=2 no condition      ',best(2,3,[]))
print('l=3 no condition      ',best(3,3,[]))
print('--- L2 (k=1) ---')
print('l=0 no condition      ',best(0,1,[]))
print('l=0 (w,Q1+.35Q2)=0    ',best(0,1,[{'Q1':1,'Q2':.35}]))
print('l=0 (w,Q1)=(w,Q2)=0   ',best(0,1,[{'Q1':1},{'Q2':1}]))
print('l=1 no condition      ',best(1,1,[]))
print('l=1 (w,Q\')=0          ',best(1,1,[{'dQ':1}]))
print('l=2 no condition      ',best(2,1,[]))
