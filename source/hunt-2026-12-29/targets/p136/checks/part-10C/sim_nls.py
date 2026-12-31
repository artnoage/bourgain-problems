"""Test (not a proof) of Theorem 24: i u_t = -u_xx + 2|u|^2 u + eps*V(x) u on the circle of length 1.
Largest change of the actions up to the time T0/eps, over a family of initial values which crosses the
resonance omega_0 = omega_{-1} (the Fourier mode exp(2 pi i x) belongs to n = -1).  Actions: I_n = (2/pi) int_{G_n} arccosh(|Delta|/2) dlambda."""
import numpy as np, sys, time
NX=48
x=np.arange(NX)/NX
k=np.fft.fftfreq(NX,1.0/NX)
lin=(2*np.pi*k)**2

def eigs(u,K=24):
    """periodic and antiperiodic eigenvalues of L(u) in the pairs lambda_n^-, lambda_n^+"""
    c=np.fft.fft(u)/NX            # c[n] = n-th Fourier coefficient
    out={}
    for par in (0,1):
        ks=np.arange(-2*K+par,2*K+1,2)     # modes exp(i pi k x)
        m=len(ks); A=np.zeros((2*m,2*m),complex)
        A[:m,:m]=np.diag(-np.pi*ks); A[m:,m:]=np.diag(np.pi*ks)
        d=(ks[:,None]-ks[None,:])//2
        U=np.where(np.abs(d)<NX//2,c[d%NX],0)
        A[:m,m:]=U; A[m:,:m]=U.conj().T
        out[par]=np.linalg.eigvalsh(A)
    return out

def delta(u,lams,M=192):
    """trace of the monodromy matrix, fourth order Magnus"""
    c=np.fft.fft(u)/NX
    h=1.0/M; g=np.sqrt(3)/6
    t1=(np.arange(M)+0.5-g)*h; t2=(np.arange(M)+0.5+g)*h
    u1=np.exp(2j*np.pi*np.outer(t1,k))@c; u2=np.exp(2j*np.pi*np.outer(t2,k))@c
    # i f1' + u f2 = l f1 ; -i f2' + ubar f1 = l f2  => f' = [[-i l, i u],[-i ubar, i l]] f
    L=np.asarray(lams)
    Y=np.zeros((len(L),2,2),complex); Y[:,0,0]=1; Y[:,1,1]=1
    for j in range(M):
        a=np.zeros((len(L),2,2),complex); b=np.zeros_like(a)
        for A,v in ((a,u1[j]),(b,u2[j])):
            A[:,0,0]=-1j*L; A[:,1,1]=1j*L; A[:,0,1]=1j*v; A[:,1,0]=-1j*np.conj(v)
        O=h/2*(a+b)+np.sqrt(3)/12*h*h*(b@a-a@b)
        # exp of a traceless 2x2 matrix
        s=np.sqrt(-(O[:,0,0]*O[:,1,1]-O[:,0,1]*O[:,1,0])+0j)
        ch=np.cosh(s); sh=np.where(np.abs(s)>1e-12,np.sinh(s)/np.where(np.abs(s)>1e-12,s,1),1)
        E=sh[:,None,None]*O; E[:,0,0]+=ch; E[:,1,1]+=ch
        Y=E@Y
    return (Y[:,0,0]+Y[:,1,1]).real

def actions(u,ns=(-2,-1,0,1,2),q=16):
    ev=eigs(u); I=[]; ends=[]
    allev=np.sort(np.concatenate([ev[0],ev[1]]))
    # numbering: the pairs of the periodic eigenvalues belong to even n; count from the middle
    p=np.sort(ev[0]); mid=len(p)//2
    # pair index: use Delta: eigenvalues in one sorted list, pairs (2j,2j+1); find pair 0 by the counting for large |n|
    pairs=allev[:2*(len(allev)//2)]
    # the list may start with an incomplete pair; use the large positive end: lambda_n ~ pi n
    top=None
    res={}
    for n in range(12,-13,-1):
        if top is None:
            j=np.argmin(np.abs(allev-np.pi*n)); 
            # two eigenvalues nearest to pi n
            j0=np.argsort(np.abs(allev-np.pi*n))[:2]; hi=max(j0); lo=min(j0)
            top=hi
        res[n]=(allev[top-1],allev[top]); top-=2
    nodes=np.cos(np.pi*np.arange(1,q+1)/(q+1)); w=np.pi/(q+1)*np.sin(np.pi*np.arange(1,q+1)/(q+1))**2
    lam=[];gap=[]
    for n in ns:
        a,b=res[n]; c=(a+b)/2; r=(b-a)/2
        lam+=list(c+r*nodes); gap.append(r)
    D=delta(u,np.array(lam)).reshape(len(ns),q)
    for i,n in enumerate(ns):
        r=gap[i]
        f=np.arccosh(np.maximum(np.abs(D[i])/2,1.0))
        I.append(2/np.pi*r*np.sum(w*f/np.sqrt(1-nodes**2)))
    return np.array(I),res

def step_all(U,eps,V,dt,nst):
    e=np.exp(-1j*lin*dt); eh=np.exp(-1j*lin*dt/2)
    F=np.fft.fft(U,axis=1)*eh
    for s in range(nst):
        U=np.fft.ifft(F,axis=1)
        U*=np.exp(-1j*dt*(2*np.abs(U)**2+eps*V))
        F=np.fft.fft(U,axis=1)*(e if s<nst-1 else eh)
    return np.fft.ifft(F,axis=1)

if __name__=='__main__':
    # checks
    u=np.full(NX,1.3+0j); print('constant: I_0, |u|^2',actions(u)[0],1.69)
    u=2.0+3.0*np.exp(2j*np.pi*x)+0.5*np.exp(-4j*np.pi*x)
    I,_=actions(u,ns=tuple(range(-6,7))); print('sum I_n, int|u|^2',I.sum(),np.mean(np.abs(u)**2)); print(np.round(I,4))
    S=float(sys.argv[1]) if len(sys.argv)>1 else 30.0
    T0=2.0; V=8*np.cos(2*np.pi*x)
    bs=np.linspace(0.70*S,0.97*S,24)
    for eps in ([float(sys.argv[2])] if len(sys.argv)>2 else (0.08,0.04,0.02,0.01)):          # the outputs in this folder: python3 sim_nls.py 40, and python3 sim_nls.py 40 0 (without the perturbation, four initial values, up to the time 200)
        t0=time.time()
        if eps==0: bs=bs[::7]
        U=np.array([np.sqrt(S-b)+np.sqrt(b)*np.exp(2j*np.pi*x+0.7j) for b in bs])
        I0=np.array([actions(v)[0] for v in U]); mx=np.zeros(len(bs)); m2=np.zeros(len(bs))
        nout=40; dt=2.5e-4; nst=int(round((T0/eps if eps else 200)/nout/dt))
        for o in range(nout):
            U=step_all(U,eps,V,dt,nst)
            I=np.array([actions(v)[0] for v in U])
            mx=np.maximum(mx,np.abs(I-I0).max(axis=1))
        j=mx.argmax()
        print('eps',eps,'largest change',round(mx.max(),4),'at |u_1|^2 =',round(bs[j],3),' median',round(np.median(mx),4),*((' ratio to sqrt(eps)',round(mx.max()/np.sqrt(eps),3)) if eps else ('',)),' time',round(time.time()-t0,1),flush=True)
