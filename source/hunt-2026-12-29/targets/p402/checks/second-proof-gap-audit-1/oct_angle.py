# sign conventions of (4.6),(4.7) on the genus-2 surface group: all b(infinity), b^{-1}(infinity) are near the unit circle Q, M(w)=i(1+w)/(1-w)
import numpy as np, math
E=np.load('oct.npy'); a=E[:,0]; b=E[:,1]
c=1/np.conj(b)**2; q=a/np.conj(b); p=-np.conj(a)/np.conj(b)
M=lambda w: 1j*(1+w)/(1-w); dM=lambda w: 2j/(w-1)**2
w=np.array([.3+.2j]); print('M=A-B/(w-P) with B=2i:',np.allclose(M(w),-1j-2j/(w-1)))
for tau in [1e-1,1e-2,1e-3,1e-4]:
    S=(np.abs(c)>=tau/4)&(np.abs(c)<=4*tau)&(np.abs(q-1)>.2)&(np.abs(p-1)>.2)
    x=np.angle(c[S])+np.angle(dM(q[S]))+np.angle(dM(p[S])); x=np.mod(x,math.pi); x=np.minimum(x,math.pi-x)
    print('tau=%g #=%d max|Im M(q)|/tau=%.2f  max angle (4.7) with beta=0: %.3e = %.2f tau'%(tau,S.sum(),np.abs(np.imag(M(q[S]))).max()/tau,x.max(),x.max()/tau))
