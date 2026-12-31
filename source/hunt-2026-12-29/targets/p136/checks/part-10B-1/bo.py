# Benjamin-Ono with a local Hamiltonian perturbation, x in R/2piZ:
# u_t = H u_xx - (u^2)_x + eps d/dx f(x,u).  Actions gamma_n from the Lax operator L_u = D - Pi(u .) on the Hardy space:
# lambda_n = n - sum_{k>n} gamma_k, gamma_n = lambda_n - lambda_{n-1} - 1.
import numpy as np, sys
N=128; x=2*np.pi*np.arange(N)/N; k=np.arange(N//2+1); KM=42
mask=(k<=KM)&(k>0)
def f(u): return np.cos(x)*(1+u/2)+0.5*np.sin(2*x+1)*u**2+0.3*np.sin(u)
def Fdens(u): return np.cos(x)*(u+u**2/4)+np.sin(2*x+1)*u**3/6+0.3*(1-np.cos(u))
def actions(uh,M=60,nmax=20):
    # uh: (..,N/2+1) Fourier coefficients (normalised)
    out=[]
    for c in np.atleast_2d(uh):
        full=np.zeros(2*M+1,complex)
        full[M]=0
        kk=min(M,len(c)-1)
        full[M+1:M+1+kk]=c[1:kk+1]; full[M-kk:M]=np.conj(c[1:kk+1])[::-1]
        i=np.arange(M+1); A=np.diag(i.astype(complex))
        # <Pi(u e_m)|e_n> = uhat(n-m)
        D=i[:,None]-i[None,:]
        A=A-full[D+M]*(np.abs(D)<=M)
        lam=np.linalg.eigvalsh(A)
        g=lam[1:]-lam[:-1]-1
        out.append(np.concatenate([[lam[0]],g[:nmax]]))
    return np.array(out)
def rhs(uh,eps):
    u=np.fft.irfft(uh*N,n=N,axis=-1)
    w=-u*u+eps*f(u)
    return 1j*k*mask*np.fft.rfft(w,axis=-1)/N
def energy(uh,eps):
    u=np.fft.irfft(uh*N,n=N,axis=-1)
    q=np.sum(k*np.abs(uh)**2,axis=-1)   # 1/2 * mean (|D|^{1/2}u)^2 = sum_{k>0} k|uh|^2
    return q-np.mean(u**3,axis=-1)/3+eps*np.mean(Fdens(u),axis=-1)
def run(uh0,eps,T,dt,nout=200):
    lin=1j*k*np.abs(k)
    E=np.exp(lin*dt/2); E2=E*E
    uh=uh0.copy(); steps=int(round(T/dt)); every=max(1,steps//nout)
    I0=actions(uh); mx=np.zeros((nout+5,)+I0.shape); ts=[]; j=0; e0=energy(uh,eps); de=0; Hmax=0
    for s in range(1,steps+1):
        a=dt*rhs(uh,eps)
        b=dt*rhs(E*(uh+a/2),eps)
        c=dt*rhs(E*uh+b/2,eps)
        d=dt*rhs(E2*uh+E*c,eps)
        uh=E2*uh+(E2*a+2*E*(b+c)+d)/6
        if s%every==0 or s==steps:
            if j<len(mx): mx[j]=actions(uh)-I0; ts.append(s*dt); j+=1
            de=max(de,np.max(np.abs(energy(uh,eps)-e0)))
            Hmax=max(Hmax,np.max(np.sqrt(np.sum(k**6*np.abs(uh)**2,axis=-1)*2)))
    return np.array(ts),mx[:j],I0,de,Hmax
def data(m,seed,target=-0.5):
    # random smooth data scaled so that lambda_0=-1/2, i.e. sum gamma = 1/2, omega_1 = 1-2 sum gamma = 0
    rng=np.random.default_rng(seed); out=[]
    for _ in range(m):
        c=np.zeros(N//2+1,complex); n=np.arange(1,13)
        c[1:13]=(rng.normal(size=12)+1j*rng.normal(size=12))*np.exp(-0.7*n)*n**0.5
        lo,hi=0.,20.
        for _ in range(60):
            mid=(lo+hi)/2
            if actions(mid*c)[0,0]>target: lo=mid
            else: hi=mid
        out.append(lo*c)
    return np.array(out)
if __name__=='__main__':
    m=16; uh0=data(m,int(sys.argv[1]) if len(sys.argv)>1 else 1)
    I0=actions(uh0); print('lambda_0',I0[:3,0],' gamma',np.round(I0[0,1:8],4))
    n=np.arange(1,13)
    for eps,dt in [(0.08,2e-3),(0.04,2e-3),(0.02,2e-3),(0.01,2e-3),(0.005,2e-3)]:
        ts,dI,I0,de,Hm=run(uh0,eps,2/eps,dt)
        w=np.sum(n*np.abs(dI[:,:,1:13]),axis=-1)
        print('eps',eps,'max change sum n|dI_n|: all data %.4f, median over data %.4f'%(w.max(),np.median(w.max(axis=0))),' energy error %.1e'%de,' max H3 norm %.2f'%Hm,flush=True)
