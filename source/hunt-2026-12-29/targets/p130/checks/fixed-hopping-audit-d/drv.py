import numpy as np, ctypes, scipy.linalg as sl
lib=ctypes.CDLL('./libnls.so'); D=ctypes.POINTER(ctypes.c_double)
def al(shape):
    n=int(np.prod(shape)); buf=np.empty(n+8); off=(-(buf.ctypes.data//8))%8; return buf[off:off+n].reshape(shape)
def p(a): return a.ctypes.data_as(D)
def setup(V,dt):
    n=len(V); E,Q=sl.eigh_tridiagonal(V,np.ones(n-1)); psi=Q.T.copy()
    U=(Q*np.exp(-1j*dt*E))@Q.T
    m=1
    while m<n-1 and np.max(np.abs(np.diagonal(U,m)))>1e-15: m+=1
    m=min(m,n-1)
    B=np.zeros((n,2*m+1),complex)
    for x in range(n):
        lo,hi=max(0,x-m),min(n-1,x+m); B[x,lo-x+m:hi-x+m+1]=U[x,lo:hi+1]
    # labelling j -> centre
    return E,psi,B,m
def label(psi):
    """bijection j->mode index with |j-centre| small: assignment by centre of mass order (1d: sort by centre)"""
    n=psi.shape[0]; from scipy.optimize import linear_sum_assignment
    r,c=linear_sum_assignment(-(psi**2)); lab=np.empty(n,int); lab[c]=r; return lab   # lab[x]= mode with label x
def run(V,b,g,q0,dt,T,every,r=10,nhist=0):
    n=len(V); E,psi,B,m=setup(V,dt); Ur=B.real.copy(); Ui=B.imag.copy()
    re=al((n,8)); im=al((n,8)); re[:]=q0.real; im[:]=q0.imag
    out=[np.zeros((n,8)) for _ in range(5)]; hist=np.zeros((max(nhist,1),8,3))
    ns=int(round(T/(dt*every)))
    lib.run(n,m,p(Ur),p(Ui),p(psi),p(E),p(np.ascontiguousarray(b,float)),p(np.ascontiguousarray(g,float)),ctypes.c_double(dt),ctypes.c_long(ns),every,r,p(re),p(im),*[p(o) for o in out],p(hist),nhist)
    Jmax,Jmin,Qmax,Wmin,dphi=out
    return dict(E=E,psi=psi,J0=np.abs(psi@q0)**2,Jmax=Jmax,Jmin=Jmin,Qmax=Qmax,Wmin=Wmin,dphi=dphi,qT=re+1j*im,hist=hist,T=ns*dt*every,m=m)
