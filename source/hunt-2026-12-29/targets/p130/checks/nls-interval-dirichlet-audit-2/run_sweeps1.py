import sys,time
sys.path.insert(0,'.')
import sweeps
from sweeps import *
sweeps.DEG=(6,)
def show(name,lp,s,l=INF,H=None):
    q=(len(lp)+2)*max(1,max(abs(n) for n,_ in lp)); H=H or 4*GAM*q*q
    t=time.time()
    cp=laurent(lambda h:P(s,l,lam(lp,h)),H); cm=laurent(lambda h:P(s,l,lam(lp,-h)),H)
    from mpmath import mpf
    # normalised by q^{2k}
    tol=mpf(10)**-25
    a=[c/mpf(q)**(2*k) for k,c in enumerate(cp)]; b=[(-1)**k*c/mpf(q)**(2*k) for k,c in enumerate(cm)]
    order=next((k for k in range(8) if abs(a[k])>tol),'>=8')
    same=all(abs(a[k]-b[k])<=mpf(10)**-18*(1+abs(a[k])) for k in range(6))
    print(f"{name}: sweep {s} degree {len(lp)+2} order of the coefficient in 1/h: {order}, c_k equal for +-h: {same}, c_k/q^(2k):",["%.3e"%float(x) for x in a[:5]],"  [%.1fs]"%(time.time()-t),flush=True)
L4=[((1,1),(2,1),(1,-1),(4,-1)),((1,1),(1,1),(3,1),(2,-1)),((1,-1),(3,-1),(-2,-1),(2,1))]
L6=[((1,1),(2,1),(1,-1),(4,-1),(3,1),(3,-1)),((1,1),(2,1),(2,-1),(4,-1),(3,1),(-1,-1)),((1,1),(1,1),(3,1),(2,-1),(2,1),(2,-1)),((1,-1),(1,-1),(1,-1),(2,-1),(3,1),(3,1))]
for lp in L4: show("low 4",lp,1)
for lp in L6:
    for s in (1,2): show("low 6",lp,s)
