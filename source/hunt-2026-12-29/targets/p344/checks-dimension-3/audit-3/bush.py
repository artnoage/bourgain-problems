# floating point illustration (no proof): bush of all N^2 caps through the origin,
# f_c = e(c.x'+|c|^2 t) phi((x'+2ct)/N) phi(t/N^2), phi Gaussian; |F| is a product of two one-dimensional sums
import numpy as np
def onedim(N,p,ts):
    c=np.arange(N)/N
    out=[]
    for t in ts:
        X=2*t+6*N; dx=0.2 if t<4*N else 0.35
        x=np.arange(-X,4*N,dx)
        F=np.zeros(len(x),complex)
        for cj in c:
            F+=np.exp(2j*np.pi*(cj*x+cj*cj*t))*np.exp(-np.pi*((x+2*cj*t)/N)**2)
        out.append((np.abs(F)**p).sum()*dx)
    return np.array(out)
for p in (2.5,3.5):
    prev=None
    for N in (8,16,32,64):
        ts=np.concatenate([np.arange(0,2,0.05),np.exp(np.linspace(np.log(2),np.log(2.2*N*N),140))])
        v=onedim(N,p,ts)**2*np.exp(-np.pi*p*(ts/N**2)**2)
        I=2*np.trapezoid(v,ts) if hasattr(np,'trapezoid') else 2*np.trapz(v,ts)
        inner=ts<=N; J=2*(np.trapezoid(v[inner],ts[inner]) if hasattr(np,'trapezoid') else np.trapz(v[inner],ts[inner]))
        mE=N**(p-2)*N**2*(N**2/2)*(N**2/np.sqrt(2))
        q=I/mE; print(p,N,'ratio %.4f'%q,'inner part |t|<=N %.4f'%(J/mE),'' if prev is None else 'log2 of the quotient %.3f'%np.log2(q/prev)); prev=q
    print('   predicted exponent -min(p-2,4-p) =',-min(p-2,4-p))
