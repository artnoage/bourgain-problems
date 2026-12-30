# S1(i) with tau=-1 for a potential without symmetry: v2(x) = c0 - v1(-x+c); c0=0.3, c=0.2; golden omega
from fl2 import *
import time
lam=1.7; GOLD=(np.sqrt(5)-1)/2; EPS=[1e-2,1e-3,1e-4]
co={1:lam,2:lam*(0.10-0.12j),3:0.051j}
c=0.2
v1=Pot(co)
# v1(-x+c): coefficient of e^{2 pi i k x} is hat v1(-k) e^{-2 pi i k c}... = conj(co[k]) e^{-2 pi i k c}
v2=Pot({k:-np.conj(z)*np.exp(-2j*np.pi*k*c) for k,z in co.items()})
x=np.linspace(0,1,7)[:-1]
print('check v2(x)+v1(-x+c)=0:',np.max(np.abs(v2.real(x)+v1.real((-x+c)%1.0))))
A=M2(v1,GOLD,0.10,n=1000000,ns=1500,seed=3); B=M2(v2,GOLD,0.10,n=1000000,ns=1500,seed=4)
for E in (0.0,0.1,-0.1,0.5,2.4,3.3,-3.4,6.2):
    r=flat2(A,B,E,EPS); print('E=%.2f'%E,[tuple(round(float(z),4) for z in b) for b in r],flush=True)
