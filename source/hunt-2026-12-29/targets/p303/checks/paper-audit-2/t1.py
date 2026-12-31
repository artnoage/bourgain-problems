from walk import *
import time
# random coin, compare M_direct with a brute-force 2D sum
T=normal_T(-1, arb('0.8'), arb('0.6'), arb('0.7'), arb('0.5'), (arb('0.0'),arb('0.0')), (arb('0.1')*arb('-0.6'),arb('0.1')*arb('0.8')))
C=coin(arb('0.6'),T)
U=herm(C)*C
print('unitary', norm(U-eye(4)))
z=acb('0.7','0.1')
t=time.time(); M,_=M_direct(C,z,200); print('time',time.time()-t)
import numpy as np
Cn=np.array([[complex(C[i,j]) for j in range(4)] for i in range(4)])
n=120; s=np.zeros((4,4),complex); zc=complex(z)
for a in range(n):
  for b in range(n):
    k1,k2=2*np.pi*a/n,2*np.pi*b/n
    D=np.diag([np.exp(1j*k1),np.exp(-1j*k1),np.exp(1j*k2),np.exp(-1j*k2)])
    s+=np.linalg.inv(np.eye(4)-zc*D@Cn)
s/=n*n
Mn=np.array([[complex(M[i,j]) for j in range(4)] for i in range(4)])
print(abs(Mn-s).max())
cf=quartic(C,acb(1)); r=poly_roots(cf); print([complex(x) for x in r], [complex(c) for c in cf])
