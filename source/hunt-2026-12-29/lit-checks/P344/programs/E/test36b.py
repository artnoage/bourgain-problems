"""(36) in dimension one with the kernel and the parameter ranges of test T5 (tests.py), but with hill climbing.
n different widths 1,2,...,2^(n-1); a in [1.1,1.9], q in [1.02,a] are free.  Floating point, evidence only.
usage: python3 test36b.py n seconds [single]
With "single" there is only ONE cap, of width 2^(n-1): this shows how much comes from the kernel alone."""
import numpy as np, sys, time
n=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(100+n)
single=len(sys.argv)>3; top=n-1
if single: n=1
x=np.linspace(-6,6,2**15,endpoint=False); dx=x[1]-x[0]
w=(1+np.abs(x))**(-6.); w/=w.sum()*dx
I=np.where(np.abs(x)<=1)[0]
def ratio(P):
    A,om,mu,p,p2,e,ph,aq=P
    a=1.1+.8/(1+np.exp(-aq[0])); q=1.02+(a-1.02)/(1+np.exp(-aq[1]))
    m=np.exp(mu-np.logaddexp.reduce(mu))
    U=np.zeros(len(I),complex); W=np.zeros(len(I)); g=0.
    for j in range(n):
        s=2.**(top if single else j)
        env=np.exp(A[j]-np.pi*(s*(x-p[j])/3)**2)
        Wj=np.exp(om[j])*(1+s*np.abs(x-p2[j]))**(2*np.tanh(e[j]))
        U+=env[I]*np.exp(2j*np.pi*(1.5*s*x[I]+ph[j])); W+=Wj[I]
        g+=m[j]**(1-q)*(w*env**(2*a)/Wj**(a-q)).sum()*dx
    o=np.argsort(W)
    return (np.cumsum(np.abs(U[o])**2)*dx/2/(W[o]**((a-q)/a)*g**(1/a))).max(),a,q
def rand():
    s=rng.uniform(0,3,3)
    return [s[0]*rng.normal(0,1,n),s[1]*rng.normal(0,1,n),s[2]*rng.normal(0,1,n),rng.uniform(-1,1,n),
            rng.uniform(-1.5,1.5,n),rng.normal(0,1.5,n),rng.random(n),rng.normal(0,1.5,2)]
t0=time.time(); best=(0,0,0); ev=0; runs=0
while time.time()-t0<T:
    runs+=1
    c=[rand() for _ in range(60)]; v=[ratio(P) for P in c]; ev+=60
    k=int(np.argmax([z[0] for z in v])); P,r=c[k],v[k]; st=.6; bad=0
    while bad<250 and time.time()-t0<T:
        j=int(rng.integers(8)); N=[z.copy() for z in P]; i=int(rng.integers(len(N[j])))
        N[j][i]+=st*rng.standard_normal()*(.3 if j==6 else 1.); z=ratio(N); ev+=1
        if z[0]>r[0]*(1+1e-4): P,r=N,z; bad=0
        else:
            bad+=1
            if bad%60==0: st=max(st*.6,.02)
    if r[0]>best[0]: best=r
print(('single cap of width 2^%d' if single else 'widths 1..2^%d')%top+'  max %.3f  at a=%.3f q=%.3f  (%d starts, %d evaluations)'%(best[0],best[1],best[2],runs,ev),flush=True)
