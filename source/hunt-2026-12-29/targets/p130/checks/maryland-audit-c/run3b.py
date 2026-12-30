# as run3.py, grid adapted to the width a^{3/2} of the resonance (run3.py is unreliable for a=1e-5: grid coarser than the oscillation)
import numpy as np
rng=np.random.default_rng(0)
def frac(a,c=1.0,n=6000,npt=40001):
    lib=0
    for _ in range(n):
        j=a*rng.uniform(.5,1,3); psi=rng.uniform(0,2*np.pi)
        lo=max(-j[0]/2,-j[1]); hi=j[2]/3
        L=60*a**1.5; I=np.linspace(max(lo,-L),min(hi,L),npt)
        J1,J2,J3=j[0]+2*I,j[1]+I,j[2]-3*I
        dK=2*j[0]*I+j[1]*I-3*j[2]*I+7*I**2           # K(I)-K(0), exact, no cancellation
        W=2*c*J1*np.sqrt(np.maximum(J2,0))*np.maximum(J3,0)**1.5
        e=2*c*j[0]*j[1]**.5*j[2]**1.5*np.cos(psi)     # E-K(0)
        F=(e-dK)                                       # = W cos psi on the orbit
        i0=np.argmin(np.abs(I)); up=np.abs(F)<=W; 
        l=r=i0
        while l>0 and up[l-1]: l-=1
        while r<npt-1 and up[r+1]: r+=1
        # just outside of the component F/W is >1 or <-1; rotation iff opposite signs
        sl=np.sign(F[max(l-1,0)]); sr=np.sign(F[min(r+1,npt-1)])
        lib+=(sl==sr)
    return lib/n
for a in [1e-2,1e-3,1e-4,1e-5,1e-6]:
    f=frac(a); print('a=%.0e  librating fraction %.4f   /a^{1/2} = %.3f'%(a,f,f/a**.5))
