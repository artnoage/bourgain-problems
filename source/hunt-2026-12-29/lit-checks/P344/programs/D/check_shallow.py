"""Test of the local square estimate (36) of Section 3.4 in d=1, r=1, fixed time (evidence, not a proof).
 U = sum f_i, disjoint dyadic frequency intervals of length s_i >= 1; W_i slowly varying at scale 1/s_i;
 E = {|x|<=1/2, W_U<=u};   ratio = int_E |U|^2 / ( u^((a-q)/a) (int w G_U)^(1/a) ),  G_U = sum mu_i^(1-q)|f_i|^(2a)/W_i^(a-q).
 For given data the ratio is increased by a fixed-point iteration on the coefficients (f_i = band-limited, sampled).
 The claim is a bound that does not depend on the number of widths."""
import numpy as np
rng=np.random.default_rng(1)
L=16; n=2**13; dx=L/n; x=(np.arange(n)-n//2)*dx; xi=np.fft.fftfreq(n,dx)
w=(1+np.abs(x))**-6.0; w/=w.sum()*dx
def bump(t): 
    y=np.clip(1-np.abs(t)/0.4,0,None); return np.where(y>0,1.0,0.0)*np.minimum(1,4*y)
def family(J,mult):
    caps=[]
    for j in range(J+1):
        s=2.0**j; base=2.0**(j+2)          # intervals of length s inside [4s,8s)
        k=rng.choice(4,size=min(mult,4),replace=False)
        for kk in k: caps.append((base+(kk+.5)*s,s))
    return caps
def weight(s,B,kind):
    if kind==0: x0=rng.uniform(-1,1); return (1+s*np.abs(x-x0))**B*rng.lognormal(0,2)
    if kind==1: x0=rng.uniform(-1,1); return (1+s*np.abs(x-x0))**-B*rng.lognormal(0,2)
    # rough: random walk of the logarithm with steps of size 1 at scale 1/s
    m=int(L*s)+2; v=np.cumsum(rng.choice([-1,1],size=m)*1.0); v=np.interp((x+L/2)*s,np.arange(m),v); v-=v[n//2]; return np.exp(np.clip(v,-B*np.log1p(s*np.abs(x)),B*np.log1p(s*np.abs(x))))
def run(J,mult,a,q,B=3,its=60):
    caps=family(J,mult); mu=rng.dirichlet(np.full(len(caps),0.5))*.999+1e-3/len(caps)
    W=[weight(s,B,rng.integers(3))*m for (c,s),m in zip(caps,mu)]; WU=sum(W)
    inside=np.abs(x)<=.5; u=np.quantile(WU[inside],rng.choice([.05,.3,1.0])); E=inside&(WU<=u)
    mult_=[bump((xi-c)/s) for c,s in caps]
    f=[np.fft.ifft(m*np.fft.fft((rng.normal(size=n)+1j*rng.normal(size=n))*w)) for m in mult_]
    best=0
    for it in range(its):
        U=sum(f); num=np.sum(np.abs(U[E])**2)*dx
        G=sum(m**(1-q)*np.abs(g)**(2*a)/v**(a-q) for m,g,v in zip(mu,f,W)); den=u**((a-q)/a)*(np.sum(w*G)*dx)**(1/a)
        best=max(best,num/den)
        g0=np.where(E,U,0)                  # ascent: f_i <- projection of  1_E U * (local optimal profile)
        new=[]
        for m,fi,v,mm in zip(mu,f,W,mult_):
            d=m**(1-q)*w/v**(a-q)+1e-12     # weight of |f_i|^(2a)
            h=np.fft.ifft(mm*np.fft.fft(g0)); amp=(np.abs(h)/d)**(1/(2*a-1)); h=np.where(np.abs(h)>0,h/np.abs(h)*amp,0)
            new.append(np.fft.ifft(mm*np.fft.fft(h)))
        nrm=max(np.max(np.abs(h)) for h in new); f=[h/nrm for h in new]
    return best
for a,q in ((1.5,1.5),(1.5,1.2),(1.8,1.1)):
    print('a=%.1f q=%.1f'%(a,q),'  '.join('widths=%d: max ratio %.2f'%(J+1,max(run(J,3,a,q) for _ in range(60))) for J in (0,1,2,4,6)),flush=True)
