# Sanity check for Section 11 (not part of the proof).
# d=2 torus, scalar a in {lam,1}. Field with range of dependence 1 that is a function of i.i.d. variables in a
# strongly nonlinear way (local maxima of i.i.d. uniform variables, 5-point neighbourhood => range 2):
# a = lam at local maxima and their neighbours in one direction, 1 elsewhere.
# We look at L^{3d/2} * std of an entry of Z_k(x,x) = <s_x, W_k s_x>, s_x = P_{L^2/8} delta_x e_1 (claim of Step 5:
# std <= C_eta L^{-3d/2+eta}), and at the corridor error (a) of Step 1: average over tau of |Y - Y_tau| * L^d * sqrt(r).
import numpy as np, sys
rng=np.random.default_rng(7)
lam=0.1
def setup(n,L):
    k=2*np.pi*np.fft.fftfreq(n)
    k1,k2=np.meshgrid(k,k,indexing='ij')
    xi=np.stack([np.exp(1j*k1)-1,np.exp(1j*k2)-1])
    mu=(abs(xi)**2).sum(0)
    mu0=mu.copy(); mu0[0,0]=1
    tau=1-np.exp(-L*L*mu)
    fac=tau/mu0; fac[0,0]=0
    heat=np.exp(-L*L/8*mu)
    return xi,fac,heat
def T(g,xi,fac):
    gh=np.fft.fft2(g,axes=(1,2))
    c=(np.conj(xi)*gh).sum(0)*fac
    return np.fft.ifft2(xi*c,axes=(1,2)).real
def field(n):
    U=rng.random((n,n))
    nb=np.maximum.reduce([np.roll(U,1,0),np.roll(U,-1,0),np.roll(U,1,1),np.roll(U,-1,1)])
    M=U>nb
    M=M|np.roll(M,1,0)
    return np.where(M,lam,1.0)
def Dform(b,s,xi,fac,tol=1e-9):
    # D s = b R s, R=(I-T b)^{-1}; Y=<s,bRs>. Fixed point u = s + T b u  (contraction 1-lam) accelerated by CG on symmetrised form
    # b^{1/2} variables: v = b^{1/2}u, (I - b^{1/2} T b^{1/2}) v = b^{1/2} s
    h=np.sqrt(b)
    f=h*s; v=f.copy()
    A=lambda v: v-h*T(h*v,xi,fac)
    r=f-A(v); p=r.copy(); rs=(r*r).sum()
    f2=(f*f).sum()
    while rs>tol**2*f2:
        Ap=A(p); al=rs/(p*Ap).sum(); v+=al*p; r-=al*Ap; rn=(r*r).sum(); p=r+rn/rs*p; rs=rn
    return (f*v).sum()
for L,N in [(4,300),(8,300),(16,200)]:
    n=16*L
    xi,fac,heat=setup(n,L)
    s=np.zeros((2,n,n)); s[0]=np.fft.ifft2(heat).real
    r=int(np.ceil(np.sqrt(L))); r=max(r,4); rho=1
    Y=[];cor=[]
    for m in range(N):
        b=1-field(n)
        y=Dform(b,s,xi,fac); Y.append(y)
        if m<20:
            e=0
            for t1 in range(r):
                for t2 in range(r):
                    i=(np.arange(n)-t1)%r; j=(np.arange(n)-t2)%r
                    K=(i<=rho)[:,None]|(j<=rho)[None,:]
                    e+=abs(y-Dform(np.where(K,0,b),s,xi,fac))
            cor.append(e/r**2)
    Y=np.array(Y)
    sd=Y.std(ddof=1)
    print('L',L,'n',n,'mean*L^2 %.4f'%(Y.mean()*L**2),'L^3*std %.4f +- %.4f'%(sd*L**3,sd*L**3/np.sqrt(2*N)),'corridor err*L^2 %.4f'%(np.mean(cor)*L**2),flush=True)
print('finished')
