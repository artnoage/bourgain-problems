# Numerical test (floating point, no proof) of the chain functional and the growth function.
import numpy as np, itertools
rng=np.random.default_rng(5)
k0=0.3; D1=1.0
cost=lambda d,N=D1: k0*np.log1p(np.abs(d)/N)

# Part A: finite node set, piecewise constant (in time) B>=0; brute force over all paths against dynamic programming
def dp(B,dt,X,phi0=None):
    n=len(X); C=cost(X[:,None]-X[None,:]); phi=np.zeros(n) if phi0 is None else phi0; hist=[phi]
    for j in range(B.shape[0]):
        phi=(phi+dt*B[j])[None,:]-C; phi=phi.max(axis=1); hist.append(phi)
    return np.array(hist)
def brute(B,dt,X):           # value for every end point x: sup over paths with last value x (degenerate last interval allowed)
    m,n=B.shape; best=np.full(n,-np.inf); C=cost(X[:,None]-X[None,:])
    for y in itertools.product(range(n),repeat=m):
        v=dt*sum(B[j,y[j]] for j in range(m))-sum(C[y[j],y[j+1]] for j in range(m-1))
        best=np.maximum(best,v-C[y[-1],:])
    return best
for trial in range(20):
    X=np.sort(rng.uniform(-6,6,5)); m=6; dt=0.7
    B=rng.exponential(1.0,(m,5))*(rng.random((m,5))<0.4)
    h=dp(B,dt,X); b=brute(B,dt,X)
    assert np.allclose(h[-1],b)
    G=lambda i,j: dp(B[i:j],dt,X)[-1].max()          # sup over all paths on [t_i,t_j] (as functional)
    tot=G(0,m)
    for i in range(m+1):
        assert tot<=G(0,i)+G(i,m)+1e-12                # (ii) subadditivity
        for j in range(i,m+1): assert G(i,j)<=tot+1e-12  # (i) monotonicity
    assert abs(dp(B[::-1],dt,X)[-1].max()-tot)<1e-12   # (iv) time reversal
    # superadditivity is false in general (jump cost at the interface)
    # (phi3): B<=(1/2)(4p)(G1+G2) pattern: B=B1+B2 -> G(B1+B2) <= (G(2B1)+G(2B2))/2
    B1=B*rng.random(B.shape); B2=B-B1
    s=lambda Z: dp(Z,dt,X)[-1].max()
    assert s(B)<=0.5*(s(2*B1)+s(2*B2))+1e-12
sup=0
for trial in range(200):
    X=np.sort(rng.uniform(-6,6,5)); B=rng.exponential(1.0,(6,5))*(rng.random((6,5))<0.4)
    G=lambda i,j: dp(B[i:j],0.7,X)[-1].max()
    sup=max(sup,G(0,3)+G(3,6)-G(0,6))
print('Part A ok; largest value of G(0,3)+G(3,6)-G(0,6): %.3f (positive: no superadditivity, only subadditivity is true and only that is claimed)'%sup)

# Part B: fine grid; (phi1),(phi2),(2.1),(2.2),(2.3)
k0=0.01; N0=2.0; D1=N0; Ns=[2.,4.,8.,16.]; dx=0.125; X=np.arange(-48,48,dx); n=len(X)
T=1.0; nt=80; dt=T/nt; R2=36.0
# complex b with peaks that jump
def bfield(t):
    v=np.zeros(n,complex)
    for (c,a,w0,om) in peaks: v+=a*(1+np.sin(om*t+c))*np.exp(-((X-c-3*np.sin(om*t))/w0)**2)*np.exp(1j*(om*t+c*X/9))
    return v
psi=lambda s: np.where(np.abs(s)<1,np.exp(-1/np.maximum(1-s*s,1e-12)),0.0)
def sm(N,j=0):
    m=int(N/dx); s=np.arange(-m,m+1)*dx/N; k=psi(s); k/=k.sum()
    if j==1:
        kk=np.where(np.abs(s)<1,psi(s)*(-2*s)/np.maximum(1-s*s,1e-12)**2,0.0)/psi(s).sum()/N; return kk
    return k
def supconv(f,N): return (f[None,:]-k0*np.log1p(np.abs(X[:,None]-X[None,:])/N)).max(axis=1)
worst=dict(p1=-9,p2=9,p21a=-9,p21b=-9,dt0=9,dtmin=9,der=0,nrm1=0,nrm2=0)
inner=np.abs(X)<=26
for trial in range(4):
    peaks=[(rng.uniform(-30,30),rng.uniform(1,12),rng.uniform(.2,1.5),rng.uniform(1,9)) for _ in range(7)]
    phi=np.zeros(n); mask=np.abs(X)<=R2; m=int(N0/dx)
    def Bf(t):
        a=np.where(mask,np.abs(bfield(t)),0); pad=np.pad(a,m); return 2*np.lib.stride_tricks.sliding_window_view(pad,2*m+1).max(axis=1)
    old=None
    for j in range(nt+1):
        t=j*dt
        reg={N:supconv(phi,N) for N in Ns}
        assert np.allclose(reg[N0],phi)                                        # phi^{(N0)}=phi
        pN={N:np.convolve(np.pad(reg[N],int(N/dx),mode='edge'),sm(N),mode='valid') for N in Ns}
        for N,Np in itertools.product(Ns,Ns):
            if N<=Np:
                worst['p21a']=max(worst['p21a'],(pN[N]-2-pN[Np])[inner].max()); worst['p21b']=max(worst['p21b'],(pN[Np]-pN[N]-k0*np.log(Np/N)-2)[inner].max())
        for N in Ns:
            d=np.gradient(pN[N],dx); worst['der']=max(worst['der'],np.abs(d[inner]).max()*N/k0)
            assert pN[N][inner].max()<=phi.max()+1e-12
        assert (phi-0).min()>=-1e-12
        i,l=rng.integers(0,n,2000),rng.integers(0,n,2000)
        worst['p1']=max(worst['p1'],(np.abs(phi[i]-phi[l])-k0*np.log1p(np.abs(X[i]-X[l])/N0)).max())
        if old is not None:
            bmid=np.minimum(np.abs(bfield(t)),np.abs(bfield(t-dt)))
            worst['dt0']=min(worst['dt0'],((pN[N0]-old)/dt-2*np.minimum(bmid,np.abs(bfield(t-dt/2))))[inner].min())
        old=pN[N0].copy()
        if j<nt:
            inc=dt*np.minimum(np.minimum(Bf(t),Bf(t+dt)),Bf(t+dt/2))*1.0       # lower Riemann sum
            phinew=supconv(phi+inc,N0)
            worst['p2']=min(worst['p2'],(phinew-phi-inc).min()); phi=phinew
print('Part B: (phi1) excess %.2e, (phi2) defect %.2e, (2.1) excess %.3f / %.3f (must be <=0), d_t phi_N0-2|b| min %.3e (discretisation error of min in time), max |phi_N_x| N/k0 = %.2f'%tuple(worst[k] for k in ('p1','p2','p21a','p21b','dt0','der')))
