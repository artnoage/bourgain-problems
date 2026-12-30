"""decay of the twisted operator T_zeta^n 1 (sup norm), and van der Corput bound for the Fourier coefficients of |sin x|^{i zeta}"""
import numpy as np
n=2**17; x=np.arange(n)*np.pi/n
def T(F,E,l,z):
    out=0
    for v in (1,-1):
        c=E-l*v; X,Y=np.cos(x),np.sin(x); a=c*X-Y; b=X; r=np.hypot(a,b); y=(np.arctan2(b,a)%np.pi)/np.pi*n
        i=np.floor(y).astype(int); t=y-i; i%=n; Fy=F[i]*(1-t)+F[(i+1)%n]*t
        out=out+.5*np.exp(1j*z*np.log(r))*Fy
    return out
for l in (0.5,0.3):
    for E in (0.0,1.0,2.0,2+l):
        for z in (3.,30.,300.,3000.):
            F=np.ones(n,complex); s=[]
            for k in range(1,241):
                F=T(F,E,l,z)
                if k in (60,120,240): s.append(np.abs(F).max())
            print(f"la={l} E={E:.2f} zeta={z:6.0f}  sup|T^n 1| at n=60,120,240:", ["%.2e"%q for q in s])
# Fourier coefficients of |sin|^{i zeta}: exact Gamma formula
from mpmath import mp, gamma, pi, mpf, mpc, sqrt, fabs
mp.dps=60
print("sup_k |int_0^pi sin^{i zeta} e^{-2ikx}| * sqrt(zeta):")
for z in (10,100,1000):
    best=0
    for k in list(range(0,60))+[z//4,z//2-1,z//2,z//2+1,z,2*z,5*z]:
        s=mpc(0,z); val=pi*gamma(s+1)/(2**s*gamma(s/2+k+1)*gamma(s/2-k+1)); best=max(best,fabs(val)*sqrt(mpf(z)))
    print(z, mp.nstr(best,8))
