# General even base potential v0 = sum_j 2 c_j cos(2 pi j x): level curve of L(e), kernel matrix, determinant sign
import numpy as np
def pot(c,z): return sum(2*a*np.cos(2*np.pi*j*z) for j,a in c.items())
def w_dw(c,e,om,nit,Nx=512):
    x=np.arange(Nx)/Nx; e=np.atleast_1d(e)[:,None]
    m=e-pot(c,x-nit*om)[None,:]; dm=np.ones_like(m)
    for j in range(nit-1,-1,-1):
        T=e-pot(c,x-j*om)[None,:]; dm=1+dm/m**2; m=T-1/m
    return np.log(np.abs(m)).mean(1),(dm/m).mean(1)
def curve(c,om,level,N,nit,sub=None,full=False):
    # points e(phi), phi midpoints; upper half (0,pi) if not full, else whole circle (0,2pi)
    M=2*N if full else N
    phi=(np.arange(M)+0.5)*np.pi/N
    vmax=sum(2*abs(a) for a in c.values()); hi=vmax+3*np.exp(level)+3
    es=np.linspace(0,hi,600)+1e-9j; L=w_dw(c,es,om,nit)[0]
    i=np.where(L<level)[0].max(); a,b=es[i].real,es[i+1].real
    for _ in range(50):
        m=(a+b)/2
        if w_dw(c,np.array([m+0j]),om,nit)[0][0]<level: a=m
        else: b=m
    e=(a+b)/2+0j
    if sub is None: sub=max(1,int(np.ceil(1200/N)))
    f=lambda e: 1j/w_dw(c,np.array([e]),om,nit)[1][0]
    def rk(e,d):
        k1=f(e);k2=f(e+d*k1/2);k3=f(e+d*k2/2);k4=f(e+d*k3); return e+d*(k1+2*k2+2*k3+k4)/6
    pts=[]; st=sub//2+1
    for _ in range(st): e=rk(e,phi[0]/st)
    for n in range(M):
        if n>0:
            for _ in range(sub): e=rk(e,np.pi/N/sub)
        L,dw=w_dw(c,np.array([e]),om,nit); e=e-(L[0]-level)/dw[0]; pts.append(e)
    return np.array(pts)
def Tmat(c,om,y,h,e,K,Nx=768,nit=40):
    x=np.arange(Nx)/Nx; z=x+1j*y; ks=np.arange(1,K+1); rows=[]
    V=[pot(c,z+j*om) for j in range(-nit,nit+1)]
    for ce in np.array_split(e,max(1,len(e)//80)):
        E=ce[:,None]; mp=E-V[2*nit][None,:]; mm=E-V[0][None,:]
        for j in range(nit-1,0,-1):
            mp=E-V[nit+j][None,:]-1/mp; mm=E-V[nit-j][None,:]-1/mm
        G=1/(E-V[nit][None,:]-1/mp-1/mm); g=np.fft.fft(G,axis=1)/Nx
        rows.append(g[:,1:K+1]*np.exp(2*np.pi*ks*(y-h))[None,:]-g[:,Nx-ks]*np.exp(-2*np.pi*ks*(y+h))[None,:])
    return np.concatenate(rows)
def polybasis(e,K):
    N=len(e); s=np.abs(e).max(); Q=np.zeros((N,K),complex); q=np.ones(N,complex); Q[:,0]=q
    ip=lambda a,b: (np.conj(a)*b).real.sum()/N
    for k in range(1,K):
        q=e/s*Q[:,k-1]
        for _ in range(2):
            for j in range(k): q=q-ip(Q[:,j],q)*Q[:,j]
        Q[:,k]=q/np.sqrt(ip(q,q))
    return Q
def st(f): return np.concatenate([f.real,f.imag])/np.sqrt(len(f))
def test(c,lam,om,h,dy,K,Nx=768,odd=False):
    level=np.log(lam)+2*np.pi*h; nit=int(40/level)+30
    e=curve(c,om,level,2*K,nit)
    M=Tmat(c,om,h+dy,h,e,K,Nx,40); M2=Tmat(c,om,h+0.7*dy,h,e,3,Nx,60); err=np.abs(M[:,:3]-M2).max()
    Q=polybasis(e,K); A=np.concatenate([M.real,M.imag])/np.sqrt(len(e)); QQ=np.concatenate([Q.real,Q.imag])/np.sqrt(len(e)); B=QQ.T@A
    out=[]
    ks=np.arange(1,K+1)
    sets=[np.where(ks%2==1)[0],np.where(ks%2==0)[0]] if odd else [np.arange(K)]
    for idx in sets:
        sv=np.linalg.svd(A[:,idx],compute_uv=False)*lam; s1=np.linalg.slogdet(B[np.ix_(idx,idx)])[0]*(-1)**len(idx)
        out.append((sv[-2:],s1))
    return e,err,out
