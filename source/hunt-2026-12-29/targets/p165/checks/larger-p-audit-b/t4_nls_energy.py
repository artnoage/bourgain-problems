# Numerical test (floating point) of (2.4), (2.7), (2.8), the derivative of X_N and the conclusion of Prop. 1 for actual solutions of NLS.
import numpy as np, sys
def run(p,seed,amp,pert,T=0.4,dt=1e-4,every=40):
    rng=np.random.default_rng(seed)
    Lb=64.0; n=4096; x=np.linspace(-Lb,Lb,n,endpoint=False); dx=x[1]-x[0]; k=2*np.pi*np.fft.fftfreq(n,d=dx)
    F=lambda z: np.abs(z)**(p-1)*z
    def data(c):
        h=np.fft.fft(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(1+k**2)*np.exp(-(k/20)**4); f=np.fft.ifft(h); return c*f/np.sqrt(np.mean(np.abs(f)**2))
    u1=data(amp); u2=u1+data(pert)
    # 4th order splitting (Yoshida)
    c1=1/(2-2**(1/3)); c0=1-2*c1
    ph=lambda s: np.exp(-1j*k**2*s)
    E=[ph(c1*dt/2),ph((c1+c0)*dt/2),ph((c1+c0)*dt/2),ph(c1*dt/2)]
    def step(u):
        for e,c in zip(E,[c1,c0,c1,None]):
            u=np.fft.ifft(e*np.fft.fft(u))
            if c is not None: u=u*np.exp(-1j*np.abs(u)**(p-1)*c*dt)
        return u
    sm=lambda t: np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0)
    def rho(z):
        s=np.clip((np.abs(z)-1)*8,0,1); return sm(1-s)/(sm(1-s)+sm(s))
    g=min(1,p-1); k0=g/100; N0=2; R=16; Ns=[2,4,8,16]; D1=N0; Lam=np.log(R); de=g/1000
    ft=np.fft.fft; ift=np.fft.ifft
    Pl=lambda N,f: ift(rho(k/N)*ft(f)); Q=lambda N,f: Pl(N,f) if N==N0 else ift((rho(k/N)-rho(2*k/N))*ft(f))
    D=lambda f: ift(1j*k*ft(f)); I=lambda f: np.sum(f)*dx
    sig=(1+x**2/R**2)**-5.
    th,wt=np.polynomial.legendre.leggauss(40); th=(th+1)/2; wt=wt/2
    def ab(u1,u2):
        # split at the point of the segment that is closest to 0 and grade the nodes there (|z|^{p-1} is only Hoelder at 0)
        w=u1-u2; ts=np.clip(np.where(np.abs(w)>1e-14,-np.real(u2*np.conj(w))/np.maximum(np.abs(w)**2,1e-28),0),0,1)
        a=0; b=0; q=8
        for end in (0.,1.):
            ell=np.abs(end-ts); sg=np.sign(end-ts)
            t=ts[None]+sg[None]*ell[None]*(th[:,None]**q); jac=ell[None]*q*th[:,None]**(q-1)*wt[:,None]
            z=u2[None]+t*w[None]; mm=np.abs(z); mm1=np.maximum(mm,1e-300)
            a=a+(jac*(p+1)/2*mm1**(p-1)).sum(0); b=b+(jac*(p-1)/2*mm1**(p-1)*(z/mm1)**2).sum(0)
        return a,b
    m=int(round(D1/dx))
    def winmax(f): return np.lib.stride_tricks.sliding_window_view(np.pad(f,m),2*m+1).max(axis=1)
    Ker={N:k0*np.log1p(np.abs(x[:,None]-x[None,:])/N) for N in Ns}
    def supc(f,N): return (f[None,:]-Ker[N]).max(axis=1)
    psi=lambda s: np.where(np.abs(s)<1,np.exp(-1/np.maximum(1-s*s,1e-12)),0.)
    def moll(f,N):
        mm=int(round(N/dx)); s=np.arange(-mm,mm+1)*dx/N; q=psi(s); q/=q.sum(); return np.convolve(np.pad(f,mm,mode='edge'),q,mode='valid')
    phi=np.zeros(n); Gs=[np.zeros(n),np.zeros(n)]
    steps=int(round(T/dt)); w00=I(sig*np.abs(u1-u2)**2); out=dict(id4=0,id7=0,idX=0,ratio8=-9,coup={},C8=-9,sup=0,X=0,eq=0,C10=-9)
    hist=[u1,u1,u1]; prev=(u1,u2)
    KN=lambda f: ift(np.where(np.abs(k)>1e-9,-1/np.maximum(k**2,1e-12),0)*ft(f))
    j=0
    while j<=steps:
        nxt=(step(u1),step(u2)); 
        if j>0 and j%every==0:
            w=u1-u2; a,b=ab(u1,u2)
            assert np.max(np.abs(F(u1)-F(u2)-a*w-b*np.conj(w)))<1e-3*(1+np.max(np.abs(F(u1)-F(u2))))
            out['eq']=max(out['eq'],np.max(np.abs(F(u1)-F(u2)-a*w-b*np.conj(w)))/np.max(np.abs(F(u1)-F(u2))))
            wm=prev[0]-prev[1]; wp=nxt[0]-nxt[1]; dtP=(winmax(np.where(np.abs(x)<=R**2,2*np.abs(b),0)))
            s2={}; 
            for N in Ns:
                pN=moll(supc(phi,N),N); om=sig*np.exp(-pN); wN=Q(N,w); wm_=Q(N,wm); wp_=Q(N,wp); wt_=(wp_-wm_)/(2*dt)
                f=Q(N,a*w+b*np.conj(w)); gN=f-a*wN-b*np.conj(wN)
                r4=1j*wt_+D(D(wN))-f; out['id4']=max(out['id4'],np.sqrt(I(om*np.abs(r4)**2)/I(om*np.abs(f)**2)))
                lhs=(I(om*np.abs(wp_)**2)-I(om*np.abs(wm_)**2))/(2*dt)
                t2=2*I(np.real(D(om))*np.imag(np.conj(wN)*D(wN))); t3=2*np.imag(I(om*b*np.conj(wN)**2)); t4=2*np.imag(I(om*np.conj(wN)*gN))
                out['id7']=max(out['id7'],abs(lhs-t2-t3-t4)/(abs(lhs)+abs(t2)+abs(t3)+abs(t4)))
                s2[N]=I(om*np.abs(wN)**2)
                if N==N0:
                    gain=I(moll(dtP,N)*om*np.abs(wN)**2)       # lower bound for int d_t phi om |w|^2
                    out['ratio8']=max(out['ratio8'],t3/gain); out['C8']=max(out['C8'],abs(t2)/s2[N])
                else:
                    out['C8']=max(out['C8'],abs(t2)/s2[N])
                    W=KN(np.conj(wN)); Wm=KN(np.conj(wm_)); Wp=KN(np.conj(wp_)); bs=Pl(6,b); be=om*bs   # b_sharp: a smooth version of b, frozen in time
                    dX=(I(be*np.conj(wp_)*Wp)-I(be*np.conj(wm_)*Wm))/(2*dt)
                    RN=-1j*I((2*D(be)*D(W)+D(D(be))*W)*np.conj(wN))+1j*I(be*np.conj(f)*W)+1j*I(be*np.conj(wN)*KN(np.conj(f))); main=-2j*I(be*np.conj(wN)**2)
                    out['idX']=max(out['idX'],abs(dX-main-RN)/(abs(dX)+abs(main)+abs(RN)))
                    out['X']=max(out['X'],abs(I(be*np.conj(wN)*W))/s2[N]*N**2/(np.max(np.abs(bs))+1e-9))
            out['sup']=max(out['sup'],I(sig*np.abs(Pl(R,w))**2))
        if j%every==0 and j<steps:
            _,b=ab(u1,u2); inc=winmax(np.where(np.abs(x)<=R**2,2*np.abs(b),0))*dt*every
            phi=supc(phi+inc,N0)
            for i,u in enumerate((u1,u2)): Gs[i]=supc(Gs[i]+4*p*dt*every*winmax(np.where(np.abs(x)<=R**2,np.abs(u)**(p-1),0)),N0)
        prev=(u1,u2); u1,u2=nxt; j+=1
    G1,G2=Gs[0].max(),Gs[1].max()
    bound=Lam**3*np.exp(0.5*G1+0.5*G2)*(w00+R**(-g+7*de))
    print('p=%.2f amp=%.1f: identity errors (2.4) %.1e, (2.7) %.1e, X_N %.1e, a w+b wbar %.1e; term3/gain at N0 (<=1): %.3f; |second term|/s_N^2 max %.3f; |X_N|N^2/(|b| s_N^2) max %.2f; sup phi=%.2f <= (G1+G2)/2=%.2f; sup_t |P_R w|^2/|w(0)|^2=%.2f, /bound=%.1e'%(p,amp,out['id4'],out['id7'],out['idX'],out['eq'],out['ratio8'],out['C8'],out['X'],phi.max(),0.5*(G1+G2),out['sup']/w00,out['sup']/bound))
    assert phi.max()<=0.5*(G1+G2)+1e-9 and out['ratio8']<=1+1e-9
cases=[(5.5,1,1.2,0.05),(6.0,2,1.2,0.3),(3.0,3,1.6,0.2),(1.5,4,3.0,0.5),(1.2,5,3.0,1.0),(7.0,6,1.15,0.05),(6.0,7,0.6,0.3),(1.2,8,1.0,0.5)]
if len(sys.argv)>1: cases=[cases[int(q)] for q in sys.argv[1].split(',')]
for c in cases: run(*c)
