import numpy as np, scipy.linalg as sl
om=(np.sqrt(5)-1)/2
lam=3.0
def v1(x): return 2*lam*np.cos(2*np.pi*x)+0.8*np.cos(4*np.pi*x+1.0)+0.3*np.sin(6*np.pi*x)
E0=0.7; b=0.137
def mk(s): return lambda y: E0-v1(s*(y-b))
p,q=610,987
def LE(v,e,y,nx=24):
    # (1/q) mean over x in [0,1/q) of log spectral radius for the approximant p/q
    x=(np.arange(nx)+0.5)/nx/q + 1j*y
    M=np.zeros((nx,2,2),complex); M[:,0,0]=1; M[:,1,1]=1; lg=np.zeros(nx)
    for n in range(q):
        t=e-v(x+n*p/q)
        a=t*M[:,0,0]-M[:,1,0]; c=t*M[:,0,1]-M[:,1,1]
        M=np.stack([np.stack([a,c],-1),np.stack([M[:,0,0],M[:,0,1]],-1)],-2)
        m=np.abs(M).max(axis=(1,2)); M/=m[:,None,None]; lg+=np.log(m)
    ev=np.abs(np.linalg.eigvals(M)).max(axis=1)
    return (lg+np.log(ev)).mean()/q
for s in (1,-1):
    v2=mk(s)
    md=0
    for e in (0.3+0.2j,-5.1+0.05j,6.9+0.4j,2.2+1.1j,-3.3-0.3j):
        for y in (-0.2,-0.05,0.03,0.12,0.3):
            d=LE(v2,E0-e,y)-LE(v1,e,s*y); md=max(md,abs(d))
    print('s',s,'max |L2(E0-e,y)-L1(e,s y)| =',md, ' (compare L1(e,y)-L1(e,-y) at one point:',LE(v1,2.2+1.1j,0.12)-LE(v1,2.2+1.1j,-0.12),')')
# density of states, w
N=8000
def eigs(v,x0): return sl.eigh_tridiagonal(v(x0+om*np.arange(N)),np.ones(N-1),eigvals_only=True)
ev1=eigs(v1,0.3)
print('spectrum hull of v1 approx',ev1.min(),ev1.max(),' largest gaps:',np.sort(np.diff(ev1))[-4:])
def w(ev,z): return np.mean(np.log(z-ev))   # Im z>0 -> arg in (0,pi)
# ell and a : slope 2 pi region
def ell(v,e,y=0.2): return LE(v,e,y)-2*np.pi*y
for y in (0.1,0.15,0.2,0.25): print('slope test e=1+0.3i, y=',y,ell(v1,1+0.3j,y))
# holomorphic W with Re W = ell : integrate derivative d/dz = ell_x - i ell_y along path
def dW(v,z,h=1e-3): return (ell(v,z+h)-ell(v,z-h))/(2*h)-1j*(ell(v,z+1j*h)-ell(v,z-1j*h))/(2*h)
def Wdiff(v,z0,z1,n=8):
    t,wg=np.polynomial.legendre.leggauss(n); t=(t+1)/2; wg=wg/2
    return sum(wi*dW(v,z0+ti*(z1-z0)) for ti,wi in zip(t,wg))*(z1-z0)
def theta(v,ev,z,sg,zr):
    # W normalized with W(zr) real=ell(zr), zr real ref point ; W# (e)=conj W(conj e)
    Wz=ell(v,zr)+Wdiff(v,zr,z); Wc=ell(v,zr)+Wdiff(v,zr,np.conj(z))
    Ws=np.conj(Wc)
    lh=(Wz+Ws)/2; a=(Wz-Ws)/(4j*np.pi)
    return sg*(1j/(2*np.pi))*(w(ev,z)-lh)+a
zr=1.0
pts=[1.0+0.2j,0.2+0.4j,2.5+0.1j,-1.5+0.3j,3.5+0.5j]
for s in (1,-1):
    v2=mk(s); ev2=eigs(v2,s*0.3+b)
    print('s',s,' DOS check: max|sorted(E0-ev1)-ev2|=',np.abs(np.sort(E0-ev1)-ev2).max() if s==1 else 'reflected lattice: '+str(np.abs(np.sort(E0-ev1)-sl.eigh_tridiagonal(v2(s*0.3+b-om*np.arange(N)),np.ones(N-1),eigvals_only=True)).max()))
    for sg in (1,-1):
        c=[]
        for z in pts:
            lhs=np.conj(theta(v2,np.sort(E0-ev1),E0-np.conj(z),-s*sg,E0-zr)); rhs=s*theta(v1,ev1,z,sg,zr)
            c.append(lhs-rhs)
        c=np.array(c); print('  s',s,'sigma',sg,'const:',np.round(c,5),' spread',np.abs(c-c[0]).max())
