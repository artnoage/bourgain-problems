# exact resonance of order 6: 2 l1 + l2 - 3 l3 = 0; H = sum l_j J_j + 1/2 sum J_j^2 + 2 c Re(u1^2 u2 conj(u3)^3)
# reduced system: J1=j1+2I, J2=j2+I, J3=j3-3I, psi=2th1+th2-3th3; G(I,psi)=1/2 sum J^2+2c J1 J2^.5 J3^1.5 cos psi
import numpy as np
rng=np.random.default_rng(0)
def frac(a,c=1.0,n=4000):
    lib=0
    for _ in range(n):
        j=a*rng.uniform(.5,1,3); psi=rng.uniform(0,2*np.pi)
        lo=max(-j[0]/2,-j[1]); hi=j[2]/3
        I=np.linspace(lo,hi,20001)
        J1,J2,J3=j[0]+2*I,j[1]+I,j[2]-3*I
        K=.5*(J1**2+J2**2+J3**2); W=2*c*J1*np.sqrt(np.maximum(J2,0))*np.maximum(J3,0)**1.5
        E=.5*np.sum(j**2)+2*c*j[0]*j[1]**.5*j[2]**1.5*np.cos(psi)
        # orbit rotates iff the component of {|E-K|<=W} containing I=0 has K-E of one sign of (K-E+-W) through all psi:
        ok=np.abs(E-K)<=W; i0=np.argmin(np.abs(I)); 
        if not ok[i0]: ok[i0]=True
        l=i0
        while l>0 and ok[l-1]: l-=1
        r=i0
        while r<len(I)-1 and ok[r+1]: r+=1
        cl=(E-K[l])/max(W[l],1e-300); cr=(E-K[r])/max(W[r],1e-300)
        lib+= (np.sign(cl)==np.sign(cr))
    return lib/n
prev=None
for a in [1e-1,1e-2,1e-3,1e-4,1e-5]:
    f=frac(a); print('a=%.0e  fraction of librating data (2w1+w2-3w3=0 exactly): %.4f   /a^{1/2} = %.3f'%(a,f,f/a**.5))
