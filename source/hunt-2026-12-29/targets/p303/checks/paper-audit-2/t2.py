from ycal import *
import time, numpy as np
a=arb('0.6'); T=normal_T(-1, arb('0.8'), arb('0.6'), arb('0.7'), arb('0.5'), (arb('0.0'),arb('0.0')), (arb('0.3')*arb('-0.6'),arb('0.3')*arb('0.8')))
C0=coin(a,T)
rng=np.random.default_rng(1)
G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(G+G.conj().T)/2
H=[[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]
t0=time.time()
Y,F,c,sh=Ycal(C0,'1e-5',n=96,ret=True,verbose=True,eta=0.12)
print('time',time.time()-t0,'closure',F.closure,'check',F.check)
print('Fourier norms', {k:'%.1e'%(norm(c[k])) for k in range(-30,31,2)})
print('Y(C0)',norm(Y))
