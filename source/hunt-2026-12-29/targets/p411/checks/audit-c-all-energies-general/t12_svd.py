# Singular values of T: b -> sum_{k>=1} b_k g_k(e), from {sum |b_k|^2 e^{4 pi h k} < inf} to L^2(dO_h, harmonic measure), v0 = 2 lam cos.
# dO_h = {L(e) = log lam + 2 pi h}; points equidistributed for the harmonic measure (Newton for w(e) = log lam + 2 pi h + i phi).
import numpy as np, sys
def w_and_dw(lam,e,om,nit,Nx=512):
    x=np.arange(Nx)/Nx
    e=np.atleast_1d(e)[:,None]
    m=e-2*lam*np.cos(2*np.pi*(x-nit*om))[None,:]; dm=np.ones_like(m)
    for j in range(nit-1,-1,-1):
        T=e-2*lam*np.cos(2*np.pi*(x-j*om))[None,:]
        dm=1+dm/m**2; m=T-1/m
    return np.log(np.abs(m)).mean(1),(dm/m).mean(1)
def curve(lam,om,h,N,nit):
    # upper half: phi in (0,pi), midpoints
    phi=(np.arange(N)+0.5)*np.pi/N
    target=np.log(lam)+2*np.pi*h
    # start: real e with L(e)=target
    lo,hi=2*lam-0.0,2*lam*np.cosh(2*np.pi*h)+4
    # find lo with L<target
    es=np.linspace(0,hi,400)+1e-9j
    L=w_and_dw(lam,es,om,nit)[0]
    i=np.where(L<target)[0].max(); a,b=es[i].real,es[i+1].real
    for _ in range(60):
        c=(a+b)/2; Lc=w_and_dw(lam,np.array([c+0j]),om,nit)[0][0]
        if Lc<target: a=c
        else: b=c
    e=(a+b)/2+0j
    pts=[]; ders=[]
    # path: integrate de/dphi = i/w'(e), corrected on Re w only by Newton; use RK4 with substeps
    sub=max(1,int(np.ceil(1200/N)))
    dphi=np.pi/N/sub
    def f(e): return 1j/w_and_dw(lam,np.array([e]),om,nit)[1][0]
    cur=0.0
    grid=[]
    for n in range(N):
        steps=sub if n>0 else None
        if n==0:
            st=max(1,sub//2+1); d=phi[0]/st
            for _ in range(st):
                k1=f(e);k2=f(e+d*k1/2);k3=f(e+d*k2/2);k4=f(e+d*k3); e=e+d*(k1+2*k2+2*k3+k4)/6
        else:
            for _ in range(sub):
                k1=f(e);k2=f(e+dphi*k1/2);k3=f(e+dphi*k2/2);k4=f(e+dphi*k3); e=e+dphi*(k1+2*k2+2*k3+k4)/6
        # correct Re w
        L,dw=w_and_dw(lam,np.array([e]),om,nit); e=e-(L[0]-target)/dw[0]
        pts.append(e)
    return np.array(pts)
def G0(lam,e,y,om,nit,Nx):
    x=np.arange(Nx)/Nx; z=x+1j*y; e=np.atleast_1d(e)[:,None]
    def half(s):
        m=e-2*lam*np.cos(2*np.pi*(z-s*nit*om))[None,:]
        for j in range(nit-1,0,-1):
            m=e-2*lam*np.cos(2*np.pi*(z-s*j*om))[None,:]-1/m
        return 1/m
    return x,1/(e-2*lam*np.cos(2*np.pi*z)[None,:]-half(1)-half(-1))
def T_matrix(lam,om,h,N,K,nit=None,dy=0.012,Nx=1024):
    if nit is None: nit=int(40/(np.log(lam)+2*np.pi*h))+30
    e=curve(lam,om,h,N,nit)
    ks=np.arange(1,K+1); rows=[]
    for c in np.array_split(e,max(1,N//100)):
        x,G=G0(lam,c,h+dy,om,nit,Nx)
        rows.append(np.fft.fft(G,axis=1)[:,1:K+1]/Nx*np.exp(2*np.pi*ks*dy)[None,:])
    M=np.concatenate(rows)
    A=np.concatenate([M.real,M.imag])/np.sqrt(N)
    return e,A
if __name__=='__main__':
    lam=float(sys.argv[1]); h=float(sys.argv[2]); K=int(sys.argv[3])
    for oms in sys.argv[4:]:
        om=float(oms); N=2*K
        e,A=T_matrix(lam,om,h,N,K)
        ks=np.arange(1,K+1)
        out=[]
        for par in (1,0):
            idx=np.where(ks%2==par)[0]
            sv=[np.linalg.svd(A[:,idx[idx<k]],compute_uv=False)[-1]*lam for k in (10,20,30,40,60,80,100,120,150,200) if k<=K]
            out.append(' '.join(f'{s:.1e}' for s in sv))
        top=np.linalg.svd(A,compute_uv=False)[0]*lam
        print(f'lam={lam} h={h} om={om}: max e {e[0].real:.3f} | odd: {out[0]} | even: {out[1]} | lam*max {top:.2e}'); sys.stdout.flush()
