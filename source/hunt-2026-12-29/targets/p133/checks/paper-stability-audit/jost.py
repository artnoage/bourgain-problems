"""Jost solutions, phases and distorted waves for (E_k); double precision, vectorised in k.
p''+k^2 p = -(9w p+6w q),  q''-mu^2 q = -(6w p+9w q),  w = sech^2(2y)."""
import numpy as np
from scipy.integrate import solve_ivp
Y0=0.35; NT=60
def series(k):
    k=np.asarray(k,float); mu=np.sqrt(k*k+2)
    wj=np.array([0]+[4*(-1)**(j-1)*j for j in range(1,NT+1)],float)
    a=np.zeros((NT+1,2,k.size),complex); b=np.zeros((NT+1,2,k.size))
    a[0,0]=1; b[0,1]=1
    for n in range(1,NT+1):
        s1=np.tensordot(wj[1:n+1],a[n-1::-1,0][:n],axes=(0,0)); s2=np.tensordot(wj[1:n+1],a[n-1::-1,1][:n],axes=(0,0))
        a[n,0]=-(9*s1+6*s2)/(16*n*n-8j*k*n)
        a[n,1]=-(6*s1+9*s2)/((1j*k-4*n)**2-mu**2)
        s1=np.tensordot(wj[1:n+1],b[n-1::-1,0][:n],axes=(0,0)); s2=np.tensordot(wj[1:n+1],b[n-1::-1,1][:n],axes=(0,0))
        b[n,0]=-(9*s1+6*s2)/((mu+4*n)**2+k*k)
        b[n,1]=-(6*s1+9*s2)/((mu+4*n)**2-mu**2)
    return k,mu,a,b
def eval_series(S,y):
    """y: 1d array >= Y0; returns f1,f3 and derivatives with shape (2,len(y),len(k))"""
    k,mu,a,b=S; y=np.asarray(y,float); n=np.arange(NT+1)
    X=np.exp(-4*np.outer(y,n))              # (ny,NT+1)
    e1=np.exp(1j*np.outer(y,k)); e3=np.exp(-np.outer(y,mu))
    f1=np.einsum('yn,nck->cyk',X,a)*e1; f3=np.einsum('yn,nck->cyk',X,b)*e3
    f1d=np.einsum('yn,nck->cyk',X*(-4*n),a)*e1+1j*k*f1
    f3d=np.einsum('yn,nck->cyk',X*(-4*n),b)*e3-mu*f3
    return f1,f1d,f3,f3d
def inner(S,ygrid,rtol=1e-12,atol=1e-13):
    """values on ygrid subset [0,Y0] by integration from Y0 to 0"""
    k,mu,a,b=S; nk=k.size
    f1,f1d,f3,f3d=[g[:,0,:] for g in eval_series(S,[Y0])]
    def rhs(y,v):
        v=v.reshape(8,nk); w=1/np.cosh(2*y)**2
        out=np.empty_like(v)
        for o in (0,4):
            p,q,pd,qd=v[o],v[o+1],v[o+2],v[o+3]
            out[o]=pd; out[o+1]=qd; out[o+2]=-k*k*p-w*(9*p+6*q); out[o+3]=mu*mu*q-w*(6*p+9*q)
        return out.ravel()
    v0=np.concatenate([f1[0],f1[1],f1d[0],f1d[1],f3[0]+0j,f3[1]+0j,f3d[0]+0j,f3d[1]+0j])
    te=np.sort(np.unique(np.concatenate([[0.0],np.asarray(ygrid,float)])))[::-1]
    sol=solve_ivp(rhs,(Y0,0.0),v0,method='DOP853',rtol=rtol,atol=atol,t_eval=te)
    assert sol.success
    V=sol.y.T.reshape(len(te),8,nk)[::-1]; te=te[::-1]
    return te,V   # V[i]= p1,q1,p1',q1',p3,q3,p3',q3' at te[i]
def phases(k,V0):
    """V0 = V at y=0; k increasing, k[0]=0"""
    f1=V0[0:2]; f1d=V0[2:4]; f3=V0[4:6].real; f3d=V0[6:8].real
    out={}
    for s,(l1,l3) in {'+':(f1d,f3d),'-':(f1,f3)}.items():
        D=l1[0]*l3[1]-l1[1]*l3[0]
        ph=np.conj(D)/D
        d=np.unwrap(np.angle(ph))/2; d-=d[0]-0.0
        det=l1[0]*np.conj(l1[1])-l1[1]*np.conj(l1[0])
        c=np.exp(-1j*d)*det/(2j*D)
        out[s]=(D,d,c)
    return out
