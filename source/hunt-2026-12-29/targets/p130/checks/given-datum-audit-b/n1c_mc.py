import numpy as np
rng=np.random.default_rng(11)
def run(r,M,eps,kind,nmax):
    i=2*np.arange(0,nmax)            # J_0 cap {i>=0}, i even; i'=i+1
    w1=np.maximum(1,i).astype(float); w2=(i+1).astype(float)
    if kind=='det': xa=np.ones(nmax,complex); xb=np.ones(nmax,complex)
    else:
        xa=(rng.normal(size=nmax)+1j*rng.normal(size=nmax))/np.sqrt(2); xb=(rng.normal(size=nmax)+1j*rng.normal(size=nmax))/np.sqrt(2)
    a=w1**(-M/2)*xa; b=w2**(-M/2)*xb
    N=abs(a)**2+abs(b)**2; q=2*a*np.conj(b)/N; X=q.real;Y=q.imag;S=(abs(a)**2-abs(b)**2)/N
    D=rng.random(nmax)-rng.random(nmax); A=2*eps*N**r; t=D/A; c1=1/np.sqrt(1+t*t)
    dot=(X+t*S)*c1; c=dot*t*c1; rho=np.sqrt(np.maximum(0,1-dot*dot))*c1
    ds=np.maximum(abs(c+rho-S),abs(c-rho-S))
    rel=0.5*N*ds/abs(a)**2
    absr=0.5*ds
    return absr>=1/32, rel>=1/32, rel
print("counts of sites i with change >= N_i/32 up to i=2n, n=10^3..10^7 (one realisation each)")
for kind in ('det','gauss'):
  for r,M in ((1,1.0),(2,0.5),(1,0.6),(1,1.5),(2,0.75),(1,2.0)):
    for eps in (1.0,0.1,0.01):
        h,hr,rel=run(r,M,eps,kind,10**7)
        cs=np.cumsum(h); print(kind,"r=%d M=%.2f Mr=%.2f eps=%5.2f"%(r,M,M*r,eps),"counts",[int(cs[10**k-1]) for k in range(3,8)],"rel:",int(hr.sum()),"max rel change %.3g"%rel.max())
