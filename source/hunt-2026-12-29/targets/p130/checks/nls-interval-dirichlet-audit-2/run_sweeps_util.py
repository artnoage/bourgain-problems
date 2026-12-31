import time
import sweeps
from sweeps import *
from mpmath import mpf
def show(name,lp,s,l=INF,H=None):
    q=(len(lp)+2)*max(1,max(abs(n) for n,_ in lp)); H=H or 4*GAM*(q*(len(lp)+8))**2
    c1=-sum(x for n,x in lp); p1=-sum(x*n for n,x in lp)
    assert not (c1==0 and p1==0) and c1 in (0,2,-2),(c1,p1)
    t=time.time()
    cp=laurent(lambda h:P(s,l,lam(lp,h)),H); cm=laurent(lambda h:P(s,l,lam(lp,-h)),H)
    a=[c/mpf(q)**(2*k) for k,c in enumerate(cp)]; b=[(-1)**k*c/mpf(q)**(2*k) for k,c in enumerate(cm)]
    def nz(x,k): return abs(x)*(mpf(q)*q/H)**k>mpf(10)**-45      # threshold for the value c_k H^-k
    order=next((k for k in range(8) if nz(a[k],k)),'>=8')
    same=all(abs(a[k]-b[k])*(mpf(q)*q/H)**k<mpf(10)**-35 for k in range(7))
    print(f"{name}: c'={c1} p'={p1} q={q} sweep {s}{'' if l==INF else ' stage '+str(l)}, degree {len(lp)+2}: order in 1/h: {order}, c_k equal for +-h: {same}, c_k/q^(2k):",["%.2e"%float(x) if nz(x,k) else '0' for k,x in enumerate(a[:6])]," [%.1fs]"%(time.time()-t),flush=True)
