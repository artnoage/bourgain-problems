"""Small random box (7 sites, W=4): numerical frequencies versus (1.8), and the effective potential of (6.2)."""
import numpy as np
rng=np.random.default_rng(11)
n=7; W=4.0
while True:
    V=rng.uniform(0,W,n); H=np.diag(V)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    E,U=np.linalg.eigh(H)
    if np.min(np.diff(E))>0.25: break
b=rng.uniform(1,2,n)
z=np.sqrt(rng.uniform(0.2,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
def evolve(V,q0,T,h):
    # 4th order splitting (Yoshida) with exact linear and nonlinear flows
    H=np.diag(V)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); E,U=np.linalg.eigh(H)
    w1=1/(2-2**(1/3)); w0=-2**(1/3)*w1
    L={w:(U*np.exp(-1j*E*w*h/1))@U.T for w in (w1,w0)}
    half={w:(U*np.exp(-1j*E*w*h/2))@U.T for w in (w1,w0)}
    q=q0.astype(complex); M=int(round(T/h)); out=np.empty((M+1,n),complex); out[0]=q
    for k in range(M):
        for w in (w1,w0,w1):
            q=half[w]@q; q=q*np.exp(-1j*b*np.abs(q)**2*w*h); q=half[w]@q
        out[k+1]=q
    return out
def freq(sig,h,guess):
    M=len(sig); t=np.arange(M)*h; win=np.hanning(M)**2
    f=lambda w: abs(np.sum(win*sig*np.exp(1j*w*t)))
    lo,hi=guess-6*np.pi/(M*h),guess+6*np.pi/(M*h)
    g=np.linspace(lo,hi,121); v=[f(x) for x in g]; k=int(np.argmax(v)); a,c=g[max(k-1,0)],g[min(k+1,120)]
    ph=(5**.5-1)/2
    for _ in range(60):
        x1=c-ph*(c-a); x2=a+ph*(c-a)
        if f(x1)>f(x2): c=x2
        else: a=x1
    return (a+c)/2
def measured(V,q0,E,U,T=4000,h=0.02):
    q=evolve(V,q0,T,h); u=q@U
    B=2*np.einsum('x,xi,xj->ij',b,U**2,U**2); B-=np.diag(np.diag(B))/2
    pred=E+B@np.abs(q0@U)**2
    return np.array([freq(u[:,j],h,pred[j]) for j in range(n)]),pred,B
print('gap',np.min(np.diff(E)))
old=None
for eps in (4e-2,2e-2,1e-2,5e-3):
    q0=np.sqrt(eps)*z
    om,pred,B=measured(V,q0,E,U)
    err=np.abs(om-pred).max(); print(f'eps={eps:.0e}: max|omega-E|={np.abs(om-E).max():.3e}  max|omega-E-B I|={err:.3e}', '' if old is None else f' ratio {old/err:.2f} (4 = second order)'); old=err
# effective potential: change the action of one eigenfunction and the potential such that g is constant
eps=5e-3; q0=np.sqrt(eps)*z; u0=q0@U; om0,_,_=measured(V,q0,E,U)
G=np.einsum('x,xj->j',b,U**4)
for j in (2,4):
    xi=np.abs(u0)**2; d=0.3*xi[j]; xi2=xi.copy(); xi2[j]+=d
    u1=np.sqrt(xi2)*np.exp(1j*np.angle(u0)); h=-2*b*(U[:,j]**2)*d
    om1,_,_=measured(V+h,U@u1,E,U)
    dv=-G[j]*d
    exp=np.zeros(n); exp[j]=dv
    # without the change of the potential
    om2,_,_=measured(V,U@u1,E,U)
    print(f'j={j}: dv_j={dv:.3e};  (d omega)/dv_j at fixed g:',np.round((om1-om0)/dv,3)); print(f'       (d omega)/dv_j at fixed V:',np.round((om2-om0)/dv,3))
