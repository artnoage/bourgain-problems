import numpy as np, scipy.linalg as sl
om=(np.sqrt(5)-1)/2
lam=10.
v=lambda x: lam*(np.cos(2*np.pi*x)-0.25*np.cos(4*np.pi*x))
def LE(e,y,p=610,q=987,nx=24):
    x=(np.arange(nx)+0.5)/nx/q + 1j*y
    M=np.zeros((nx,2,2),complex); M[:,0,0]=1; M[:,1,1]=1; lg=np.zeros(nx)
    for n in range(q):
        t=e-v(x+n*p/q)
        a=t*M[:,0,0]-M[:,1,0]; c=t*M[:,0,1]-M[:,1,1]
        M=np.stack([np.stack([a,c],-1),np.stack([M[:,0,0],M[:,0,1]],-1)],-2)
        m=np.abs(M).max(axis=(1,2)); M/=m[:,None,None]; lg+=np.log(m)
    ev=np.abs(np.linalg.eigvals(M)).max(axis=1)
    return (lg+np.log(ev)).mean()/q
N=4000
ev,V=sl.eigh_tridiagonal(v(om*np.arange(N)),np.ones(N-1))
# discard edge states
cen=np.array([np.sum(np.arange(N)*V[:,i]**2) for i in range(N)]); wd=np.array([np.sqrt(max(0,np.sum(np.arange(N)**2*V[:,i]**2)-cen[i]**2)) for i in range(N)])
ok=(cen>50)&(cen<N-50)
E=ev[ok]
print('hull',E.min(),E.max())
ys=np.array([0,0.005,0.01,0.015,0.02,0.03,0.04,0.05,0.07,0.1])
for k in list(range(-1,-30,-4))+[-200,-600,-1500,-3000]:
    e=E[k]; L=[LE(e,y) for y in ys]; sl_=np.diff(L)/np.diff(ys)/(2*np.pi)
    print('E=%.6f'%e,'L(E)=%.4f'%L[0],'slopes/2pi:',np.round(sl_,3))
