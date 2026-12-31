# d=1: size of  LHS/RHS = int |F|^{2a}/W^{a-q} / (sum mu_i)^q  for wave-packet examples, N caps of width 1/N, phase NOT quadratic.
# Only a sanity test (Riemann sums, Gaussian envelopes, few examples). The ratio must stay bounded when N grows.
import numpy as np, sys
rng=np.random.default_rng(11)
phi=lambda x:.5*x*x+.08*np.sin(2*x); dphi=lambda x:x+.16*np.cos(2*x)
def run(N,a,q,kind,weight,B=4.):
    s=1./N; idx=np.arange(N)
    if kind=='sparse': idx=np.unique((2**np.arange(0,np.log2(N)+1)).astype(int)-1)
    c=idx*s; n=len(c); X=1.3*N*N; Tm=N*N; dx=dt=.5 if N<=32 else 1.
    x=np.arange(-X,X,dx); num=0.; mu=np.zeros(n)
    amp=np.exp(rng.normal(0,1.5,n)) if kind=='unequal' else np.ones(n)
    npk=1 if kind in('bush','unequal','sparse') else 6
    if kind=='bush' or kind=='unequal' or kind=='sparse': pos=np.zeros((n,1)); ph=np.zeros((n,1))
    else: pos=rng.uniform(-.5*N*N,.5*N*N,(n,npk)); ph=rng.uniform(0,1,(n,npk))
    lev=np.exp(rng.normal(0,1.5,(n,npk)))
    for t in np.arange(-Tm,Tm,dt*4):                       # time is sampled more coarsely, with random offsets
        t=t+rng.uniform(0,4*dt); F=np.zeros(len(x),complex); W=np.zeros(len(x))
        for i in range(n):
            f=np.zeros(len(x),complex); w=np.zeros(len(x))+1e-300
            for k in range(npk):
                y=s*(x-pos[i,k]+dphi(c[i])*t); r=np.abs(y)+s*s*abs(t)
                f+=np.exp(-np.pi*(y*y+(s*s*t)**2)/4+2j*np.pi*ph[i,k])
                w+=lev[i,k]*((1+r)**(-B) if weight=='decay' else (1+r)**B if weight=='grow' else 1.)
            f*=amp[i]*np.exp(2j*np.pi*(c[i]*x+phi(c[i])*t)); mu[i]+=(np.abs(f)**(2*a)/w**(a-q)).sum(); F+=f; W+=w
        num+=(np.abs(F)**(2*a)/W**(a-q)).sum()
    return num/((mu**(1/q)).sum())**q
for a,q in ((1.9,1.9),(1.9,1.3),(1.5,1.2)):
    for kind in ('bush','unequal','random','sparse'):
        for weight in ('one','decay','grow'):
            if a==q and weight!='one': continue
            print("a=%.1f q=%.1f %-8s weight %-6s N=8,16,32:"%(a,q,kind,weight),["%.2f"%run(N,a,q,kind,weight) for N in (8,16,32)],flush=True)
