# Gap at an exact double resonance of the almost Mathieu operator, v(x) = 2*lam*cos(2 pi x).
# 2x + n1*omega in Z: the operator is symmetric about n1/2, the classes b and j meet at the distance n1.
# Splitting = |even eigenvalue - odd eigenvalue| (minimum of the gap over t, by symmetry).
import gmpy2, numpy as np, sys, math
from gmpy2 import mpfr
gmpy2.get_context().precision = 1400
PI = gmpy2.const_pi()
def omega_of(name):
    if name=='golden': return (gmpy2.sqrt(mpfr(5))-1)/2
    if name=='cubic':  return gmpy2.root(mpfr(2),3)-1
    if name=='pi': return PI-3
def solve_shift(diag, off, e, rhs):
    # tridiagonal solve (T-e)y=rhs without pivoting in high precision
    n=len(diag); c=[None]*n; d=[None]*n
    p=diag[0]-e; c[0]=off[0]/p if n>1 else mpfr(0); d[0]=rhs[0]/p
    for i in range(1,n):
        p=diag[i]-e-off[i-1]*c[i-1]
        if i<n-1: c[i]=off[i]/p
        d[i]=(rhs[i]-off[i-1]*d[i-1])/p
    y=[None]*n; y[-1]=d[-1]
    for i in range(n-2,-1,-1): y[i]=d[i]-c[i]*y[i+1]
    return y
def rqi(diag, off, e0, v0, it=9):
    e=mpfr(e0); v=[mpfr(float(a)) for a in v0]
    for k in range(it):
        v=solve_shift(diag,off,e+mpfr(2)**(-1300),v)
        nrm=gmpy2.sqrt(sum(a*a for a in v)); v=[a/nrm for a in v]
        e2=sum(diag[i]*v[i]*v[i] for i in range(len(v)))+2*sum(off[i]*v[i]*v[i+1] for i in range(len(v)-1))
        if abs(e2-e)<mpfr(2)**(-1200): e=e2; break
        e=e2
    return e,v
def run(lam,name,ns,s,R=70):
    om=omega_of(name); out=[]
    for n1 in ns:
        x=-n1*om/2+mpfr(s)/2
        V=lambda n: 2*lam*gmpy2.cos(2*PI*(x+n*om))
        # local state near 0
        loc=np.diag([float(V(n)) for n in range(-R,R+1)])+np.diag(np.ones(2*R),1)+np.diag(np.ones(2*R),-1)
        if n1<=2*R:  # avoid the partner site: use a shorter box
            r=max(3,(n1-1)//2) if n1>7 else 3
            loc=np.diag([float(V(n)) for n in range(-r,r+1)])+np.diag(np.ones(2*r),1)+np.diag(np.ones(2*r),-1)
        else: r=R
        w,U=np.linalg.eigh(loc); k=np.argmax(np.abs(U[r,:])); e0=w[k]; u=U[:,k]
        # half chains
        if n1%2==0:
            c=n1//2
            sites=list(range(-R,c)); do=[V(n) for n in sites]; oo=[mpfr(1)]*(len(sites)-1)
            sites2=list(range(-R,c+1)); de=[V(n) for n in sites2]; oe=[mpfr(1)]*(len(sites2)-2)+[gmpy2.sqrt(mpfr(2))]
        else:
            c=(n1-1)//2
            sites=list(range(-R,c+1)); do=[V(n) for n in sites]; oo=[mpfr(1)]*(len(sites)-1); do[-1]-=1
            sites2=sites; de=[V(n) for n in sites2]; de[-1]+=1; oe=oo
        def start(st):
            return [float(u[n+r]) if -r<=n<=r else 1e-8 for n in st]
        eo,vo=rqi(do,oo,e0,start(sites)); ee,ve=rqi(de,oe,e0,start(sites2))
        gap=abs(eo-ee); amp=max(abs(a) for a in ve)
        out.append((n1,float(ee),float(gmpy2.log(gap)),float(amp)))
    return out
if __name__=='__main__':
    for lam in (2,3):
        for name in ('golden','cubic'):
            for s in (0,1):
                ns=[10,15,20,25,30,40,50,60,80,100,120,150,200,300]
                res=run(lam,name,ns,s)
                L=math.log(lam)
                print('lam',lam,name,'s',s,'L=log lam = %.5f'%L)
                for n1,e,lg,amp in res:
                    print('  n1=%4d  e1=%+.8f  -log(gap)=%10.4f  -log(gap)-L*n1=%8.4f  ratio=%.5f  max|phi|=%.3f'%(n1,e,-lg,-lg-L*n1,-lg/(L*n1),amp))
