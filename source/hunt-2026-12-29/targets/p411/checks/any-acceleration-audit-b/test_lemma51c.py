"""
Deterministic high precision test of (5.3), (5.5), Phi <= Lambda_p and of Lemma 5.1 (ii) on the curve
e^2 = t^2+g^2 over the unit disc.  Uniformization t=(w-g^2/w)/2, e=(w+g^2/w)/2, w in C*.
O = {|t|<1} minus the killing set {N(w)<=r}, N^2=|e-eb|^2+|t-tb|^2, p = log(R1/N) (superharmonic), c0'=log(R1/r).
Harmonic functions on the triply connected domain O are represented by Laurent series + logs (least squares on the boundary).
"""
import numpy as np
g=0.3; R1=4.0; eb,tb=0.45+0.1j,0.2+0j
T=lambda w:(w-g*g/w)/2
E=lambda w:(w+g*g/w)/2
N=lambda w:np.sqrt(np.abs(E(w)-eb)**2+np.abs(T(w)-tb)**2)
GD=lambda t,s:np.log(np.abs(1-t*np.conj(s))/np.abs(t-s))
def fibre(s):
    r=np.sqrt(s*s+g*g+0j); return [s+r,s-r]
def boundary(r,n=900):
    th=2*np.pi*np.arange(n)/n
    t=np.exp(1j*th)
    s=np.sqrt(t+1j*g)*np.sqrt(t-1j*g)  # continuous branch ~ t for |t|=1
    # fix continuity
    for i in range(1,n):
        if abs(s[i]-s[i-1])>abs(s[i]+s[i-1]): s[i]=-s[i]
    outer=t+s; inner=t-s
    if np.mean(np.abs(outer))<np.mean(np.abs(inner)): outer,inner=inner,outer
    # hole: star-shaped around its centre c (the minimum point of N on the curve)
    from scipy.optimize import minimize
    f=lambda z:N(z[0]+1j*z[1])
    w0=fibre(tb)[0]; best=minimize(f,[w0.real,w0.imag],method="Nelder-Mead",options=dict(xatol=1e-13,fatol=1e-15,maxiter=5000))
    c=best.x[0]+1j*best.x[1]
    hole=[]
    for a in th:
        lo,hi=0,1.0
        # first crossing along the ray
        rr=np.linspace(0,1.0,2001); v=N(c+rr*np.exp(1j*a))-r
        k=np.argmax(v>0); lo,hi=rr[k-1],rr[k]
        for _ in range(60):
            m=(lo+hi)/2
            if N(c+m*np.exp(1j*a))>r: hi=m
            else: lo=m
        hole.append(c+lo*np.exp(1j*a))
    return outer,inner,np.array(hole),c,best.fun
class Dir:
    def __init__(s,r,M=60):
        s.o,s.i,s.h,s.c,s.nmin=boundary(r)
        s.M=M; s.b=np.concatenate([s.o,s.i,s.h]); s.Z=np.concatenate([np.zeros(len(s.o)+len(s.i)),np.ones(len(s.h))])
        s.ro=np.max(np.abs(s.o)); s.ri=np.min(np.abs(s.i)); s.rh=np.max(np.abs(s.h-s.c))
        A=s.basis(s.b); s.sc=np.linalg.norm(A,axis=0); s.A=A/s.sc
        s.pinv=np.linalg.pinv(s.A,rcond=1e-14)
    def basis(s,w):
        w=np.atleast_1d(w); cols=[np.ones(len(w)),np.log(np.abs(w)),np.log(np.abs(w-s.c))]
        for n in range(1,s.M+1):
            z=(w/s.ro)**n; cols+= [z.real,z.imag]
            z=(np.mean(np.abs(s.i))/w)**n; cols+= [z.real,z.imag]
            z=(s.rh/(w-s.c))**n; cols+= [z.real,z.imag]
        return np.array(cols).T
    def solve(s,data):
        co=s.pinv@data; res=np.max(np.abs(s.A@co-data)); return co,res
    def ev(s,co,w): return s.basis(w)/s.sc@co
for r in [0.2,0.3,0.35]:
    D=Dir(r)
    q=fibre(-0.3)[0]
    co,res=D.solve(D.Z); om=D.ev(co,q)[0]
    print("r=%.2f (min N on the curve %.3f)  omega(Z)=%.6f  bound p/c0'=%.6f  residual %.1e"%(r,D.nmin,om,np.log(R1/N(q))/np.log(R1/r),res))
    mx=0
    for s in [-0.45,-0.1,0.0,0.2,0.4]:
        lhs=0
        for q0 in fibre(s):
            if N(q0)>r:
                co,res1=D.solve(np.log(np.abs(D.b-q0))); lhs+=-np.log(abs(q-q0))+D.ev(co,q)[0]; mx=max(mx,res1)
        co,res2=D.solve(D.Z*GD(T(D.b),s)); rhs=GD(-0.3,s)-D.ev(co,q)[0]; mx=max(mx,res2)
        print("   s=%5.2f lhs=%.7f rhs=%.7f diff=%.1e"%(s,lhs,rhs,lhs-rhs))
    print("   largest boundary residual %.1e"%mx)
    # Lemma 5.1 (ii): T = small interval, q_s on the upper sheet; Phi on both sheets
    for (a0,b0) in [(-0.45,-0.35),(-0.31,-0.29),(0.05,0.10)]:
        S=np.linspace(a0,b0,41); S=(S[1:]+S[:-1])/2; p=b0-a0; Lam=np.log(4*np.e/p)
        qs=[fibre(s)[0] for s in S]
        if min(N(np.array(qs)))<=r: 
            print("   T=[%.2f,%.2f]: some q_s killed, skipped"%(a0,b0)); continue
        data=np.mean([np.log(np.abs(D.b-x)) for x in qs],axis=0); co,res3=D.solve(data)
        Phi=lambda w: -np.mean([np.log(np.abs(w-x)) for x in qs],axis=0)+D.ev(co,w)
        t1=np.linspace(-0.5,0.5,201)+1e-4
        ph=np.array([[Phi(np.array([x]))[0] if N(x)>r else 0. for x in fibre(t)] for t in t1])
        cz,_=D.solve(D.Z); eps_c0=np.mean([D.ev(cz,x)[0] for x in qs])
        print("   T=[%.2f,%.2f] Lambda_p=%.3f  max Phi=%.3f  mean omega(Z)=%.3f  fraction of t1 with sum Phi<0.12: %.3f  (bound of the lemma with omega in place of eps/c0: %.2f)"%(a0,b0,Lam,ph.max(),eps_c0,np.mean(ph.sum(axis=1)<0.12),min(1,24*eps_c0)))
